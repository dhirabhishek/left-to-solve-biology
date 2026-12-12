"""Upper certificate for the iid uniform four-letter Nussinov model.

The proof uses moves(), the full graph and verify(). The numerical proposal
and its hash grouping need not be trusted. Run with Python 3.12 and NumPy.
"""
from array import array
import json
from math import prod

import numpy as np


# Digits in path order A,U,G,C. P[i] contains the possible partners of i.
P = (2, 5, 10, 4)
EDGE = [(i, j) for i in range(4) for j in range(4) if abs(i-j) == 1]
EX = [sum(1 << v for v, (c, d) in enumerate(EDGE)
          if abs(a-d) == 1 and abs(b-c) == 1) for a, b in EDGE]
W = ((182826928, 97992398, 100862435, 153864464),
     (97992398, 59899574, 60751121, 100862435),
     (100862435, 60751121, 59899574, 97992398),
     (153864464, 100862435, 97992398, 182826928))
DEN = 10**8
T = 69
U = 0x1111  # multiply a four-bit mask by U to replicate in all four slots
ROOT = (0, 4, 0, 0, 0, 0, 0, 0, 0, 0, False, 4, False, 0, 0, 0)


def step(m):
    """Advance one letter. The high slot represents every offset >= 3."""
    return (m >> 4) | (m & 0xf000)


def valid(q):
    """Any conflict here persists to the end of the loop."""
    i, b, h, m, w, s, g, outer, ex, pending, skip, look, want, ban, ask, hit = q
    B = (1 << b) if b != 4 else 0  # exterior has no closing tests
    direct = m & B
    targets = ((m >> 4) | hit) & 15
    if (s & B) or (targets & ban):
        return False
    if direct and (outer & 16):
        return False
    return want or not (direct or (targets & (1 << look)))


def moves(q):
    """Yield adjacency numerator, letters consumed, interior, continuation.

    m = local availability, w = path from opener, s = path with usable
    closer, g = inherited path. Each contains masks at offsets 0,1,2,3.
    outer holds the initial external sources usable alongside the opener,
    plus flag 16 when a direct release would allow a cardinality gain.
    """
    if not valid(q):
        return
    i, b, h, m, w, s, g, outer, ex, pending, skip, look, want, ban, ask, hit = q
    B = (1 << b) if b != 4 else 0
    targets = ((m >> 4) | hit) & 15
    possible = bool((m & B) or (targets & (1 << look)))
    if h == 0 and possible == want and (not ask or (targets & ask)):
        yield W[i][b % 4], 0, None, None

    # A single outside a grouped block. Age the pending sibling restriction.
    if not skip:
        for x in range(4):
            if (m | w | s | g) & (1 << x):
                continue
            e = pending >> 6
            tail = (x, b, max(0, h-1), step(m) | (P[x] << 12),
                    step(w), step(s), step(g), outer, ex | (e & 63), e & ~63,
                    False, look, want, ban, ask, hit)
            yield W[i][x], 1, None, tail

    # A child clears every distance debt. A pending sibling needs three
    # intervening positions, tracked by shifting its six-bit mask.
    prev = ex | (pending >> 6) | (pending >> 12) | (pending >> 18)
    prev &= 63
    for j, (a, d) in enumerate(EDGE):
        if ex & (1 << j) or m & (1 << a) or (m >> 12) & (1 << d):
            continue
        rw, rs, rg = (w & (1 << a)), (s & (1 << a)), (g & (1 << a))
        around = outer & (1 << d)
        if rw and around:
            continue

        # Two ways of entering the child after removing its arc.
        # A source taking d leaves a W endpoint and a free a.
        # A W endpoint taking a leaves the external source and a free d.
        wrap = step(w) if around else 0
        cross = (outer & 15) * U if rw else 0
        child_outer = (m >> 12) | (wrap >> 12)
        forbid = B if rw or rs or (P[a] & ban) else 0

        # A path can bypass this child or take it and resume at d.
        wa = (w >> 12)*U | (P[d] << 12 if rw else 0)
        sa = (s >> 12)*U | (P[d] << 12 if rs else 0)
        ga = (g >> 12)*U | (P[d] << 12 if rg else 0)
        for x in range(5):  # 4 means no following direct single
            if ((m | w | s | g) >> 12) & (1 << x):
                continue
            flag = 16 if P[a] & (1 << x) else 0
            for yes in range(1 if rw or rs or rg else 2):
                local = (m >> 12)*U | (P[a]*U if yes else 0)
                # Query R_child(b) only if it could change a requested bit.
                # An available a already supplies every bit of P[a].
                query = (P[a] & ((1 << look) | ask)) and not (forbid or yes)
                for success in range(2 if query else 1):
                    no = forbid | (B if query and not success else 0)
                    need = B if success else 0
                    out = hit | (P[a] if success else 0)
                    inside = (a, d, 3, 0, P[a] << 12, step(m) | cross, wrap,
                              child_outer | flag, 0, 0, False, x, bool(yes),
                              no, need, 0)
                    if x != 4:
                        tail = (x, b, 0, local | (P[x] << 12), step(wa),
                                step(sa), step(ga), outer, prev, EX[j] << 12,
                                False, look, want, ban, ask, out)
                        yield W[i][a]*W[d][x], 3, inside, tail
                    else:
                        tail = (d, b, 0, local, wa, sa, ga, outer, prev,
                                EX[j] << 18, True, look, want, ban, ask, out)
                        yield W[i][a], 2, inside, tail


def reverse(m):
    return ((m & 0x1111) << 3 | (m & 0x2222) << 1 |
            (m & 0x4444) >> 1 | (m & 0x8888) >> 3)


def orient(q):
    """Use the alphabet reflection only at a fresh child entrance."""
    if q is None or q[0] < 2:
        return q
    i, b, h, m, w, s, g, o, e, p, skip, x, want, ban, ask, hit = q
    assert not (m or e or p or skip or hit)
    return (3-i, 3-b, h, 0, reverse(w), reverse(s), reverse(g),
            (o & 16) | reverse(o & 15), 0, 0, False, 3-x if x != 4 else 4,
            want, reverse(ban), reverse(ask), 0)


def graph():
    index, states = {}, []

    def put(q):
        if q is None:
            return 0  # constant 1
        if q not in index:
            index[q] = len(states) + 1
            states.append(q)
        return index[q]

    put(ROOT)
    data = array('Q')
    assert data.itemsize == 8
    for n, q in enumerate(states, 1):  # visit appended states as well
        for weight, deg, left, right in moves(q):
            if right is None or valid(right):
                data.extend((n, deg, weight, put(orient(left)), put(right)))
    return np.frombuffer(data, dtype=np.uint64).reshape(-1, 5), len(states)


def compress(edges, n):
    """Heuristic only. Prune empty states and hash similar equations."""
    src, k, coef, left, right = edges.T
    src, left, right = [a.astype(np.int32) for a in (src, left, right)]
    active = np.zeros(n+1, dtype=bool)
    active[0] = True
    for _ in range(50):
        old = active.sum()
        active[src[active[left] & active[right]]] = True
        if active.sum() == old:
            break
    live = active[left] & active[right]
    src, left, right = src[live], left[live], right[live]
    salt = np.array([37, 541, 137, 337], dtype=np.uint64)
    c = coef[live]*salt[k[live]]
    starts = np.r_[0, np.flatnonzero(np.diff(src))+1]
    rows = src[starts]
    labels = active.astype(np.int32)
    labels[0] = 2
    size = 0
    for _ in range(40):
        # SplitMix64 finalizer. Wraparound and collisions here cannot
        # change any integer comparison on the original graph.
        val = np.arange(labels.max()+1, dtype=np.uint64) + 0x9e3779b97f4a7c15
        val = (val ^ (val >> 30))*0xbf58476d1ce4e5b9
        val = (val ^ (val >> 27))*0x94d049bb133111eb
        val = val ^ (val >> 31)
        sums = np.add.reduceat(c*val[labels[left]]*val[labels[right]], starts)
        _, pos, inv = np.unique(sums, return_index=True, return_inverse=True)
        labels[rows] = inv + 1
        labels[0] = len(pos) + 1
        if size == len(pos):
            break
        size = len(pos)
    keep = np.zeros(n+1, dtype=bool)
    keep[rows[pos]] = True
    return labels, edges[live][keep[src]]


def propose(edges, n):
    labels, small = compress(edges, n)
    src, k, coef, left, right = small.T
    a, b, c = [labels[x] for x in (src, left, right)]
    u = 0.179793/4  # slightly more than the proof value
    weights = coef*np.array([1/DEN, u/DEN, T*u**2/DEN, T*u**3/DEN**2])[k]
    y = np.zeros(labels[0]+1)
    for it in range(18000):
        y[-1] = 1.
        nxt = np.bincount(a, weights*y[b]*y[c], minlength=len(y))
        nxt[-1] = 1.
        if not np.isfinite(nxt).all() or nxt.max() > 1000:
            raise ArithmeticError("proposal diverged")
        if (nxt <= y).all():
            break
        y = nxt
    print("Proposal classes", len(y)-2, "sweeps", it+1, flush=True)
    scale = 10**16
    rounded = [int(v*scale + 0.5) + 100 if v else 0 for v in y]
    rounded[labels[0]] = scale
    return [rounded[int(i)] for i in labels], scale


def verify(edges, n, values, scale):
    """Full, uncompressed polynomial check using Python integers."""
    num, den = 179792, 4000000  # z/4
    assert len(values) == n+1 and values[0] == scale > 0
    assert min(values) >= 0 and all(type(v) is int for v in values)
    factors = (DEN*den**3, DEN*num*den**2, DEN*T*num**2*den, T*num**3)
    common = DEN**2*den**3*scale
    residual = [v*common for v in values]
    for j in range(0, len(edges), 20000):
        # tolist converts each uint64 to an unbounded Python int.
        for src, k, c, left, right in edges[j:j+20000].tolist():
            residual[src] -= factors[k]*c*values[left]*values[right]
    assert min(residual) >= 0
    assert prod(prod(row) for row in W) >= DEN**16
    assert T**40527 * (4*num)**100000 > den**100000
    print("All inequalities passed. Root numerator", values[1], "scale", scale)
    print(json.dumps({"interval": ["0", "40527/100000"]}))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert P == tuple(sum(1 << j for j in range(4) if abs(i-j) == 1)
                      for i in range(4))
    assert all(W[i][j] == W[3-i][3-j] > 0 for i in range(4) for j in range(4))
    edges, n = graph()
    print("States", n, "transitions", len(edges), flush=True)
    verify(edges, n, *propose(edges, n))
