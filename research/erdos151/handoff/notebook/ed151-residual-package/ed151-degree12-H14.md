# Maximum degree twelve and the H=14 rung

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free on n≥68 vertices, with maximum degree at most twelve and H(n)=14. Then its ambient free-set maximum is at least fourteen. No bound on bare degrees at inactive vertices is needed.

Assume instead β(G)≤13. Work with a minimal triangle-Ramsey core F. If no such core exists, a good red/blue edge coloring produces a triangle-free comparison on the same vertex set by adding all ambient bare edges to either color; its independent sets are free. Write a(v)=d_F(v) and t(v)=e(F[N_F(v)]). Every active core degree is at least eight, and every core edge has core codegree at least two. The link of this core has an edge coloring with no possible good coloring of its spokes, since F minus its center has a good coloring. The ambient induced graph on the core neighborhood is also marked, by extending this bad precoloring to the extra edges. We apply the census to that ambient induced link, whose edge count is at least t(v). Seymour's inequality requires Σ_v(2t(v)−3a(v))≥0. Every marked degree-eight link has at most twelve edges, and an all-degree-eight core is impossible by the degree-eight edge-coloring theorem.

Use the existing H14 four-anchor star, on center v, ambient-independent J in its core neighborhood, and three leaves L⊆J. If h_x is the ambient codegree with v, retain r_x=2,1,0 exterior core neighbors for h_x≤4, 5≤h_x≤6, and h_x≥7, respectively, independently at each chosen leaf. Its nominal deletion charge is c=41−score, with
```
score = |J| + ε(v) + Σ_{x∈L}(ε(x)+h_x+r_x−4),   ε(u)=13−d_G(u).
```
The residual lacks a free ten-set. Recall the established residual facts in dependencies/erdos151-h14-orders73plus.md, dependencies/erdos151-39-switching.md and ed151-n71-reciprocal.md.

1. A bad residual has at most 40 vertices. A bad 40-residual has no active vertices here, since a rooted comparison would force at least five ambient bare spokes at an active vertex, putting its ambient degree at least thirteen.
2. At a low leaf (ambient codegree at most three), its exterior core neighborhood has at least four vertices. Fix the other deletion pieces. If their union plus the nominal deletion piece at the low leaf costs at most n−39, varying the retained pair contradicts the 39 common-base switching lemma. This works even if the fixed pieces overlap.
3. In a bad 38-residual two independent roots have a combined ambient bare neighborhood of size at least nine. In fact every residual vertex has at least two bare neighbors by the one-root result, so its ambient-nonbare graph has maximum degree seven. For two nonadjacent roots, on their neighborhoods use blue on edges between the exclusive classes, red on the other internal edges, and blue on all spokes. Common neighbors and each individual neighborhood are independent in the requisite triangles: a triangle using a common neighbor needs one member of each exclusive class, and a triangle using only exclusive members has a crossing edge. Thus no red triangle in the protected set and no blue triangle away from roots there. Extend by the seven-neighbor extension theorem. In the red comparison, if two independent roots have at most eight bare neighbors in union, at least 28 vertices are anticomplete to both and give an independent eight-set by R(3,8)=28. In particular a bad 38-residual cannot contain a nonadjacent pair of active vertices, who have at most four ambient bare neighbors apiece.

An all-high star (all h≥4) has charge at most 28: the center costs at most 13 and a leaf costs at most 12−h−r−1≤5. For n≥69 this immediately gives a residual of size at least 41. For n=68 equality c=28 is required, there are no deletion overlaps for any choices, and h∈{4,5} at each leaf. Retain choices at any one leaf while fixing the others. If h=5 its exterior core neighborhood has at least two vertices, and each is a variable singleton. If h=4 its exterior core neighborhood has at least three vertices. Whenever there are two distinct independent pairs, some member of one is omitted in the other and is a variable. In either case a variable survives when selected, as otherwise omitting it would give a deletion overlap. This makes an active vertex in a bad 40-residual. The remaining case h=4 with a unique independent pair implies that the exterior core neighborhood is exactly a three-vertex path. Its endpoints are deleted elsewhere since no active vertex survives. Retaining instead the middle singleton adds the middle without losing either endpoint. This gives a bad 41-residual. Thus all stars have a low leaf.

By Fact 2, c≥n−38. As ε≥1 at all four anchors and h+r is nondecreasing in h, the unweighted ambient restricted-link score
```
|J| + Σ_{x∈L}(d_{G[N_F(v)]}(x) + r(d_{G[N_F(v)]}(x)) −4)
```
is at most 75−n. In particular it is at most seven. If n=68 and such a baseline-score-seven star has all three selected restricted-link degrees at most three, the nominal residual has size exactly 38, and the selected ambient codegrees equal the restricted-link degrees, since the leaf weight strictly increases from each of 2 and 3. All three leaves are low. Their exterior ambient neighborhoods are pairwise disjoint: for any common vertex at two leaves, fix pair choices omitting that vertex at both of those leaves, and vary the remaining low leaf. The effective residual has size at least 39, contrary to Fact 2. The center deletion piece is disjoint from all three exterior neighborhoods, since it is inside N_G[v]. Therefore each selected low pair survives, contradicting Fact 3. A link can consequently have neither baseline score above seven nor a score-seven witness whose three selected degrees are at most three. The latter prohibition is automatic for n≥69, where the bound is six.

## Link census and conclusion

For orders a=8,9,10,11,12, enumerate nauty geng triangle-free links with minimum degree two and edges in the closed interval [ceil(3a/2),floor(a²/4)]. The min-degree follows from core codegrees. The explicit intervals tested contain 30, 156, 2251, 25290, 474843 graphs, respectively. Filter by score≤7. In orders 11 and 12 there are zero survivors. The order-9 and order-10 marked score≤7 survivors are the following. Each line gives the graph6, independent list J, and selected triple L, indexed from zero. In each row the score is seven and all selected degrees are at most three.
```
H?BEFo}    0,1,2,3,4    0,1,2
H?q`qjo    0,1,2,3      0,1,2
H?opuJo    0,1,2,3      0,1,2
I??CEB{No  0,1,2,3,4,5  0,1,2
I?AEAJwN_  0,1,2,3,4    0,1,2
I?bFB_wF?  0,1,2,3      0,1,2
I?`cm`gM?  0,1,2,3      0,1,2
ICOfBaKF?  0,1,2,9      0,1,2
ICOf@pSb?  0,1,5,7      0,1,5
```
The local files ed151-d12-score7.cpp and ed151-d12-audit.py perform the score and markedness/witness checks; the latter imports ed151-linkscan.py. Thus every center of degree at least nine has strictly negative local surplus. Degree eight has nonpositive local surplus, so Seymour's inequality forces an all-degree-eight core, a contradiction.
