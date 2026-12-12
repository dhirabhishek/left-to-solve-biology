# A recursive exchange certificate for the uniform Nussinov constant

**Candidate for independent review.** The native macOS run passed the integer checks, exact containment and target comparison. Linux sandbox verification and an independent audit of the coverage argument are pending. Please focus on the induction for R, both path entrances, and how the program checks positive and negative queries.

For the [four-letter random matching problem](https://lefttosolve.com/biology/p/random-rna-max-base-pairs-constant) the proposed bound is

$$
0 \le \beta < 40527/100000 = 0.40527 .
$$

Run `python3 -I run.py` with Python 3.12 and NumPy. The integer checks certify a supersolution for a weighted grammar. The coverage proof below explains why it bounds the expected optimum at every length. The lower endpoint is trivial. This is a bound for the stated random-word model. It does not determine the limit or make predictions for real molecules.

The comparison is with [Aranduil-3, desk candidate 2126](https://github.com/Aranduil/left-to-solve-biology/commit/416dbe2d7fe02ec11636b03e720fcaf3fa23133c), which gives 41/101. The decrease is exactly 6773/10100000. The new ingredients are a preference for freeing the latest possible position, two ways to carry a partial rearrangement into a nested loop, and a recursive test for using a later endpoint in place of a closing position. They let the certificate exclude structures that survive single-level exchanges.

## Choosing one optimum

Write A,U,G,C as 0,1,2,3. Positions can pair if their digits differ by one and their indices differ by at least four. A matching has disjoint endpoints and no crossing arcs. For a word x choose a matching by the following priorities, breaking remaining ties arbitrarily.

1. Maximize the number of arcs N(x).
2. Minimize the integer sum of 2^i over all matched positions i.
3. Maximize the sum of arc lengths.

At equal cardinality, losing the latest position whose matched status changes is an improvement, regardless of changes at earlier positions. This observation is central to the nested exchanges.

The direct items of a loop are its singles and its immediate child arcs with their contents. The exterior also counts as a loop. Group a child (a,d) with the next position x=d+1 if it is a direct single. These disjoint blocks, and the remaining singletons, partition each loop. We call an indicated site **available** if it can be made a direct single without changing the number of pairs, modifying only its own block. Our rules mark a subset of such sites. Alternatives within a block are considered separately.

## A right endpoint can be passed down a chain

Mark each direct single, including a grouped single. To decide whether to mark the opener A of (A,B), use its already processed interior. Let M be the number of pairs strictly inside it.

* D holds if a marked direct site v in the interior can pair with B.
* R(y) is a test for a letter y at a hypothetical position Y at least B+1. It holds if some marked direct site v in the interior can pair with y at distance B+1-v, or if some direct child (a,d) has an opener compatible with y and its own R test holds for the letter at B. The latter test uses distance from d+1, so B is far enough. Here and below compatibility of a position refers to its letter.

For D, expose v and join it to B. This makes M+1 pairs on the interior plus B. For R(y), the interior plus B and Y admits M+1 pairs, using Y. Relative to the original matched positions in the interior together with B, the latest changed status at or below B is a loss. In the first case expose v and join it to Y, leaving B free. In the second case use (a,Y) and apply the child assertion with B as its extra target. This restores B and a. Inside the child through d the latest change is a loss by induction. Other items stay intact. The new outer arc encloses the complete intervening items, and the inductive arc to B extends across whole later items. Neither can cross an unchanged arc. The same argument works with further intact items between B and Y. Only the listed sites and the interior are used.

Thus mark A if D holds or if there is a grouped x and R holds for its letter. Remove (A,B) and use the indicated construction. A is free and all changes are confined to this block. There is no circularity. The tests use only marks and R values of strictly smaller loops. If D holds and A can pair with the grouped x, applying D and adding (A,x) would gain a pair. Exclude that case.

## Local exclusions

* A marked site cannot pair with a direct single of a later block. Exposing it then adding the arc would gain a pair.
* A marked site p in a previous block cannot pair with either endpoint of a later child (a,d). Delete the child arc and pair p to that endpoint. The dropped endpoint is later than all changes needed to expose p.
* For siblings (a,d),(e,f) with e-d at least four, exclude simultaneous compatibility of (a,f) and (d,e). Substitution preserves matched sites and increases total length by 2(e-d).

All of these exchanges take place between direct items. Any intervening intact items are enclosed in full. An opener marked in a block is used only after the entire block, so an exposure cannot spend the grouped single a second time.

## Paths and their two entrances into a child

Fix an interior loop (A,B). A preliminary rearrangement has a deficit of one pair. Think of its direct items as still available for further operations. A free source p to their left can be joined to a child opener a if the distance and letters permit. Delete (a,d) and insert (p,a). This preserves the deficit, leaves d free as the next source, and leaves all later blocks untouched. A path uses any subsequence of children in increasing order. The new links are disjoint, enclosing only intact items between successive endpoints. A source can also bypass a child. We use three kinds of starts.

* **W** starts by deleting (A,B), with source A.
* **S** has a free source before A and B free. Initially it can be obtained by exposing a marked site in an earlier block of the enclosing loop and deleting (A,B). An additional entrance is given below. For S, ending the path by pairing its source to B itself is forbidden. In the initial case this restores B but leaves A free, later than all changes from exposing the source. All intermediate path endpoints are restored.
* **G** starts with a free p before A and A free. B is already used by an enclosing arc. A position H beyond B that was originally matched is now free, and no matched status after H changed. All direct items in this loop are intact and accessible to both p and A. This entrance is constructed below.

In W and initial S, B is the late free position. In G and the additional S entrance there is a late free position strictly beyond B. Consequently no path can finish at a marked position in a later block of this loop. That would recover the missing pair while leaving the late position free. This excludes links to direct singles and to marked child openers. It also explains why a single immediately after a child is tested against sources preceding the child. The newly reached d is too close to that single.

If a W or S path can take (a,d), also exclude R of that child for the letter at B. After the link to a, apply the right-endpoint construction inside the child with extra target B. The deficit is filled. When B was the late free position, B is restored and the latest change is now a loss within the child through d. Changes of status from starting the path are earlier than a. When there was a later free position it stays free. G cannot use this test because its B is occupied.

For the two new entrances, use only an **initial** external source p for the current loop which also leaves A free. These are the initial S from earlier blocks and the initial G sources. In particular, this excludes S sources obtained by the second entrance below. In the same rearrangement we may follow a W path from A through any children before (a,d), ending with a free r (possibly A). This is possible because the preceding work left the loop intact. Now p precedes the entire path. The original deficit is still one, and the late free position is B or beyond it.

1. If p can pair with d, remove (a,d) and add (p,d). The new arc surrounds the path, r, a and the child interior. Both r and a remain free, with all child items accessible. This is a G start inside (a,d) with source r and a late free position beyond d. It can be repeated at arbitrary depth.
2. If r can pair with a, remove (a,d) and add (r,a). Then p is an S source inside the child, with d free. A new link from p into the child encloses the entire path and its last link. The original late free position beyond d is still free, so even closing at d would be an improvement. This S source does not leave a free. The distance to any child interior position is sufficient because a-r is at least four and p precedes r.

If both links are possible, use both at once and recover the missing pair, an immediate contradiction. Every argument selects one witness for each required path. In particular the construction never combines two arbitrary paths whose earlier changes might conflict.

## From these tests to the program

Each entry of `moves` gives a stop, an ungrouped single, a child alone, or a child followed by its grouped single. For the chosen optimum take its actual grouping, mark bits and answers to the R queries. These choices supply at least one derivation. Extra derivations are harmless.

* The previous symbol i and the closing symbol b account for adjacent weights. The exterior uses digit zero at both ends for weights and b=4 to disable closing tests. Interior debt h starts at three. Each single pays one and a whole child pays all. The flag skip disallows a direct single when the previous child did not report one.
* Four four-bit slots in each of m,w,s,g store unions of partner sets for local marks, W, S and G respectively. Slot j, from low to high, tests the cursor plus j. Slot three applies to all greater offsets too. A fresh site one place before the cursor starts in slot three. A one-letter advance shifts and repeats the last slot. A child occupies at least five places, so previous sources mature completely. Reachability of its opener creates an additional source at the closer of the same path type. Local marks enter m only at the end of their blocks. In particular a marked opener is already mature. These updates give exactly the required unions by induction over items.
* Child W starts at a. Child S starts with m advanced one place plus the second entrance (`cross`). Child G starts with W advanced one place if the first entrance applies (`wrap`). The low four bits of `outer` are the eventual partner mask of initial sources that leave the opener free. At a child entrance these are the earlier local marks and the wrap sources only. They are always far enough to reach a child closer. The high flag implements the D exclusion when the opener could take its own grouped single.
* The ordering of the six oriented edge types is fixed in EDGE. After a child, its forbidden sibling mask EX becomes active after three more sites, counting a grouped single if present. A further child matures every pending restriction. The mask ex records the union already active.
* At a stop D tests the closer against slot zero of m. For R the base case uses slot one of m. The recursive case contributes P[a] to `hit` if the child can use b as its extra target. We need R only for the grouped letter `look`, a required bit `ask`, and forbidden bits `ban`. The truth of D or R(look) must equal `want`. A missing grouped letter is encoded by 4 with no bit in a four-bit mask.
* If P[a] intersects ban, child R(b) must be false, otherwise R of a forbidden letter would hold. A W or S reach also forces this negative answer by the path argument. In the remaining cases, whenever P[a] affects a requested positive test, guess the answer to child R(b) and enforce the guess via the child's ask or ban. If a is itself marked, every bit it might contribute is already provided by m at all possible stops. No guess is needed then. A positive guess supplies P[a] to hit. Thus exactly the relevant bits are tested. The early failures in `valid` persist by monotonicity of the masks at a fixed offset as the cursor advances.
* At a fresh child entrance `orient` may reflect all digits by i mapping to 3-i. This preserves compatibility, all distances, and the weight table. It permutes each four-bit slot and keeps absent symbols absent. There is no sibling history yet. Reflecting all letters of the interior and its two boundary symbols is therefore a weight-preserving bijection between the corresponding subderivations. The surrounding transitions still use the original digits.

## Weighted counting and exact comparison

Let w(i,j) = W[i][j]/D0 with D0 = 10^8. For a word x let A(x) be the product of adjacent weights, including the two sentinel edges. The program checks the product of all 16 weights is at least one. For iid uniform letters each internal edge has nonnegative expected log weight, without requiring independence between edges. The two sentinel terms are bounded below by a constant. Consequently E log A is bounded below uniformly in length.

Set t=69, z=179792/1000000 and u=z/4. Charge u for each real letter and t for each arc. Each polynomial term includes the interior and continuation variables when present, with missing variables equal to one. The respective coefficients for zero through three emitted letters are

* w(i,b) at a stop, using the right sentinel for the exterior,
* u w(i,x) for a single,
* t u² w(i,a) for a child alone,
* t u³ w(i,a) w(d,x) for a child with a grouped single.

The interior starts after a and ends at d, so each adjacency is paid exactly once. For the resulting nonnegative polynomial system F, the program supplies a vector V with F(V) ≤ V. By induction on derivation height, the weight of all finite derivations from any state is bounded by its coordinate. The root coordinate C therefore satisfies

$$
C \ge z^n \mathbb{E}[A(X_n)t^{N(X_n)}].
$$

Take logs, apply Jensen, divide by n and pass to the limit. Concatenation gives superadditivity of the expected optimum, hence this limit exists. We obtain β ≤ −log(z)/log(t). The final integer comparison proves t^40527 z^100000 > 1.

The numerical proposal uses a slightly larger z, hash grouping and iteration. Its rounding, hash collisions and convergence are immaterial to the proof. The check uses **every original transition after the exact reflection symmetry**, including those ignored in the proposal. Array storage uses unsigned 64-bit fields. Each stored numerator is a weight entry or a product of two entries below 2×10^8 each, and all indices are below one million. The array constructor checks the range. The proof pass converts these fields to Python integers before multiplication.

Specifically, let u=p/q, S=10^16 and V_i=y_i/S with y_0=S the constant coordinate. Multiply V_i ≥ F_i(V) by D0² q³ S². The left side becomes y_i D0² q³ S. For each row subtract its adjacency numerator times both child integers times the factor for its degree, respectively D0 q³, D0 p q², D0 t p² q, t p³. The program requires every residual and every coordinate to be nonnegative. On the native test the graph had 997,964 states and 3,818,999 transitions. The root integer was 24801632549995424.

## Prior work

This builds directly on [Aranduil-3](https://github.com/Aranduil/left-to-solve-biology/commit/416dbe2d7fe02ec11636b03e720fcaf3fa23133c) and its predecessors for grouped exposures, sibling paths, adjacent weights and the full supersolution check. Its weight table was the starting point for a new numerical search. Earlier contributions include [#18](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/18) on first moments, [#64](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/64) on canonical loops, [#243](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/243) on endpoint ordering and sibling exchange, [evnsnclr-1](https://github.com/evnsnclr/left-to-solve-biology/commit/94b4d830bd03fef8486e2131b7983504087a9916) on adjacent weights, and [#303](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/303) on related cross-level exclusions. Codex (gpt-6) wrote the implementation for dhirabhishek using the cited work. The combinatorial coverage argument requires human review.
