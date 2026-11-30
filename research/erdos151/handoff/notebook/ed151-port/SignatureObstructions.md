# Marked path packing constraints for dual Ramsey comparators

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let Q,P be triangle-free on M(k)=R(3,k+1)−1 vertices with independence k. They may be the two comparator colors of a single-deletion K4-free host. Fix m with R(3,2k−m+1)≤2(M(k)−m). For any two independent mark sets A,B of the same cardinality l≥m and any bijection π:A→B, define C_π on A. Put uv in C_π when uv has a length-2 path in Q and π(u)π(v) has a length-3 path in P, or the reverse. Because the marks are independent, all interior vertices of either kind of path lie outside the entire mark set. In particular restricting to any subset of marks preserves both path signatures.

Then α(C_π)≤m−1. Indeed an independent m-subset supplies marks for a triangle-free paste on 2(M(k)−m) vertices with independence at most 2k−m, contrary to the Ramsey upper bound. Thus τ(C_π)≥l−m+1, where τ is the minimum vertex cover size. Its matching number is at least ceil((l−m+1)/2). Turán's theorem gives e(C_π)≥binom(l,2)−ex(l,K_m). When m≤l≤2(m−1), this is l−m+1. If that bound is tight, all the conflict edges are pairwise disjoint, since otherwise a smaller cover is possible.

Write a2,a3,a23 for the edge counts of the two signature graphs on A and of their intersection, and similarly b2,b3,b23 on B. A uniform random bijection gives the necessary condition
```
a2*b3 + a3*b2 − a23*b23 ≥ binom(l,2) * [binom(l,2) − ex(l,K_m)].
```
This uses the exact expectation, including overlap of the two conflict mechanisms. It applies to every pair of l-mark sets, with any choice of Q and P, including taking a second copy of Q.

For the self-paste with identical marks and identity bijection, the conflict graph consists precisely of the pairs of marks occurring at distance two along a pentagon of Q. The 2- and 3-paths have disjoint interiors: if they shared an interior vertex, either the two adjacent interior vertices of the 3-path and one mark, or the corresponding three vertices at the other end, would form a triangle. Conversely any such pentagon gives both paths. Thus every independent l-set has a pentagon-pair subgraph with independence at most m−1 and the lower bounds above. In particular, for any vertex v with degree d≥m, its neighborhood contains at least binom(d,2)−ex(d,K_m) pairs joined by a 3-path. Each such pair gives a different pentagon through v because the pair consists of the two neighbors of v on the pentagon. This is a local C5 multiplicity condition, not just a global requirement to contain a pentagon.

## H=14 application at k=13

Put M=n−1 for the deleting-vertex scenario. Published R(3,16)≤98 and elementary recurrence R(3,s)≤R(3,s−1)+s give safe upper bounds 115, 133, 152 for s=17,18,19. Thus the allowable marks include m=11 for every n≥67; m=10 for n≥69; m=9 for n≥77; and m=8 for n≥85. For maximum l=13 sets the conflict graph under every bijection must have vertex cover at least respectively 3,4,5,6. The averaged inequality above has right-hand side respectively 234,312,390,468. The self-paste requirement gives the same lower bounds on the number of pentagon pairs in each maximum set.

Where m=11, even the extrema alone independently force a three-edge matching or a denser obstruction on each maximum set: if there are precisely three pentagon pairs they must be disjoint. If both Q and P are comparators of a common ambient graph, the condition applies simultaneously to every good coloring of the residual host. No proof is known here that any one coloring produces an independent mark set violating these conditions. The bare-free low-budget result already obtained from degree bounds makes the mixed-bare case the relevant finite target.

[Primary Ramsey upper bound](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf)

## Robust obstruction from deleting mixed triangles

The independence bound of the paste does not require triangle-freeness. Let N=2(M−m), K=2k−m. For each independent m-set pair and each bijection, the vertex transversal number of its mixed triangles must be at least
```
L = N−R(3,K+1)+1.
```
Otherwise deleting such a transversal leaves a triangle-free graph of order at least R(3,K+1) with independence at most K. In particular the mixed triangles have a vertex-disjoint packing of size at least ceil(L/3), by taking a maximal packing.

A cheap transversal consists of all exterior vertices x on either side whose mark-neighbor set contains a pair joined by a 3-path on the other side under the mark bijection. Each mixed triangle has a unique vertex on its singleton side, and this vertex is in that transversal. Taking all vertices with at least two mark neighbors is a simpler superset. For m=k, the exact identity R(3,k+1)=M+1 gives L=M−2k. Therefore every maximum independent set in an extremal comparator has at least ceil((M−2k)/2) exterior vertices whose mark neighbors include a pair joined both through that vertex and by a 3-path in the original graph. Use two copies of the same graph with identical marks and identity bijection. At k=13, M≥66, this means at least 20 such exterior vertices for each maximum set, and every cross-color paste has at least 14 vertex-disjoint mixed triangles. At m=12 and 11, the thresholds L are at least 22 and 13 respectively at M≥66.

There is an exact averaged criterion using only the marked 3-signatures and the number of mark contacts of each exterior vertex. For a graph S on m marks let i_d(S) count its independent d-sets, and put p_d(S)=1−i_d(S)/binom(m,d). Under a uniform bijection, the image of any d distinct marks is a uniform d-subset. If A,B are the mark sets and S_A,S_B their 3-signatures, then
```
sum(x in Q−A) p_|N_A(x)|(S_B)
 + sum(y in P−B) p_|N_B(y)|(S_A) ≥ L.
```
Each summand is exactly the probability that the exterior vertex belongs to the cheap transversal. A quick weaker test replaces each p_d(S) by min(1, e(S) binom(d,2)/binom(m,2)), by the union bound. Thus the gluing obstruction can be checked using only one- and two-sided local degree data, without trying every bijection. For example any marked pair where the sum of the two multi-hit vertex counts is smaller than L excludes a host immediately, even if every bijection creates a pentagon conflict.

The robust criterion also gives a local 4-cycle requirement. If d_Q(v)≥m, take m marks in N_Q(v) and use identical self-paste. The center v is eligible to be one of the obligatory ceil(L/2) multi-hit vertices. Every other eligible center is the vertex opposite v in a 4-cycle, using two of the marks. Thus at least ceil(L/2)−1 distinct vertices are opposite v on a 4-cycle. At k=13 and M≥66, those counts are at least 19 for a vertex of degree 13, 10 for degree at least 12, and 6 for degree at least 11, using m=13,12,11 respectively. More precisely each counted opposite vertex has two marked neighbors linked by a 3-path as well, so it occurs in a pentagon with the same marked pair. These conditions rule out all corresponding locally 4-cycle-free comparators.
