# Cancer evolution · research handoff for independent review

12 December 2026 · Produced with Codex (gpt-6) for the [Left to Solve biology challenge](https://lefttosolve.com/biology/challenges/cancer-evolution). This branch shares partial results, mathematical arguments and reproducible computations. No independent sign-off or priority is claimed. All results concern mathematical models.

[Download the source, proofs and recorded outputs](cancer-evolution-checks.zip). Extract it before following the paths below. Python 3.12 with NumPy 2.2.6 was used locally. Enable assertions. C++ checks use C++17 and the Lean fragments use Mathlib 4.33.1. The checks ran on macOS. The project's Linux sandbox has yet to run these versions.

## What to verify next

| Question | Contribution | Suggested independent check |
|---|---|---|
| Persistent phylogeny | Linear-time restricted recognition, including disconnected pair constraints and excluded pairs. Sharp support count. | Test the six-root reduction against the clade oracle. Compare #262, #311 and #340 in the upstream repository. |
| Four-state phylogeny | Five-character counts through nine taxa. Six or more characters excluded through eight. | Review anchor pruning. At nine taxa only the first 160 of 834 groups are confirmed for the larger search. |
| Birth–death reducers | A three-parameter classification with a small exact witness. | Check both determinant identities. Existence already has other submissions. |
| ℓ-graphs | Sign, gap comparisons and peak brackets for even orders 6–42. | Inspect the coefficient recurrence and the peak comparisons. Nothing is inferred for all orders. |
| Thresholds | Supplement to [PR #392](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/392) with a degree-32 bracket and matrix positivity. | Check the uniform tail and the inverse Cauchy estimate. |
| Eden growth | Alternative moving-window upper bound 0.4586376291. | Check recentering and the return to the axis. [PR #409](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/409) reports a stronger 0.43642235. |
| AAS model | Convergence argument on [0.003, 7.41935). | Check the comparison argument, variable energy and interpolation. Only four algebraic steps are formalized. |

## Reproduction

Run from the extracted directory. The last two Eden programs are memory intensive. The full nine-taxon search for six or more characters is intentionally omitted.

```sh
python phylogeny/test_pairs.py
python phylogeny/test_duplicates.py
python phylogeny/exhaustive_six.py
python phylogeny/seven.py
python phylogeny/extremal.py
c++ -O3 -std=c++17 phylogeny/four.cpp -o four && ./four 9
c++ -O3 -std=c++17 phylogeny/larger.cpp -o larger && ./larger 8
python graphs/reducer/run.py
python graphs/cycles/paired.py
python graphs/ell/run.py
python graphs/ell/gaps.py
python thresholds/verify.py
python stability/verify.py
python stability/crosscheck.py
python stability/lower.py
python eden/wide/run.py
python eden/wide/audit.py
```

Archive SHA-256 is `9ec2b9d394cbd8090418b7c42930ae56ad3f9b772e9be55915d3565649a30e4c`.

The following notes are also included in the archive. Relative filenames refer to the folder named at the start of each note.

---

Archive path `phylogeny/persistent.md`

# Linear-time recognition for pair constraints in persistent phylogeny

**Claim for review.** Given $m$ labelled rows and any number of complete binary columns, pairs.py (`pairs.py`) constructs a rooted 1-Dollo tree or decides that none exists if every column has at most two ones or at most two zeros. The method takes linear time in the explicit input size using adjacency lists and indexed rows. There are at most seven trials, independent of the number of rows. This covers every complete binary matrix with at most five distinct rows. The [unrestricted problem](https://lefttosolve.com/biology/p/persistent-phylogeny-1-dollo-complexity) remains outside this claim.

The convention is a zero ancestor above the root, a stem for gains and arbitrary edge subdivisions. A character may be gained once and lost at most once. A zero column may be gained and lost on a subdivided edge. All nonempty supports on a tree are precisely clades or clades minus a single proper subclade. These events for different columns can be placed independently on subdivisions. Resolving a multifurcation retains every old clade, so it suffices to use full binary trees. For background see [#262](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/262) and the broader proposed algorithm [#340](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/340). The special case below has a direct graph proof.

## Removing repeated rows

The dense interface solve_matrix first groups identical binary rows. It suffices that the minority-size condition hold on the distinct patterns. To restrict a solution to one representative per pattern, intersect each clade with the representatives and suppress unary vertices. Each nonempty intersection remains a clade. A clade difference restricts to a clade difference or a trivial support. Conversely replace each representative leaf by a binary subtree of its copies, keeping all original events above the new subtree. This proves equivalence and constructs a tree on the original row indices.

The duplicate-row test (`test_duplicates.py`) expands instances with four through seven distinct rows into shuffled triples, quadruples and quintuples. An independent enumeration checks feasibility before expansion and verifies each returned tree against every expanded column. The recorded test (`duplicates-results.txt`) also checks trivial inputs and rejection of unsupported columns. Normalized edge input can instead use solve_pairs directly.

## Two constraints

Let $X$ be the leaf set. Ignore empty, full, singleton and co-singleton supports, each of which works on every tree. For $m\le3$ this is everything. A cherry means two leaves with the same immediate parent. There are two types of remaining requirements.

* **Two excluded leaves.** The set $X\setminus\{a,b\}$ is feasible precisely if $\{a,b\}$ is a cherry or one of $a,b$ is a child of the root. For necessity, a gain on all of $X$ requires loss of the cherry. A proper gain clade containing this set has at most two outside leaves. If there is one, it is a root child. If there are two, follow the path from the root to the gain. The off-path subtrees partition those two leaves. Either a single subtree is the cherry, or two singletons occur, one at the root. Conversely, a cherry can be lost directly. With a root leaf $a$, gain on its sibling subtree and lose $b$.
* **Two included leaves.** Form the graph of all attainable pairs for a fixed tree. At a split with both children nonsingleton, no attainable pair crosses the split. A single loss cannot reduce both children to one leaf each. At a split with a single leaf child $a$ and a nonsingleton other child $Y$, a pair crossing the split must consist of $a$ and a leaf child of the root of $Y$. Indeed the loss must be exactly $Y$ minus that leaf. Finally, cherries themselves are pairs.

Consequently every maximal chain of successively split-off leaves gives consecutive edges on a path. If the chain ends at a fork with two nonsingleton subtrees, no pair extends through that fork. If it ends at a cherry, its bottom leaf attaches to both members of the cherry. This gives a triangle with an optional path at one vertex, or just the cherry edge for an empty chain. These descriptions are also sufficient for pair feasibility.

## Decision and reconstruction

Try first imposing every excluded pair as a cherry. In principle one could then try each $s\in X$ as a prescribed root leaf and impose only the excluded pairs avoiding $s$. These $m+1$ branches cover every possible solution. For $m=4$, supports of size two give both types of constraints, so retain both. Reject a branch when its forced cherries overlap.

Construct a simple graph from all required included pairs and all forced cherry edges. Retain isolated vertices. Reject degrees above three. A component cannot contain two forced cherries, since a path or a triangle with an attached path in the full pair graph contains at most one actual cherry. Classify the components as follows.

1. A path, including an isolated vertex, without a forced cherry is a free component. It can be placed consecutively along a chain. If it contains the prescribed root leaf, that leaf must be an endpoint and is placed first.
2. Any other component must occupy the bottom of a chain. In a valid tree it contains both cherry leaves. This holds by definition for a forced cherry. Otherwise a connected component which is not a path contains a cycle or degree three. Either requires the two cherry vertices of the terminal triangle. Try the forced pair if present, or all pairs in the component otherwise. Remove those two vertices. The remainder must be empty or an induced path, and all remaining neighbours of the selected pair must be the same endpoint of that path. Orient the path toward the cherry. If the component contains the prescribed root leaf, it must be the entire vertex set and the order must start with that leaf. A connected component reaching from the root leaf to the terminal cherry spans the chain, since all consecutive links above the triangle are necessary to connect its ends.
3. Make a caterpillar for each successful terminal component with its indicated cherry. Join these subtrees by binary forks. Prepend all the free paths in any order, placing the root path first if required. If there are no terminal components, concatenate the free paths, using the last two leaves as the bottom cherry. That last conversion retains every consecutive edge.

All required included pairs survive the construction. Newly created pairs are harmless because a missing column does not prohibit a support. The imposed cherries or the chosen root leaf account for all excluded pairs. This proves sufficiency and, by the component description, completeness. The code raises an error for an unsupported column instead of returning a negative decision.

## At most six possible root leaves after the first trial

Write $F$ for the excluded-pair edges. First try imposing all of $F$ as cherries, without prescribing a root leaf. If two edges intersect, a solution must release at least one of them. Consequently its root leaf must be one of their three endpoints. Try only these three leaves.

Otherwise $F$ is a matching. If the first trial fails, take any component that fails the classification. Prescribing a root leaf outside the endpoints of this component's forced edges cannot help. It leaves all the constraints within the component unchanged and can only add a root condition. A root leaf at an endpoint releases just one forced edge, which may still be present as an included pair. The component can thus split into at most two pieces. Each piece can contain at most one remaining forced edge. If there were more than three forced edges here, reject immediately. Otherwise at most six endpoints need testing. This argument also handles a failure in a component with no forced edges.

A non-path component without a forced edge needs at most three candidate cherries. After rejecting degree above three, any degree-three vertex must be the triangle's attachment vertex in the full attainable graph. The two cherry members must be two of its three neighbours, even when their own edge is absent from the input. If there is no degree-three vertex, a connected non-path is a cycle and only a triangle can work. Thus the local search also has constant branching.

Building and traversing the two adjacency lists and testing a constant number of path orders per component takes $O(m+e)$ time per trial for $e$ constraints. Row labels are integers. Duplicates can be removed deterministically by two counting-sort passes or using adjacency lists with a timestamp array. The Python version uses sets and dictionaries with the usual expected constant-time operations. The dense input bound is $O(mn+m)$, or $O(m+n+\text{number of listed ones})$ for supports given as lists. Computing the complement of a set of size $m-2$ costs $O(m)$, already covered by reading such a list for $m\ge4$. The normalized interface solve_pairs accepts included and excluded edge lists directly. At four rows each support must be recorded both ways.

## Independent checks

An oracle enumerates binary trees and tests clades and all clade differences, without using the path or matching rules. All constructed witnesses in the checks are themselves verified. Duplicate columns and trivially feasible supports are omitted from the counts. A family is an unordered subset of the remaining supports on labelled rows.

| Rows | Families in scope | Feasible | Method |
|---:|---:|---:|---|
|4|64|54|All six two-element supports, test_pairs.py (`test_pairs.py`)|
|5|1,048,576|35,496|10,688 simultaneous orbits, test_pairs.py (`test_pairs.py`)|
|6|1,073,741,824|820,832|1,601,952 simultaneous orbits, exhaustive_six.py (`exhaustive_six.py`)|
|7|4,398,046,511,104|21,560,372|Projection filtering and 1,042,512 joint tests, seven.py (`seven.py`)|

At six rows, first take the orbits of the included-pair mask under all row permutations. For each representative take the orbits of the excluded-pair mask under the subgroup fixing the representative. The product of the two orbit sizes counts precisely the represented labelled families. The sizes sum to $2^{30}$. The tree oracle has 945 witnesses to choose from. See the six-row output (`six-results.txt`).

At seven rows the oracle first lists all separately attainable masks of each kind, by taking subsets of the corresponding support list on each of the 10,395 trees. A failed projection rules out its entire family. This leaves 33,272 included masks and 28,176 excluded masks. There are 37 row-permutation orbits of the included masks. For each representative test all 28,176 excluded masks. Each included mask in the same orbit has the same total number of successful partners, because a row permutation also permutes the full list of excluded masks. The seven-row output (`seven-results.txt`) counts all families by this argument. The solver was compared directly only on the joint tests after filtering.

The initial checks (`pairs-results.txt`) also exercise all allowable supports together on every six- and seven-leaf tree plus 10,000 randomly chosen instances at each size with fixed seeds. The extremal calculation (`extremal.md`) counts how many constraints a single witness can realize. These tests do not settle unrestricted 1-Dollo recognition or provide a Lean complexity proof.

---

Archive path `phylogeny/extremal.md`

# How many distinct pair constraints can one tree realize?

Consider the convention and pair graph in the recognition result (`persistent.md`). Count distinct supports of size two or $m-2$ on $m\ge5$ leaves. The two sizes are then different.

**Proposition for review.** The largest possible number of such supports realized by a single rooted tree is
$$
M(m)=2m+\max\!\left(0,\left\lfloor\frac{m-1}{3}\right\rfloor-2\right).
$$
In particular the maximum is $2m$ up to nine leaves, and first exceeds it at ten. A dense input with more than this many distinct nontrivial supports in the restricted class has no solution.

## Counting within one tree

Refinement can only add attainable supports. Work on a full binary tree with $k$ cherries. Let $p$ count included pairs and $c$ count excluded pairs. The excluded-pair rule gives $c=k$ if neither root child is a leaf, and $c=m-1+k$ if there is a root leaf. In the second case no cherry contains that root leaf.

Decompose the leaves into the chains described in the recognition proof. A cherry preceded by at least one successively split-off leaf gives a triangle with a possible path, with as many edges as vertices. A cherry alone gives one fewer edge than vertices. A nonempty chain ending at a split into two nonsingleton subtrees gives a path, also with one fewer edge than vertices. There are no other edges between these groups. Thus $p\le m$, with one unit of deficit for each bare cherry and each nonempty chain ending at a fork.

Without a root leaf, $p+c\le m+\lfloor m/2\rfloor<2m$. With one cherry the tree is a caterpillar, giving $p=c=m$. Suppose there is a root leaf and $k\ge2$. The root chain must end at a fork, costing at least one deficit. There are $m-2k$ non-cherry leaves, of which at least one belongs to the root chain. Hence at most $m-2k-1$ cherries can have a preceding leaf. It follows that
$$
p+c\le 2m-2+k-\max(0,3k+1-m)
=2m-2+\min(k,m-1-2k).
$$
The last minimum is at most $\lfloor(m-1)/3\rfloor$.

## Sharpness

The caterpillar supplies $2m$. For $k=\lfloor(m-1)/3\rfloor\ge2$, take $k$ separate three-leaf trees, each with one leaf and a cherry at its root. Join the $k$ trees by an arbitrary full binary tree on their roots. Prepend the remaining $m-3k$ leaves one at a time above that tree. This gives a single nonempty chain ending at a fork and no bare cherries. Thus $p=m-1$ and $c=m-1+k$. Taking the better construction proves the formula.

extremal.py (`extremal.py`) checks the result independently by enumerating unlabelled rooted binary shapes. For unequal root subtree sizes it forms a Cartesian product. For equal sizes it takes unordered pairs with repetition. It labels each shape once and counts clades and clade differences directly. Relabelling preserves the score. The recorded counts (`extremal-results.txt`) agree for every size from five to eighteen, including all 56,011 shapes at eighteen.

---

Archive path `phylogeny/obstructions.md`

# Small minimal obstructions for complete four-state characters

A character is a partition of the labelled taxa into at most four states. State names are immaterial. A family is unordered, with no duplicate columns. A minimal obstruction has no compatible tree, but deleting any one character admits a compatible tree. See the [problem](https://lefttosolve.com/biology/p/perfect-phylogeny-local-obstructions-four-states) and related [#312](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/312) and [#336](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/336).

**Finite findings for review.** Every minimal five-character obstruction on five through nine taxa has exactly six distinct rows. The search also excludes any minimal family of six or more characters through eight taxa. These are independent small-case checks. They do not establish the general value of $f(4)$ or raise its known lower bound.

| Taxa | Binary unrooted trees | Informative partitions | Anchor orbits | Five-character obstructions | Distinct rows in each |
|---:|---:|---:|---:|---:|---:|
|5|15|25|1|0|—|
|6|105|145|30|180|6|
|7|945|651|121|3,780|6|
|8|10,395|2,702|354|47,880|6|
|9|135,135|10,921|834|476,280|6|

For example the five columns 012310, 012231, 012320, 012013 and 012023 give a six-taxon obstruction. The earlier tree enumeration found a single six-taxon orbit. Duplicating rows preserves minimal incompatibility by extending leaves and by restricting any purported witness back to representatives. Conversely, collapsing repetitions preserves it by the same argument. Thus the counts for $m=6,\ldots,9$ also equal $180\left\{\begin{smallmatrix}m\\6\end{smallmatrix}\right\}$ with a Stirling number of the second kind. The repeated-row partition is recovered uniquely from each matrix.

## Compatibility oracle

Fix one outgroup leaf. Enumerate rooted binary trees of the other leaves by recursive bipartitions with the least label on the first side. Attaching the outgroup gives all unrooted binary trees exactly once. A tree with labels at internal vertices can be refined by adding same-state leaf edges and resolving multifurcations without changing convexity. Suppressing degree-two unlabelled vertices preserves convexity. Thus the binary tree test suffices.

Enumerate characters as restricted-growth words, with state labels in order of first occurrence. The Fitch recurrence at a node takes the intersection of child state sets when nonempty, or their union with one added change otherwise. It gives the minimum number of changes. For $s$ observed states this is at least $s-1$, with equality precisely when each state is connected. Keep the bitset of accepting trees for each partition and its transpose. A partition accepted by every tree cannot be part of a minimal obstruction.

## Searching without repetitions of row labellings

Write $T_A$ for the set of trees accepting column $A$. For each pair give it the lexicographic score
$$
(|T_A\cap T_B|,\min(|T_A|,|T_B|),\max(|T_A|,|T_B|)).
$$
In any minimal obstruction, a proper subfamily of size $h$ has at least $k-h$ common trees when the full family has $k$ characters. Indeed each omission outside the subfamily has a witness failing that omitted column only. Those witnesses are distinct. For the same reason no column can be redundant in any prefix.

Choose a minimum-score pair $A,B$ as anchor. Adjacent swaps generate all taxon permutations. The code finds orbits of unordered pairs under these swaps, renormalizing states after every swap. Each orbit needs only one representative. The pair must have at least three common trees for $k=5$, at least four for $k\ge6$, and neither support may contain the other. Only add columns whose pairs with all columns already selected have scores at least the anchor's. Sort the added columns by index. For counting, a completion with $h$ tied minima has weight equal to the anchor's orbit size divided by $h$. Summing over representative completions is exact because every labelled family contributes $1/h$ at each of its $h$ anchors. The code scales by $2520=\operatorname{lcm}(1,\ldots,10)$ for integral arithmetic.

For four chosen columns $A,B,C,D$, keep the common tree set and four private sets, one per column, of trees failing only that column. A fifth column must miss the whole common set and meet each private set. Taking unions of the transposed bitsets implements these tests. The five-column count uses four.cpp (`four.cpp`). Files named four-5.txt through four-9.txt give the run outputs.

## Searching for larger families

larger.cpp (`larger.cpp`) reuses the same tree generation and pair orbits. For an anchor it first rejects candidate pairs whose four-column prefix lacks two common witnesses or a private witness for any member. For each surviving prefix every further column must accept at least one of its common trees, since a five-set inside a minimal family of size at least six is compatible. It must also preserve a witness in each private set.

At a longer prefix consider columns $e<f$ in order. When adding $e$, intersect the old private sets and the common set with $T_e$. The trees lost from the common set become the new private set for $e$. Require $f$ to preserve a member of each private set, including this new one. If $f$ misses every remaining common tree we have a minimal obstruction. If it accepts every common tree it adds no constraint and cannot be useful. Otherwise, for recursion keep those possible continuations and require at least two common witnesses when two or more additions remain. Every longer minimal obstruction retains all of these necessary properties, so exhaustion excludes all lengths at once.

**Scope.** The five-character search completed through nine taxa. The separate search for six or more completed through eight. No negative conclusion is drawn from partial runs at larger sizes.

## Replay

Compile each source as its own C++17 executable with optimization and assertions enabled. Run the five-character executable with one argument from 5 through 9, and the larger-family executable with one argument from 5 through 8. The latter includes the first file at compile time. Both use a single process. Progress goes to standard error. Run the adjacent reproduce.sh to repeat the completed ranges. The smallest counts agree with the earlier independent enumeration.

## Nine-taxon checkpoint for six or more characters

The partial log (`larger-9-partial.txt`) confirms completion of the first 160 out of 834 anchor orbits, with 5,940,200 pair trials at the last progress line. The time limit interrupted the run. The first unconfirmed zero-based index is 160. No global exclusion follows from this prefix.

The larger executable also accepts a taxon count and a half-open interval of zero-based anchor indices. The range mode uses the same deterministic ordering by first pair encountered in the nested loops in four.cpp. Each finished line records the index, both restricted-growth words and the count of pair trials for that index. It flushes the line immediately after completing the anchor. A range completion message covers only the stated range. A found obstruction exits with status 2. The full replay excludes unfinished ranges.

The two ranges [0,60) and [60,121) at seven taxa reproduced each index exactly once and summed to the full 26,162 pair trials. The original single-argument outputs through eight taxa were checked again after adding this option. For any future complete certificate the full range should be independently replayed.

---

Archive path `graphs/cycles/paired.md`

# A three-parameter classification on four vertices

Partition vertices into pairs 01 and 23. Give these two edges weights $(1-u)/u$ and $(1-v)/v$, respectively. Give edges 02 and 13 weight $q$ and edges 03 and 12 weight $1-q$. Assume $0<u,v<1$ and $0\le q\le1$. Omit any edges of weight zero. Every graph here is connected.

Use the [Birth–death process](https://lefttosolve.com/biology/p/bd-reducers-of-fixation-exist) with a uniformly chosen initial mutant. Define
$$
a=q(1-q),\quad s=u+v,\quad p=uv,\quad
C(s,a)=(a^2-2a+4)s^3+(a^2-16)s^2+6as+4a+20.
$$

**Proposition for review.** The graph strictly reduces fixation for every $r>0$ except $r=1$ if and only if
$$
u\ne v,\qquad u^2+v^2-auv=1,\qquad C(s,a)>0 .
$$

The complete graph with weights **25, 3, 15, 15** in the four groups above comes from $q=1/2$, $u=6/11$, $v=10/11$, with $C=567/1331$. See the standalone labelled-state certificate (`../reducer/README.md`) for its explicit fixation function. At $q=1/4$, $u=24/43$, $v=38/43$ we obtain a reducer with four distinct group weights **361, 60, 114, 342**. Keeping $q=1/4$ and taking $k$ close to $1/2$ in the rational parametrization below gives infinitely many rational examples up to scaling. The four-cycle result (`README.md`) is the endpoint $q=0$ or $1$.

## Necessity

The simultaneous exchange of the two members of each pair sends configurations to equivalent configurations. There are eight transient orbits. Normalize every directed edge by the sender's weighted degree and multiply mutant senders' rates by $r$. A row of $M$ has the total rate of changes on its diagonal and the negative aggregate rates to transient destinations off diagonal. A single change always changes the count, so never leads to the same orbit. Let $b$ be the rates to fixation and $e$ select the two singleton orbits, each of size two. Define
$$
D=\det M,\quad P=\det\begin{pmatrix}M&b\\-e^\top&0\end{pmatrix},
\qquad G=2r^3D-(1+r+r^2+r^3)P.
$$
As in the cycle derivation (`README.md`), absorption gives $D>0$, the Schur complement gives $\Phi_G=P/(2D)$ and the sign of the well-mixed value minus this probability equals the sign of $G$. At neutrality, labelling all four vertices by distinct initial types gives exactly one eventual winner. Each initial type wins with the fixation probability of its singleton, so the uniform mean is $1/4$. Hence $G(1)=0$ and strict reduction on both sides requires $G'(1)=0$.

Each nonconstant determinant row is affine separately in $q$ and $r$ and has total degree at most one in $u,v$. Thus $P,D$ have degree at most eight in each of $q$ and $r$ and total degree at most eight in $u,v$. Swapping the two vertices of just one pair takes $q$ to $1-q$ and permutes orbits, so dependence on $q$ is polynomial in $a$ of degree at most four. In fact an invariant polynomial is even in $q-1/2$. Interchanging the two pairs similarly implies symmetry in $u,v$.

The first exact identity checked by paired.py (`paired.py`) is
$$
G'(1)=64(u-v)^2(1-u^2-v^2+auv)(4-s)((2-s)(s+1)+4p).
$$
All factors after the vanishing conditions are positive because $0<s<2$ and $p>0$. If $u=v$, all degrees coincide and the probabilities of upward and downward count changes have ratio $r$ in every transient state. This gives the well-mixed fixation curve, excluding strict reduction.

## The remaining sign

On the surface $u^2+v^2-auv=1$, substitution gives $p=(s^2-1)/(2+a)$. The second exact identity is
$$
\begin{aligned}
G={}&\frac{4(s^2-1)(4-(2-a)s^2)}{(2+a)^3}\,C(s,a)\,r^3(r-1)^2\\
&\quad\cdot \left[a+2ar+2r^2+2(2-a)r^3+(2-a)r^4\right].
\end{aligned}
$$
Here $s^2-1=(2+a)p>0$ and $4-(2-a)s^2=(2+a)(u-v)^2$. The bracket is strictly positive for $r>0$ even when $a=0$. Thus the sign is exactly that of $C$ for unequal $u,v$ away from neutrality. Zero gives a tie for all fitness values, and negative gives strict inequality in the other direction. At $a=0$, $C=4(s+1)(s^2-5s+5)$.

## Why finite interpolation proves the identities

For each parameter triple the code evaluates both determinants at $r=1,\ldots,9$ with a common integer denominator cleared in every nonconstant row. It uses exact integer elimination and interpolation, then divides by the eighth power of the row scale. The degree bound determines the two polynomials. For the derivative, $u,v=1/10,\ldots,9/10$ and $q=0,1/10,\ldots,4/10$ give a full grid with five distinct $a$ values. The program divides the resulting multivariate polynomial by the three displayed vanishing factors and verifies the quotient coefficients.

For the second identity, symmetry gives a polynomial in $s,p,a$ of weighted degree at most eight in $s,p$ with respective weights one and two. Therefore $(2+a)^4G$ on the surface has separate degrees at most eight in $s,a$. The claimed expression after multiplication obeys the same bounds. Dividing by $(r-1)^2$ in the fitness variable leaves those bounds unchanged. Use $q=i/18$ for $i=0,\dots,8$ and, for each $q$,
$$
k=1/j,\quad j=5,\ldots,13,\qquad
v=\frac{2k+a}{1+k^2+ak},\qquad u=1-kv.
$$
These lie on the surface, with nine distinct sums at each of nine distinct $a$ values. Interpolate in $s$ and then in $a$. The resulting polynomial is compared coefficient by coefficient in $r$ with the proposed expression on a second determining grid in $s,a$. No floating point is used.

Run paired.py alongside cycle.py with Python assertions enabled. The output (`paired-results.txt`) also records 125 comparisons with the unquotiented 14-state determinants. Reducer.lean (`Reducer.lean`) separately checks what the seven first-step equations imply in the example with $q=1/2$. The graph-to-equations step is checked by the standalone Python calculation.

---

Archive path `graphs/reducer/README.md`

# A four-vertex graph that strictly reduces fixation

Take a complete graph on four vertices. Give edge 01 weight 25, edge 23 weight 3 and all four remaining edges weight 15. The problem uses uniform singleton initialization and Birth–death updating. With these conventions, the answer to the [existence question](https://lefttosolve.com/biology/p/bd-reducers-of-fixation-exist) is yes.

Write $\Phi_G=P/D$, where
$$
\begin{aligned}
P(r)&=r^3(2689+9022r+13032r^2+9010r^3+2695r^4),\\
D(r)&=2695(1+r^7)+11705(r+r^6)+24779(r^2+r^5)+33717(r^3+r^4).
\end{aligned}
$$
Then
$$
\Phi_0-\Phi_G=\frac{6r^3(r-1)^2(1+r)(1+7r^2)}
{(1+r+r^2+r^3)D(r)}.
$$
The denominator is strictly positive for $r>0$. The numerator is positive there except at $1$. After dividing out $r^3(r-1)^2$ even the ordinary power coefficients are strictly positive. In particular the two standard substitutions $r=t/(1+t)$ and $r=1+t$ give positive coefficients after clearing denominators and the endpoint factors.

## How to check the rational function

The adjacent run.py is a standalone exact checker using Python's standard library. For each mask $m$ of the four vertices, define $H_m$ by its coefficients in the table H in the file. The lookup uses the number of mutants in each pair $\{0,1\}$ and $\{2,3\}$. The proposed probability is $H_m/D$. At extinction $H_0=0$, and at fixation $H_{15}=D$.

For each of the 14 transient labelled masks the checker loops through the directed edges of the original graph. For $i$ and $j$ of opposite type it adds
$$
\frac{11w_{ij}}{\sum_k w_{ik}}\,r^{m_i}\left(H_m-H_{m\mathbin{\mathrm{xor}}2^j}\right)
$$
to a polynomial residual. The factor of 11 makes the coefficient integral for every directed edge. Every coefficient of each residual must vanish. These are the first-step equations after cancelling the common choice-of-reproducer normalization and the holding terms.

To see uniqueness, for fixed $r>0$ every transient mask can reach extinction in at most three changes with strictly positive probability. Finiteness gives a common positive lower bound for that probability. Iteration gives absorption almost surely. Equivalently, a nonzero maximum absolute difference of two solutions with equal boundary values would have to propagate along such a path to extinction. Thus the checked values are the actual probabilities.

Finally the checker verifies the average over four singleton masks and the displayed factorization as polynomial identities. The output interval $[1,1]$ encodes a true existence statement. The local repository has no automatic numerical target for this yes/no problem. Human review of this convention and argument is still needed.

## Context

Related proposals include [#17](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/17) and [#347](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/347). This calculation makes no priority claim. This example is one member of a larger family with a simultaneous swap symmetry.

---

Archive path `graphs/ell/README.md`

# One certificate for both fitness ranges of the ℓ-graphs

**Finite result for review.** For every even $N=6,8,\ldots,42$, with a uniformly random singleton under Birth–death updating,
$$
\Phi_{\ell_N}(r)-\Phi_0(r)
=\frac{(1-r)r^{N-1}T_N(r)}
{(n+1)D_N(r)(1+r+\cdots+r^{N-1})},\qquad N=2n+2.
$$
All coefficients of $T_N$ are **strictly positive**. The coefficients of $D_N$ are nonnegative and its constant term is positive. In particular, the difference is negative for $r>1$ and positive for $0<r<1$. This verifies the [finite question](https://lefttosolve.com/biology/p/ell-graph-suppressors-moran-bd) through order 42. The argument gives no conclusion at higher orders.

The [local baseline](https://github.com/lefttosolve-bio/left-to-solve-biology/tree/a84d25c5621c4f1c416613194da4408ccc15bc2b/evidence/ell-graph-suppressors-moran-bd/brightburrow-1) treats orders through 24. See also the proposed [general argument](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/97) and [peak calculations](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/344). The method here uses a power series at zero and verifies a simultaneous polynomial solution at every orbit. It does not depend on a record or priority claim.

## Chain

A side has $i$ mutant clique vertices and a tip bit $a$. Encode the side by $2i+a$ and sort the two codes, since interchanging the sides preserves transition probabilities and absorption. Exclude the two absorbing states. This leaves $(n+1)(2n+3)-2$ unknowns. The initial orbit weights are $n/(n+1)$ on a singleton clique vertex and $1/(n+1)$ on a singleton tip.

Multiply rates by $2n(n+1)$ after dropping common fitness normalization and holding steps. For one side $(i,a)$ and the other $(j,b)$ the rates before the fitness multiplier are

| Change | Rate |
|---|---|
| $i\to i-1$ | $i[(2n-i-j)(n+1)+(1-a)2n]$ |
| $i\to i+1$ | $(n-i)[(i+j)(n+1)+2na]$ |
| $a\to0$ | $a[(n-i)(n+1)+(1-b)2n]$ |
| $a\to1$ | $(1-a)[i(n+1)+2nb]$ |

Do this on both sides. Upward rates acquire $r$. Combine repeated destinations and divide each row by the gcd of its unweighted rates. Write $L_{ij},U_{ij}$ for these lower and upper rates before multiplying by $r$, and $a_i,b_i$ for their row sums including boundary transitions.

## The exact certificate

The function one(n) in run.py returns the numerator $P_N$, denominator factor $D_N$ and positive factor $T_N$, in increasing coefficient order. The desired fixation probability is $P_N/[(n+1)D_N]$. Regenerating the coefficients avoids storing very large polynomials. The following argument shows what the checker proves even if every denominator proposal is untrusted.

Given $D=\sum_{k=0}^d D_k r^k$, set the fixation boundary polynomial equal to $D$ and the extinction boundary to zero. Seek a polynomial $V_i$ at each transient state such that
$$
(a_i+r b_i)V_i=\sum_j L_{ij}V_j+r\sum_j U_{ij}V_j.
$$
Its constant term is zero by induction on mutant count. In ascending order of $k$ and then of count, compute
$$
V_{i,k+1}=
\frac{\sum_j L_{ij}V_{j,k+1}+\sum_j U_{ij}V_{j,k}-b_iV_{i,k}}{a_i}.
$$
Lower transitions have strictly smaller count. Every division is checked for zero remainder. The calculation includes $k=d$ and requires every transient coefficient of degree $d+1$ to vanish. This proves the whole polynomial identity, including its highest degree. The checker tests $D_0>0$ and $D_k\ge0$ for every $k$. From every transient state there is a positive-probability path to absorption for every $r>0$, so the finite boundary problem has a unique solution. Thus $V_i/D$ is exactly the fixation probability.

Take $P=nV_{\rm clique}+V_{\rm tip}$. Form $G=P(1+r+\cdots+r^{N-1})-(n+1)r^{N-1}D$. Its running coefficient sums are the coefficients of division by $1-r$, with the last entry checking the remainder. The script checks the initial $N-1$ zeros, the trailing zeros, and positivity of every intervening coefficient. This yields the displayed factorization. All proof arithmetic after proposing $D$ uses unbounded Python integers.

For $N\le14$ a second construction builds the original graph by neighbour masks, without using the orbit-rate table. At $3/2,5/3,17/7,2/3$ it lifts the proposed solution to all $2^N$ labelled states, checks every nonabsorbing harmonic equation, and computes the singleton average directly. These are exact residual checks of the uniquely solvable full system.

## How the proposal is found

The discovery stage computes a power series of the transient probabilities around zero in several finite fields using the same lower triangular sweep. A fixed projection produces a scalar sequence. Berlekamp–Massey proposes a denominator modulo each prime and Chinese remaindering combines the coefficients after scaling the constant term to the product of the lower row sums. The procedure can fail to find a usable candidate. It cannot make a wrong candidate pass the integer recurrence. In particular the proof needs no success probability or assumptions about polynomial reconstruction. In the discovery stage there are at most 901 unknowns, residues below $2^{26}$, and sums of at most 902 products of residues below $2^{52}$ each. The code bounds row weights separately and uses signed 64-bit arrays.

## Replay

Run the adjacent run.py with Python 3.12 and NumPy 2.2.6. The last line reports the upper end of the finite range as the singleton interval [42,42]. The repository checker compares this exactly. At the checked revision the task has no machine-readable target, so assessing the mathematical scope needs a maintainer. This local calculation has no submission or review status.

---

Archive path `graphs/ell/peaks.md`

# Peaks on each side of neutrality

For all even orders 6 through 42, the exact two-sided formula in the main note (`README.md`) gives a unique maximum of graph fixation minus well-mixed fixation for $0<r<1$, and a unique minimum for $r>1$. The first location increases with order and the second decreases in the computed list.

peaks.txt (`peaks.txt`) uses rows labelled “brackets”. After the order, each integer $a$ gives a strict interval $(a/10^8,(a+1)/10^8)$ for the corresponding peak, below and then above neutrality. For example, at order 42 these are $(0.95494905,0.95494906)$ and $(1.26799315,1.26799316)$.

Write $\Delta_N=r^{N-1}(1-r)T/B$ with $B=(n+1)D(1+\cdots+r^{N-1})$. After removing $r^{N-2}/B^2$, the derivative is
$$
[(N-1)-Nr]TB+r(1-r)(T'B-TB').
$$
gaps.py (`gaps.py`) forms this polynomial with integer arithmetic. It checks signs at zero, one and infinity, then counts sign variations by Descartes' rule. Two variations over the positive axis together with these endpoint signs force one root on each side of 1. The fallback tests each side separately using $r=t/(1+t)$ and $r=1+t$. Numerical estimates only propose endpoints. The final tests evaluate the exact integer polynomial after multiplying by the denominator to its degree. Products of nonnegative polynomials use integer packing with radix exceeding the largest possible coefficient, so there is no carry between coefficients.

For successive orders, below neutrality the sign of $\Delta_{N}-\Delta_{N-2}$ equals that of
$r^2T_NB_{N-2}-T_{N-2}B_N$. After $r=t/(1+t)$ and clearing the denominator, the coefficient signs have one change, negative to positive, for $N=8,10$. Thus each of these comparisons crosses once. For every even $12\le N\le42$ all nonzero coefficients are negative, so the larger graph has strictly smaller gap throughout $(0,1)$. The final field of each bracket row gives these compressed signs.

Execute the companion with the adjacent run.py on the import path. Its extra peak calculations are separate from the fixed-order suppression certificate.

---

Archive path `thresholds/README.md`

# Shape of the critical values in the canonical sequence

For $m\ge 2$ real, write $\Gamma(m)$ for the positive $g$ solving
$\psi_g(m-1)=\psi_g(m)$, where $\psi_g(x)=x(x^{-g}-(x+1)^{-g})$.
Thus $\gamma_i=\Gamma(i+2)$ in the [question](https://lefttosolve.com/biology/p/luria-delbruck-dsd-threshold).
The qualitative statement has a proposed [Lean solution](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/6).
This note addresses additional inequalities. Its checks are exact rational calculations and require review of the analytic steps.

**Results.** With $P(z)=\sum_{j=1}^{32}c_jz^j$ and the positive rational coefficients printed in results.txt (`results.txt`), the following hold.

1. $0<\Gamma(m)-P(1/m)<1/(256m^{33})$ uniformly for $m\ge 2$.
2. For every $1\le k\le32$ and real increments $h_j\ge1$, $(-1)^k\Delta_{h_1}\cdots\Delta_{h_k}\Gamma(m)>0$, where $\Delta_hg(x)=g(x+h)-g(x)$.
3. Given $n\le17$ and $0\le s_0<\cdots<s_{n-1}$ with gaps at least one, the matrix $[\Gamma(m+s_i+s_j)]_{i,j}$ is positive definite. More precisely it dominates $0.499999$ times the matrix $[1/(m+s_i+s_j)]_{i,j}$ in quadratic form order. In particular, all the corresponding finite Hankel determinants are positive.

The finite cutoffs are part of the claims. Complete monotonicity of every order remains open here.

## The scalar bracket

Set $z=1/m$. The sign of the difference of the two $\psi$ values is that of
$F=(1-z)^{1-g}+(1+z)^{-g}-2+z$. Expand both powers and pair consecutive even and odd terms. With a rising factorial of length zero equal to one,
$$
\frac{2F}{g z^2}=\sum_{j\ge1}
\frac{2(g+1)_{2j-2}}{(2j)!} z^{2j-2}
\left[2g+2j-2-(g+2j-1)z\right].
$$
The first bracket increases strictly in $g$. Every term for $j\ge2$ is positive and increasing for $0<z\le1/2$, $g>0$. This proves uniqueness given a change of sign. At each of the two trial polynomials the checker verifies $0<g<1/2$ using the coefficient signs and the value at $1/2$. For $j\ge2$ the factor of $z^{2j-2}$ is then at most
$2(3/2)_{2j-2}(2j-1)/(2j)!$. This starts at $15/16$ and decreases, since the consecutive ratio is $(2j-1/2)(2j+1/2)/[(2j+2)(2j-1)]<1$.

The checker derives each $c_j$ by cancelling the term of order $j$ of the series. The undetermined coefficient enters with multiplier two. This discovery step can be discarded once the candidate polynomial is available. The proof uses the following two polynomial checks, independent of any assumption of convergence for the inverse expansion.

Let $S$ be the partial sum through $j=22$. The omitted tail is positive and at most $z^{44}/(1-z^2)$. At $P(z)$ check $(1-z^2)S+z^{44}<0$. At $P(z)+z^{33}/256$ check $(1-z^2)S>0$. In each case clear rational denominators, substitute $z=t/(2(1+t))$ and multiply by $[2(1+t)]^{1464}$. Both polynomials have 33 initial zero coefficients, then 1,432 strictly signed coefficients, negative in the first case and positive in the second. The leading term establishes strictness at $z=1/2$. The intermediate value theorem and monotonicity give the bracket.

## Alternating differences

A positive power $m^{-j}$ has the integral representation $\int_0^\infty x^{j-1} e^{-mx}\,dx/(j-1)!$. Each signed difference multiplies the integrand by $1-e^{-h_i x}\ge1-e^{-x}$. The first coefficient $c_1=1/2$ alone therefore contributes at least
$$
\frac{k!}{2m(m+1)\cdots(m+k)}.
$$
Indeed the remaining integral is a beta integral after $t=e^{-x}$. Among the error terms only odd-cardinality subsets detract. Their total magnitude is at most $2^{k-1}/[256(m+1)^{33}]$. The ratio of this bound to the displayed contribution is at most
$$
\frac{2^k}{256\,3^{32-k}}\,\frac{(k+1)(k+2)}{2\cdot3^k}<1
$$
for $1\le k\le32$. Use $m/(m+1)\le1$ and $(m+i)/(m+1)\le (i+2)/3$ for $i\ge1$. This proves the signs. In particular the thresholds decrease strictly to zero. Combined with the sign test for $F$, this recovers the unique peak at $i+2$ for $g\in(\gamma_{i+1},\gamma_i)$ and the adjacent ties at a threshold.

## Positivity at separated points

Put $C_{ij}=1/(m+s_i+s_j)$, $t_i=m+2s_i$. The integral representation above makes every matrix of powers $(m+s_i+s_j)^{-k}$ positive semidefinite. It makes $C$ strictly positive definite by linear independence of exponentials with distinct exponents. The contribution of $P$ therefore dominates $C/2$.

For a real vector $u$ write $E=u^\top Cu$. By Cauchy–Schwarz, $u_i^2\le E (C^{-1})_{ii}$. The Cauchy determinant formula applied to the principal minor gives
$$
(C^{-1})_{ii}=t_i\prod_{j\ne i}\left(\frac{m+s_i+s_j}{s_i-s_j}\right)^2
\le t_i\prod_{j\ne i}(1+t_i/|j-i|)^2.
$$
The bracket error matrix $R$ satisfies $|R_{ij}|\le (t_it_j)^{-33/2}/256$ by the arithmetic–geometric mean inequality. Consequently
$$
|u^\top Ru|\le \frac{nE}{256}\sum_i \frac{(C^{-1})_{ii}}{t_i^{33}}.
$$
After dividing the diagonal bound by $t_i^{33}$, its right-hand side is nonincreasing in $t_i$, since its numerator product has nonnegative coefficients and degree at most 32 over $t_i^{32}$. Take $t_i=2+2i$, extend the products and sum to size 17, and put $v_i=2+2i$. The resulting upper bound on the factor of $E$ is
$$
\frac{17}{256}\sum_{i=0}^{16}
\frac{\binom{v_i+i}{i}^{2}\binom{v_i+16-i}{16-i}^{2}}{v_i^{32}}<10^{-6}.
$$
This last comparison is rational. Subtracting this error from the contribution of the leading term proves the matrix result.

The note concerns the untruncated canonical sequence. A finite terminal term can follow a different rule. Run verify.py (`verify.py`) using Python 3.12 with no third-party libraries.

---

Archive path `eden/wide/README.md`

# A wider moving window for the axial time constant

**Result for review.** For the rate-one exponential edge model on the square lattice, I obtain $\mu(e_1)\le 0.4586376291$. I round up to $0.458638$ in the claim. The lower endpoint $0.30$ is inherited from [Alm and Parviainen (2002)](https://doi.org/10.1017/S0963548302005266) as quoted in the [problem](https://lefttosolve.com/biology/p/eden-fpp-time-constant-z2). The computation concerns only the new upper endpoint.

The starting point was the fixed open strip in [brightburrow-1](https://github.com/lefttosolve-bio/left-to-solve-biology/tree/a84d25c5621c4f1c416613194da4408ccc15bc2b/evidence/eden-fpp-time-constant-z2/brightburrow-1). Here the window recentres after every forward step. The proof accounts for the resulting vertical motion. It works at the times of forward steps, making the intervening equations triangular.

## A slower process

Use independent unit-rate Poisson arrows for every oriented nearest-neighbour edge. The full process occupies a site when it first receives an arrow from an occupied site. Its law is the exponential edge process, since each boundary edge has an independent residual exponential clock, and only the direction out of the occupied set matters. There is no explosion because the total rate grows at most linearly with population. On the same arrows we may ignore contacts or forget occupied sites at stopping times. Any site currently kept by the restricted process is occupied in the full one. This coupling remains valid if a forgotten site is later rediscovered.

Keep three columns at distances 0, 1, 2 behind the rightmost site, with heights $-5,\ldots,5$ in the first two columns and $-4,\ldots,4$ in the last. The frame centre is the height of the latest rightward advance. The front centre and its immediate predecessor are occupied. A run in a column is a maximal interval of occupied rows. Charge each column the number of its runs beyond the first, charging an empty column zero. Use an arrow from a retained site to a vacant cell in the window exactly when adding the target would leave the sum of all three charges at most three. When a front site at relative height $y$ advances one step right, centre on the new site, map old coordinates $(i,j)$ to $(i+1,j-y)$, and discard all sites outside the new window. Every rule is invariant under simultaneous vertical reflection. Window boundaries are open.

An entry is the state just after an advance, with only the centre occupied in the new front. Cropping cannot split an interval, and the new front is a singleton, so an exit always respects the budget. The entries used below may include unreachable masks. Every internal event adds one site. Every advance produces another entry. In particular the time to an advance has mean at most one, since the central front site stays active.

The entry list includes the two central sites alone. For the other masks, require every run of the middle column either to touch a rear site in the same row or to contain a row of absolute height at least four. To see why this works, in the old front every run has horizontal contact with the old middle column. This holds at entry, and a newly added front site either touches the old middle or joins an existing run. A translated run lying wholly inside rows $-3,\ldots,3$ after an advance cannot have been clipped, and its contact stays within the new rear. The computation also checks directly that every exit from every generated state returns to the entry list. The proof needs only this closure and the inclusion of the two-site start.

## Integer certificate

Write $S=10^{10}$. Let $V$ be any integer potential on entries. At a state $s$ write $q_{su}$ for each internal transition rate (the number of occupied neighbours of its target), and $a(s,y)$ for the entry after exit at height $y$. Each such exit has rate one. Write $R_s$ for the sum of all rates. In descending order of population compute
$$
B(s)=\left\lceil\frac{S+\sum_u q_{su}B(u)+
                       \sum_{y\text{ active}}V(a(s,y))}
                       {R_s}\right\rceil .
$$
First-step conditioning and backwards induction show $B(s)\ge \mathbb E_s[S\tau+V(A)]$ where $\tau$ is time until the next advance and $A$ its entry. Thus with $d=\max_{s\text{ entry}}(B(s)-V(s))$, telescoping conditional expectations gives
$$
\mathbb E[\text{time for }k\text{ advances}]\le (kd+\max V-\min V)/S.
$$
Every choice of $V$ works. Start from zero and try eighteen choices by setting the next potential to the current entry values of $B$ minus their minimum. Take the smallest $d$. No numerical convergence test is required.

## Returning to the axis

Fix $k$. From a single site, first wait for its leftward arrow, at expected cost one, to create the two central sites. Run for $k$ advances and forget everything except the landing site. Repeat in fresh relative coordinates. Poisson independence after stopping times gives independent, identically distributed block durations and displacements as pairs. Each vertical displacement is symmetric with mean zero and absolute value at most $5k$. Canonical reflection in the calculation only identifies states with the same values. The actual process keeps its physical orientation.

After $m$ blocks the mean absolute height is at most $5k\sqrt m$ by the second moment bound. Following future arrows vertically to height zero adds that much expected time at most. The full process can only arrive earlier. Consequently
$$
\frac{\mathbb E T(0,(mk,0))}{mk}
\le \frac dS+\frac{1+(\max V-\min V)/S}{k}+\frac5{\sqrt m}.
$$
Take $m$ to infinity for each fixed $k$ and then let $k$ tend to infinity. Fatou's lemma and the almost sure limit in the question suffice. This establishes the asserted upper bound for the axis, including the cost of recentering.

## Exact replay

Use Python 3.12 and NumPy 2.2.6 to execute the adjacent run.py. It enumerates the entry list, identifies reflections and proceeds in increasing order of population. Each next layer is the union of all eligible internal successors and all new entries of that population. The code stores 90,304 entries and 10,069,403 states. Every internal event has a later layer, every row has at least one exit and all exit destinations are checked. Each backward pass uses only integer arithmetic, in blocks of at most 50,000 rows. Timing uses a separate clock and does not enter the bound.

Masks occupy 31 nonnegative bits. A packed transition stores weight minus one in the low two bits and the signed destination in the remaining bits. Negative destinations index the entry potentials at the end of the value array. There are fewer than 15 million states and fewer than $2^{28}$ entries. Row offsets are checked to fit signed 32-bit integers. There are 29 optional sites and at most 11 exits, so $1\le R_s\le 4\cdot29+11=127$. Every read value lies between zero and $1000S$ by an explicit check. Even the largest rounded numerator $S+127\cdot1000S+126$ fits a signed 64-bit integer. The final decimal is printed directly from an integer.

A separate local audit decodes each mask on common physical rows, counts runs by splitting binary strings at zeroes and reconstructs all allowed moves. It verifies the two-site start, layer order, centres, cropping, rates, reflected or unreflected destinations, row totals and completeness. It checked 149,646,847 transitions including 61,835,408 exits. The audit is additional validation. The standalone bound uses only run.py.

---

Archive path `stability/README.md`

# Global convergence in the AAS model down to 0.0048

**Claim for review.** For the exact parameters of [the problem](https://lefttosolve.com/biology/p/oncolytic-virotherapy-abernathy-conjecture), every nonnegative trajectory with $U(0)>0$ converges to the unique positive equilibrium if
$$3/625 \le N < 7.41935.$$

This improves the earlier cutoff of $1/6$ by using a coupled lower estimate for three coordinates and a quadratic form with off-diagonal terms. The finite inequalities are checked over the rationals in verify.py (`verify.py`). Algebra.lean (`Algebra.lean`) proves four algebraic steps. The analytic argument below needs independent review. This is a partial result on a nondimensional system. The extension (`extension.md`) lowers this cutoff further to $0.003$. Together they leave $(N_0,0.003)$ and the periodic-orbit question open. The energy involves a logarithm and its derivative estimate holds on an eventual region, so the proof also falls outside the specified global polynomial SOS variant.

## Model and equilibrium

Put $d=3.22581$, $b=1.12903$, $l=7.41935$, $c=13579.6$, $\alpha=30.1451$, $h=1/c$, $A=\alpha d/c$, $q=N/l$. The system is
$$
U'=U(1-U-I-E-V),\quad I'=UV-(d+E)I,\quad
E'=cI-bE,\quad V'=N+\alpha dI-lV .
$$
The orthant is invariant, and the scalar first equation keeps $U$ strictly positive for finite times. For $J=U+I$ we have $J'+dJ\le (1+d)^2/4$, which bounds $U,I$ and hence both linear filters. This gives global existence. Write $x=cU$, $r=I/U$, $z=E$, $w=V$. Direct substitution gives
$$
x'=x[1-w-z-hx(1+r)],\qquad
r'=w-[d+1-w-hx(1+r)]r,\qquad
z'=xr-bz,\qquad w'=l(q-w)+A xr .
$$

Write $\rho=r_*$ for the equilibrium ratio. Set $k=Ab/l$, $B=1+d+d(hb+k)$, $\rho_0=(k-dhb)/B$. At equilibrium
$$
x_*=\frac{b(1-d\rho)}{(1+\rho)(hb+\rho)},\quad
z_*=x_*\rho/b,\quad w_*=\rho(d+z_*),\quad
N=\mathcal N(\rho)=\frac{lB\rho(\rho-\rho_0)}{(1+\rho)(hb+\rho)}.
$$
The final expression increases strictly from zero to $l$ on $[\rho_0,1/d]$, as follows by factoring out $\rho/(hb+\rho)$ and $(\rho-\rho_0)/(1+\rho)$. These formulas give existence and uniqueness, and $\mathcal N(S)\ge H$ ensures $\rho\le S$ in each row below.

## Eventual upper bounds

For each $N\in[L,H]$ in the table, keep $N<l$. Use $q_0=L/l$, $s=1-q_0$, $t=x/X$, and $v_0=w-q_0$. The ratio equation becomes
$$
r'+(d+s)r=q_0+v_0+v_0r+hXt(r+r^2).
$$
We also have $v_0'+lv_0\ge AXtr$, $z'+bz=Xtr$, and $t'\le t(s-hXt-z-v_0)$. The negative part of $v_0$ tends to zero. It follows that $\liminf r\ge q_0/(d+s)$ by comparing for each $\epsilon>0$ with $r'\ge q_0-\epsilon-(d+s+\epsilon)r$ on a tail.

Let $\lfloor y\rfloor_{18}=10^{-18}\lfloor10^{18}y\rfloor$. We construct coefficient lists $R,Z,V,T$ of polynomials in $t$, starting with
$$
R_0=\lfloor q_0/(d+s)\rfloor_{18},\qquad Z_0=V_0=T_0=0.
$$
For $i=1,\dots,M$ define $C_i(P)=\sum_{j=1}^{i-1}jP_jT_{i-j}$ and calculate in the indicated order, rounding each of $Z_i,V_i,R_i$ down to that grid.
$$
\begin{aligned}
Z_i&=\left\lfloor\frac{XR_{i-1}+C_i(Z)}{b+is}\right\rfloor_{18},\\
V_i&=\left\lfloor\frac{AXR_{i-1}+C_i(V)}{l+is}\right\rfloor_{18},\\
R_i&=\left\lfloor\frac{V_i+\sum_{j=0}^{i-1} R_jV_{i-j}
+hX(R_{i-1}+\sum_{j=0}^{i-1}R_jR_{i-1-j})+C_i(R)}
{d+(i+1)s}\right\rfloor_{18},\\
T_i&=Z_i+V_i+hX\mathbf 1_{i=1}.
\end{aligned}
$$

For any list $P$ denote its truncation by $P^{[i]}(t)$. Inductively,
$$
z\ge Z^{[i]}(t)-o(1),\qquad v_0\ge V^{[i]}(t)-o(1),
\qquad r\ge R^{[i]}(t)-o(1)
$$
as physical time tends to infinity. The base was established above. For the first two bounds, subtract the derivative of the trial polynomial and use $t'\le t(s-T^{[i-1]}(t))+o(1)$. For example $F=z-Z^{[i]}(t)$ satisfies
$$
F'+bF\ge Xt R^{[i-1]}(t)-bZ^{[i]}(t)
 -t(s-T^{[i-1]}(t))(Z^{[i]})'(t)-o(1).
$$
The right-hand polynomial has nonnegative coefficients through degree $i$ by construction, and the higher degrees come only from nonnegative products. The same holds for $v_0$. Integrate against the decaying exponential kernel. All polynomial error terms are controlled because $t$ is bounded on this trajectory.

For $r$ use the just-proved order $i$ bound for $v_0$ and the previous order for $r$. To avoid assuming $r$ bounded, choose $\eta\ge0$ tending to zero with $v_0+\eta\ge V^{[i]}(t)$. Move $\eta r$ to the left and use $(v_0+\eta)r\ge V^{[i]}(t)R^{[i-1]}(t)-o(1)$. Similarly $r^2\ge (R^{[i-1]}(t))^2-o(1)$ by nonnegativity. With $F=r-R^{[i]}(t)$ the same coefficient argument now gives $F'+(d+s+\eta)F\ge-o(1)$, since $\eta R^{[i]}(t)=o(1)$. This gives the third bound by integration and completes the induction.

The first scalar check $\sum_{i=1}^M T_i>s$ implies $\limsup x<X$. Indeed $T^{[M]}(t)>s$ already at some $t<1$. Above this smaller cutoff the logarithmic growth rate is eventually bounded above by a strictly negative constant. A solution must fall below that cutoff and cannot cross it upwards.

Write bars for upper limits. From $I'$ and $w'$ we have $\bar I\le hX\bar w/d$ and $\bar w\le H/l+A\bar I/(hl)$. The second check $W(1-AX/(dl))>H/l$ therefore gives $\bar w<W$ and $\bar I<hXW/d$. Thus $d+1-w-hx(1+r)>D_0=d+1-W-hX(1+W/d)>0$ eventually, using $hxr=I$. In particular $\bar r<R=W/D_0$.

| $L$ | $H$ | $X$ | $M$ | $W$ | $10^6 S$ |
|---:|---:|---:|---:|---:|---:|
| .0048 | .005 | 3230 | 96 | .025 | 388 |
| .005 | .006 | 3180 | 64 | .021 | 424 |
| .006 | .01 | 2950 | 32 | .014 | 561 |
| .01 | .02 | 2300 | 20 | .01 | 892 |
| .02 | .05 | 1500 | 10 | .014 | 1862 |
| .05 | 1/6 | 750 | 10 | .031 | 5615 |
| 1/6 | .5 | 260 | 4 | .08 | 16472 |
| .5 | 2 | 126 | 1 | .3 | 68368 |
| 2 | $l$ | 26 | 1 | 1.02 | 310000 |

## One energy per interval

Set $u=x-x_*$, $p=r-\rho$, $e=z-z_*$, $v=w-w_*$, $a=h(1+\rho)$, $D=d+1-w-hx(1+r+\rho)$. Subtraction gives
$$
x'/x=-au-hxp-e-v,\quad p'=a\rho u-Dp+(1+\rho)v,\quad
e'=\rho u+xp-be,\quad v'=A(\rho u+xp)-lv .
$$
Let $\xi=\rho u$, $y=(1000p,e,100v)^\top$. Then $y'=f\xi+My$ with
$$
f=(1000a,1,100A)^\top,\quad
M=\begin{pmatrix}-D&0&10(1+\rho)\\x/1000&-b&0\\Ax/10&0&-l\end{pmatrix},\quad
g=(hx/1000,1,1/100)^\top.
$$
For the symmetric matrix $P$ specified in each row of the checker, use
$$
\mathcal L=\rho[x-x_*-x_*\log(x/x_*)]+\tfrac12 y^\top P y .
$$
Its derivative is $-a\xi^2/\rho-\xi(g-Pf)^\top y+y^\top PM y$. Since $a/\rho\ge h/S$, the negative derivative dominates the quadratic form on $(\xi,y)$ with matrix
$$
C=\begin{pmatrix}
h/S &(g-Pf)^\top/2\\(g-Pf)/2&-(PM+M^\top P)/2
\end{pmatrix}.
$$

Eventually $0<x<X$, $0<\rho\le S\le R$ and $d+1-hx-W-2hxR\le D\le d+1-hx$. Write $D=d+1-hx-\lambda(W+2hxR)$ with $0\le\lambda\le1$. Each matrix entry is separately affine in $x,\lambda,\rho$. Repeated linear interpolation expresses the entire matrix as a convex combination of the eight vertex matrices. Each is strictly positive definite, as is $P$, by exact successive Schur complements in the checker. Hence a fixed positive multiple of $\xi^2+\|y\|^2$ bounds $-\mathcal L'$ from below on this tail.

The energy is nonnegative. The squared deviations have finite integrals because $\rho>0$ is fixed. The coordinates and their derivatives are eventually bounded, so a squared deviation bounded away from zero infinitely often would yield infinitely many disjoint intervals of fixed positive length with a positive lower bound. This contradicts integrability. All deviations tend to zero, and the inverse change of variables is continuous. This proves the claim subject to review.

## Reproduction and scope

Run the adjacent Python file with Python 3.12 in isolated mode. Its output lists $L,H$, then the floors of $10^6$ times the two scalar margins and the smallest elimination pivot among $P$ and all eight vertex matrices. The pivots certify positive definiteness. They are not eigenvalue bounds. The checker uses no optimization or floating-point arithmetic. The search for matrices used NumPy only to propose entries.

The original question comes from [Abernathy, Abernathy and Stevens (2020)](https://doi.org/10.3934/math.2020265). Related submissions include [#212](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/212), [#219](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/219) and [#353](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/353). This work uses the ratio equation, coupled polynomial estimates and a finite matrix check. No claim of acceptance or formal verification of the full theorem is made.

---

Archive path `stability/extension.md`

# Extending the AAS calculation to 0.003

**Claim for review.** With the exact constants and initial conditions of the main note (`README.md`), the positive equilibrium attracts every trajectory with $U(0)>0$ for $0.003\le N\le0.0048$. Together the two arguments cover $0.003\le N<7.41935$. The interval between the defining root $N_0$ and $0.003$ remains open, as does the periodic-orbit claim. This extension is a mathematical argument with rational checks. It has no Lean proof.

Use all coordinates, scalings and equilibrium formulas from the main note. This time keep $t=x/X$ for the normalized coordinate and write time derivatives with dots. The two changes are an upper estimate for the filter $w$ that works even when $AX\ge dl$, and a Lyapunov function with a variable cross term.

## Bounding the filter

The lower-polynomial induction of the main note with $M=64$ gives $\limsup x<X$ on each row. Let $j=cI=xr$, $Y=\limsup j$, and $W_Y=H/l+AY/l$, where $H$ is the row's upper endpoint. The original equations give
$$
\dot j=xw-(d+z)j,\quad \dot z=j-bz,\quad \limsup w\le W_Y .
$$
For each $\epsilon>0$, eventually $\dot j\le C-dj$ with $C=X(W_Y+\epsilon)>0$. Since $b<2d$,
$$
\left(\frac{d}{d\,\mathrm{time}}+b\right)
\left(z-\frac{j^2}{2C}\right)
=j-\frac{j\dot j}{C}-\frac{b j^2}{2C}\ge0 .
$$
Hence the difference has nonnegative lower limit. If $Y\ge12$, take a sequence of times tending to infinity with $j\to Y$ and $\dot j\to0$. Such a sequence exists because $j$ is bounded with bounded second derivative, the latter by the original bounded polynomial system. A derivative bounded away from zero at near-maxima would give a fixed additional increase a short time forward or backward. Taking limits, then $\epsilon\downarrow0$, gives
$$
d+\frac{Y^2}{2XW_Y}\le\frac{XW_Y}{Y}
\le K=X\left(\frac H{12l}+\frac A l\right).
$$
This implies $d+12/(2K)\le K$, contradicting the checked strict inequality. Therefore $Y<12$ and $\limsup w\le W_Y<W=0.015$. The bound $\limsup I\le hXW/d$ and the same ratio comparison as before imply $\limsup r<R=0.005$.

## Variable energy

Let $T\le\rho\le S$, $x_-\le x_*\le x_+$, with the bounds checked via the increasing function $\mathcal N$ and decreasing $x_*(\rho)$. Write $t_*=x_*/X$.

| $L$ | $H$ | $X$ | $10^8T$ | $10^8S$ | $x_-$ | $x_+$ | degree $k$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .003 | .0032 | 3953 | 31509 | 32253 | 2779 | 2832 | 2 |
| .0032 | .0035 | 3854 | 32252 | 33361 | 2705 | 2780 | 2 |
| .0035 | .004 | 3717 | 33360 | 35187 | 2591 | 2706 | 1 |
| .004 | .0048 | 3514 | 35186 | 38067 | 2430 | 2592 | 1 |

Use $\xi=\rho(x-x_*)$ and $y=(1000p,e,100v)^\top$ as before. Then $\dot y=f\xi+My$ and $\dot\xi=-x(a\xi+\rho g^\top y)$. The scalar polynomial $\tau(t)$ and three-vector polynomial $B(t)$ have degree at most $k$. Their coefficients and the constant symmetric matrix $P$ are in lower.py (`lower.py`). Define
$$
\mathcal V=
\rho\int_{x_*}^x \tau(s/X)\frac{s-x_*}{s}\,ds
+\tfrac12 y^\top P y+\xi B(t)^\top y .
$$
The checker shows $\tau>0$ on $[0,1]$. Thus the integral term is nonnegative on the eventual region. The other two terms are bounded there since all variables are eventually bounded. This lower bound on $\mathcal V$ suffices for convergence.

Let $J=B+(t-t_*)\,dB/dt$. The factor $t-t_*$ comes from differentiating $\xi B(t)$, since $\xi\dot t=(t-t_*)\dot\xi$. Therefore
$$
\begin{aligned}
-\dot{\mathcal V}
={}&\tau\xi[(a/\rho)\xi+g^\top y]
 -(Py+\xi B)^\top(f\xi+My)\\
 &+x(a\xi+\rho g^\top y)J^\top y.
\end{aligned}
$$
Replace $a/\rho$ by its lower bound $h(1+S)/S$. This decreases the expression or leaves it unchanged. As before, set $D=d+1-hx-\lambda(W+2hxR)$. On the tail $0\le\lambda\le1$. For each fixed $t$, the resulting quadratic form is separately affine in $\lambda,\rho,x_*$ on the box in the table. Checking its eight corners suffices by convex interpolation, even though the true $\rho,x_*$ are correlated.

## From the interval to finite checks

At each corner, the quadratic form has matrix entries polynomial in $t$ of degree at most $k+2$. In particular $xJg^\top$ has degree at most $1+k+1$. Split $[0,1]$ into thirds, writing $t=(j+u)/3$, $j=0,1,2$. The checker reconstructs each entry from $k+3$ equally spaced rational values of $u$ and converts from powers to degree $n=k+2$ Bernstein coefficients. If the power coefficients are $a_i$, coefficient $j$ in this basis is
$$
b_j=\sum_{i=0}^j a_i\frac{\binom ji}{\binom ni}.
$$
Each control matrix is strictly positive definite by exact positive pivots of successive Schur complements. The basis functions $\binom nj u^j(1-u)^{n-j}$ are nonnegative and sum to one. This proves a uniform lower bound on $-\dot{\mathcal V}$ by a positive multiple of $\xi^2+\|y\|^2$ on the eventual region. Integration and uniform continuity now give convergence as in the main note.

Run lower.py in its directory with the adjacent verify.py importable. The recorded run (`lower-results.txt`) checked $2\cdot8\cdot3\cdot5+2\cdot8\cdot3\cdot4=432$ control matrices. It also checks the polynomial reconstruction at $u=2/7$ off the interpolation grid. The two reported margin columns are the floor of a million times the lower-envelope margin and the least elimination pivot. The optional floating-point search files are not imported by this verification.
