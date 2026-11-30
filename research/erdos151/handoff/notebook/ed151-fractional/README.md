# Fractional triangle-core coloring and a finite H14 case

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let U be the union of the edges of all edge-minimal subgraphs of G that force a monochromatic triangle in every red/blue edge coloring. A vertex set A for which U−A is good-colorable also makes G−A good-colorable. Otherwise the latter contains its own edge-minimal obstruction, necessarily among the subgraphs defining U. One can instead use the graph of all ambient nonbare edges.

## Exact coloring and two-label rounding

Heath–McCourt–Parker–Schwieder–Zerbib prove in Theorems 11 and 12 that KG(3r+1,r) is good-colorable for r≥2 and KG(8,2) is good-colorable; KG(9,2) is not. Any graph homomorphism into one of the good-colorable templates pulls back its edge coloring because each triangle maps injectively to a triangle. Thus an (a,r)-coloring of U with a≤3r+1, or an (8,2)-coloring of U, is enough for a full ambient good edge coloring. A bound on the fractional ratio alone supplies neither specific denominator. [Primary source](https://arxiv.org/html/2510.25734v2)

The proof of Theorem 11 uses a more general exact condition. If U has disjoint independent sets X,Y and Z=V(U)\(X∪Y) is triangle-free, color X–Y edges and Z's internal edges blue, and other edges red. Every triangle using X or Y then has both colors. More generally one may recolor any triangle-free edge set of U[Z] meeting every triangle in Z, provided each recolored edge has no common neighbor in X∪Y. For example, a set with these properties can be found among safe edges incident to an independent set of centers in Z. This is a sufficient condition based on exhausting common-neighbor conflicts.

For a general (a,r) proper multicoloring, select two distinct labels uniformly. Let X be the vertices carrying the first label and Y those carrying the second but not the first. These are disjoint independent sets. Each triangle uses exactly 3r labels because its three palettes are pairwise disjoint. Hence
```
E[# triangles in Z] = T binom(a−3r,2)/binom(a,2)
                    ≤ T ((χ−3)/χ)^2,   χ=a/r,
```
when U has a triangle. There are two labels leaving a triangle transversal of size at most the floor of this expectation, by taking one vertex per triangle remaining in Z. Deleting this set before using the exact coloring criterion makes G good-colorable. In particular β(G)≥H(n−floor(T ((χ−3)/χ)^2)). For χ=χ_f use an optimal rational multicoloring. If T=0, no restriction on χ is needed. Asymptotically, if the displayed triangle expectation is o(n), the usual two-sided orders of magnitude H(n)=Θ(sqrt(n log n)) and disjoint-union inequality H(n)≤H(n−t)+H(t) give β≥(1−o(1))H(n).

## Spanning minimal-core support at the H14 frontier

Suppose every vertex of G lies in a minimal triangle-Ramsey core and χ_f(U)≤197/60. For every n≥67, this forces β≥14. Under β≤13 we have ambient d≤13 because every neighborhood is free. Mantel applied to each neighborhood implies T(U)≤14n. The two-label bound leaves an integral residual triangle count at most 6 for n=67 and at most 7 for n=68,69,70,71. A vertex deletion set of at most these sizes makes G good-colorable. By DensityUpgrade.md and the underlying charge computations, these suffice at n≥69 with no vertices outside the union of cores. At n=68 the generic result handles deletion sizes up to 6, and at n=67 it handles sizes up to 4. To cover the last cases, optimize the roots of the residual triangles as follows.

Every ambient vertex has weight w=d+b≤18 and w≥8, where b is the bare degree, by the minimum degree of a minimal core. Put D=Σ(18−w) and D_A=Σ_{a∈A}(18−w(a)). For a chosen deletion set A of size t, the total weighted deficit among surviving vertices, relative to cap 18, equals
```
D + 18t − 2D_A − 2 e_w(A),
```
where e_w counts nonbare edges with weight 1 and bare edges with weight 2. The weighted degree from any vertex outside a triangle to that triangle is at most two: if it sees two vertices, both edges are nonbare, and three neighbors would give K4. Thus between two vertex-disjoint triangle triples the total weight is at most six, and choosing a random root in each gives expected internal root-pair weight at most 2/3.

If t=6 is required with at most six remaining triangles, the six are pairwise disjoint. Choose uniform independent roots. Then E D_A≤D/3 and E e_w(A)≤(2/3) binom(6,2). Some choice gives weighted deficit at least 88. Its surviving comparator order is m=61, where the charge g_m(18)=−66 and every unit of weighted deficit yields at least 51. The resulting joint charge is positive since 61·(−66)+51·88>0, a contradiction.

If t=5 suffices and is required, five triangles would be disjoint. If there are six, two intersect and their intersection graph cannot contain two disjoint edges, as those would give a four-vertex transversal. Fix a common root of an intersecting pair and remove those two triples. The four remaining triangles are pairwise disjoint, and none contains the fixed root since otherwise a transversal of size at most four exists. Pick independent uniform roots on them. The fixed root contributes a deficit of at most 10, so E[D−2D_A]≥−10. The expected internal root weight is at most (2/3) binom(5,2), including the four random-to-fixed pairs. Some choice yields weighted deficit at least 90−10−40/3, greater than 45. This also bounds the five-disjoint-triangle case, which has no fixed-root penalty. At m=62 we have g_m(18)=−36 and slope at least 50, giving positive charge. At order 68, the only extra case is t=7, which requires seven disjoint residual triangles. The same uniform-root calculation as for six disjoint triangles yields 18·7−(4/3)binom(7,2)=98 weighted deficit. Its order is m=61, so 61·(−66)+51·98>0. This completes the finite case.

For n≥72, the two-label bound leaves at least n−floor(14n·(17/197)²)≥65 surviving vertices. On a surviving order 65≤m≤76, g_m(18)>0 by Table 9, directly contradicting the joint comparator charge. At m≥77 the primary upper bound R(3,14)≤77 gives the contradiction. The integer count bound and density charge rows are recorded in check.py. The approach gives approximate rounding of arbitrary fractional palettes by a controlled vertex deletion. It gives exact coloring with two palette labels if the residual triangle count is zero, or if the safe-edge condition holds. No denominator-independent rounding to KG(8,2) is used.
