# A ratio variable for the Abernathy–Abernathy–Stevens system

**Partial result for independent review.** For the exact decimal constants in the [problem](https://lefttosolve.com/biology/p/oncolytic-virotherapy-abernathy-conjecture), I obtain convergence to the positive equilibrium for every $1/6\le N<7.41935$ and every nonnegative initial condition with $U(0)>0$. The key step is to use $I/U$. The large interaction involving $E$ disappears from its equation. A polynomial lower bound for $E$ then makes a diagonal energy estimate possible.

This is an analytic argument with rational checks. It has no Lean sign-off. It leaves part (a) below $1/6$ and the global periodic-orbit claim in part (b) open. All parameters here belong to a dimensionless model.

## Equations and coordinates

Use $d=3.22581$, $b=1.12903$, $l=7.41935$, $c=13579.6$, $\alpha=30.1451$, $h=1/c$, $A=\alpha d/c$, $q=N/l$. The equations are

$$
U'=U(1-U-I-E-V),\quad I'=UV-(d+E)I,\quad E'=cI-bE,\quad V'=N+\alpha d I-lV.
$$

All zero faces point inward or are invariant. Positivity of $U$ follows by its scalar equation. For $S=U+I$ we have $S'+dS\le(1+d)^2/4$. The two linear filters are bounded too, giving global existence. Put $x=cU$, $r=I/U$, $z=E$, $w=V$. Then

$$
x'=x[1-w-z-hx(1+r)],\quad r'=w-[d+1-w-hx(1+r)]r,
$$

$$
z'=xr-bz,\qquad w'=l(q-w)+A xr.
$$

For $0<q<1$, equilibrium requires $w=q+Abz/l$, $x=bz(d+z)/w$ and $hx+hbz+z+w=1$. The left side of the last equation increases strictly from $q$ to infinity with $z$. This gives a unique positive equilibrium. Stars below denote its coordinates.

## An eventual bound using a polynomial

In each table row let $L,H$ be the endpoints for $N$, $s=1-L/l$, $m=(L/l)/(d+s)$. Since $\liminf w\ge L/l$, the ratio equation gives $\liminf r\ge m$ by scalar comparison. We also have $x'\le x(s-z)+o(1)$ as an upper estimate because $x$ stays bounded.

Define $P_0=0$ and $P_j(x)=\sum_{i=1}^j a_i x^i$ with

$$
a_1=\frac{m}{b+s},\qquad
a_i=\frac{\sum_{k=1}^{i-1} k a_k a_{i-k}}{b+is}\quad(i\ge2).
$$

I claim $\liminf(z-P_j(x))\ge0$ for every fixed $j$. Start with $z\ge0$. If the claim holds for $j-1$, put $F=z-P_j(x)$. Boundedness of $x$ and nonnegativity of the coefficients give

$$
F'+bF\ge mx-bP_j-sxP_j'+xP_j'P_{j-1}-o(1).
$$

The coefficients through degree $j$ cancel and all higher coefficients are nonnegative. Integrating the scalar inequality proves the induction step. Thus $P_M(X)>s$ implies $\limsup x<X$. Indeed one can decrease $X$ slightly while retaining the strict inequality. Above that decreased cutoff, $x'/x$ is eventually bounded above by a negative constant, so $x$ must cross below it and cannot cross back.

| $L$ | $H$ | $M$ | $X$ | $W$ | $K$ |
|---|---|---|---|---|---|
| $1/6$ | $1/2$ | 8 | 260 | $2/25$ | 8000 |
| $1/2$ | 2 | 1 | 126 | $3/10$ | 7000 |
| 2 | $l$ (excluded) | 1 | 26 | $51/50$ | 3000 |

Write bars for upper limits. From the original equations $\bar I\le hX\bar w/d$ and $\bar w\le H/l+(A/h)\bar I/l$. The second check $W(1-AX/(dl))>H/l$ gives $\bar w<W$ and $\bar I<hXW/d$. Consequently

$$
D_0=d+1-W-hX(1+W/d)>0,\qquad R=W/D_0,
$$

and eventually $d+1-w-hx(1+r)>D_0$. Scalar comparison gives $\bar r<R$. All these estimates apply also to the constant equilibrium trajectory.

## Cancellation and strict decay

Set $u=x-x_*$, $p=r-r_*$, $e=z-z_*$, $v=w-w_*$. Use

$$
\mathcal L=r_*[x-x_*-x_*\log(x/x_*)]+(e^2+v^2/A+Kp^2)/2.
$$

In particular $xr-x_*r_*=r_*u+xp$. The exact ratio deviation equation is

$$
p'=-D_t p+(1+r_*)v+hr_*(1+r_*)u,\quad
D_t=d+1-w-hx(1+r+r_*).
$$

Differentiating cancels both $ue$ and $uv$. The remaining terms are

$$
\mathcal L'=-hr_*(1+r_*)u^2-be^2-(l/A)v^2-KD_t p^2
 +hr_*[K(1+r_*)-x]up+xep+[K(1+r_*)+x]vp.
$$

Eventually $D_t>D=D_0-hXR$ and $0<x<X\le K$. Completing the three squares in $u,e,v$ costs at most the following multiple of $p^2$,

$$
C=\frac{hRK^2(1+R)}4+\frac{X^2}{4b}+\frac{A[K(1+R)+X]^2}{4l}.
$$

For example the first exact cost is $hr_*[K(1+r_*)-x]^2/[4(1+r_*)]$. In every row $KD>C$. Hence for each fixed parameter the negative derivative dominates a positive multiple of the squared deviation norm. To see uniformity in time, replace $D_t$ by $D$ and minimize the resulting positive quadratic form on $0\le x\le X$ times the unit sphere. Here $r_*>0$ is fixed.

Integration gives a finite integral of the squared norm. All four coordinates and their derivatives are eventually bounded, so the squared norm is uniformly continuous and tends to zero. The inverse change of variables is continuous. This proves the asserted convergence, including initial conditions on the other zero faces. Strict decay in a neighborhood of the equilibrium also yields Lyapunov stability.

## Locating the stability boundary

For completeness, the following additional check separates the interval above from the conjectured transition. Write $k=Ab/l$, $B=1+d+d(hb+k)$, $r_0=(k-dhb)/B$, $r_1=1/d$. At equilibrium, omitting stars,

$$
x=\frac{b(1-dr)}{(1+r)(hb+r)},\quad z=xr/b,\quad w=r(d+z),\quad q=\frac{Br(r-r_0)}{(1+r)(hb+r)}.
$$

On $(r_0,r_1)$ the last expression increases from zero to one, as both $r/(hb+r)$ and $(r-r_0)/(1+r)$ are increasing. With $r=(r_0+r_1t)/(1+t)$ let $G=(1+t)^3(1+r)(hb+r)$. For the original Jacobian $J$ at this equilibrium, all entries of $GJ$ are polynomials of degree at most three in $t$.

If $\det(\lambda I-J)=\lambda^4+a_3\lambda^3+a_2\lambda^2+a_1\lambda+a_0$, the polynomial

$$
G^6(a_3a_2a_1-a_1^2-a_3^2a_0)
$$

has degree at most 18. The interpolation below gives negative constant term and strictly positive coefficients of all degrees 1 through 18, hence exactly one positive root. Bisection places its $N$ in $(0.00081919461,0.00081919462)$. This locates the equation defining $N_0$ in the brief. No assertion about nonlinear bifurcation follows from this test alone.

## Exact replay

Run the following single block with Python 3.12, standard library only, with assertions enabled. It checks the scalar margins and the threshold polynomial. The differential inequalities and convergence argument above require human review.

```python
from fractions import Fraction as F
from itertools import permutations
from math import prod
d, b, l, h, alpha = map(F, ('3.22581','1.12903','7.41935','13579.6','30.1451'))
h = 1/h
A = alpha*d*h
for low, high, X, W, K, M in [
        (F(1,6), F(1,2), 260, F(2,25), 8000, 8),
        (F(1,2), 2, 126, F(3,10), 7000, 1),
        (2, l, 26, F(51,50), 3000, 1)]:
    s = 1-low/l
    co = [0, low/l/((d+s)*(b+s))]
    for i in range(2,M+1):
        co.append(sum(j*co[j]*co[i-j] for j in range(1,i))/(b+i*s))
    gap = sum(a*X**i for i,a in enumerate(co))-s
    wgap = W*(1-A*X/(d*l))-high/l
    D0 = d+1-W-h*X*(1+W/d)
    R = W/D0
    D = D0-h*X*R
    margin = K*D - (h*R*K*K*(1+R)/4 + X*X/(4*b)
                     + A*(K*(1+R)+X)**2/(4*l))
    assert K >= X and min(gap,wgap,D0,R,D,margin)>0
    print(low, high, 'floor of 1000 times margins',
          [int(1000*x) for x in (gap,wgap,D0,margin)])

c=1/h
a=alpha*d
r0=(a*b/l-d*b)/(c*(1+d)+d*(b+a*b/l))
def det(M):
    m=len(M)
    return sum((-1)**sum(p[i]>p[j] for i in range(m) for j in range(i+1,m))*
               prod(M[i][j] for i,j in enumerate(p)) for p in permutations(range(m)))
def interp(v):
    p=[F(0)]*len(v); t=[F(1)]
    for i in range(len(p)):
        for j,x in enumerate(t):p[j]+=v[0]*x
        v=[(y-x)/(i+1) for x,y in zip(v,v[1:])]
        t=[x-i*y for x,y in zip([0]+t,t+[0])]
    return p
def at(t):
    r=(r0+t/d)/(1+t)
    U=(1-r*d)/((1+r)*(1+c*r/b)); I=r*U; E=c*I/b; V=r*(d+E)
    N=l*V-a*I
    assert U+I+E+V==1 and U*V==I*(d+E)
    J=[[-U,-U,-U,-U],[V,-E-d,-I,U],[0,c,-b,0],[0,a,0,-l]]
    a0,a1,a2,a3,monic=interp([det([[x*(i==j)-J[i][j] for j in range(4)]for i in range(4)]) for x in range(5)])
    assert monic==1
    H=(1+t)**3*(1+r)*(b/c+r)
    return H**6*(a3*a2*a1-a1*a1-a3*a3*a0),N
p=interp([at(F(t))[0] for t in range(19)])
print('Hurwitz signs', ''.join('+' if x>0 else '-' if x<0 else '0' for x in p))
assert p[0]<0<min(p[1:])
for u in [F(1,3),F(3,2),F(41),F(10**7)]:
    assert sum(v*u**i for i,v in enumerate(p))==at(u)[0]
print('interpolation checks passed')
left,right=F(0),F(1)
assert at(right)[0]>0
for _ in range(52):
    mid=(left+right)/2
    if at(mid)[0]<0: left=mid
    else: right=mid
assert F("0.00081919461") < at(left)[1] < at(right)[1] < F("0.00081919462")
```

The floors of 1000 times the four margins in table order are (33, 6, 4126, 927804), (57, 19, 3915, 9648413), and (222, 12, 3203, 5564200).

## Context

The model and conjecture come from [Abernathy, Abernathy and Stevens (2020)](https://doi.org/10.3934/math.2020265). Earlier submissions [#212](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/212) and [#219](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/219) report results at $N=7$ and near $l$, respectively. Their descriptions motivated looking for a larger interval. This argument uses the ratio equation and a polynomial lower envelope. The separate [#353](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/353) concerns periodic solutions. No code from those submissions is required.
