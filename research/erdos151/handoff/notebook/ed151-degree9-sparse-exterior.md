# Sparse bare exterior for nonbare maximum degree nine

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free, β(G) its largest ambient free-set size, and H(n) the smallest independence number of a triangle-free n-vertex graph. Write M(k)=R(3,k+1)−1. Let ν(v) be the degree in the graph of edges belonging to at least one ambient triangle. Assume ν(v)≤9 for every vertex. All bare edges are allowed outside the core hypotheses below.

## A weighted all-order comparison

For each edge-minimal nongood-colorable subgraph F write a(v)=d_F(v), N_i=#{v:a(v)=i}, and T(F) for its triangle count. It suffices to require, for every such F,
```
Σ_{v∈V(F)} a(v)d_G(v) ≤ 70 N_8 + 79 N_9 + 3 T(F).
```
The simpler sufficient condition Σ a(v)(d_G(v)−10)≤2N_8+(5/2)N_9 follows since T(F)≥e(F). In particular the comparison holds if every vertex in every uncolorable triangle-edge component of G has total ambient degree at most ten, irrespective of degrees elsewhere. Individual large bare degrees inside cores can also satisfy the weighted condition.

Prove exact comparison by strong induction in this hereditary class. Heredity follows because any edge-minimal nongood-colorable subgraph of an induced subgraph was already such a subgraph of the original, and its ambient degrees only decrease. Nonbare maximum degree is hereditary since triangles can only disappear. In the component-based corollary, every uncolorable triangle-edge component in an induced graph lies inside an old uncolorable component, and degrees again decrease.

A good coloring gives the comparison by taking one color and every ambient bare edge. Otherwise choose F. Its degrees are eight or nine by seven-neighbor extension and the nonbare degree cap. Every F-edge is in at least two F-triangles by edge minimality. Each F-link at v is marked, since a good coloring of F−v cannot always extend across its spokes. Let A=N_F(v) and a=|A|. The ambient restricted link G[A] is triangle-free and marked by lifting a bad precoloring from the core link. A marked triangle-free link on a vertices has maximum degree at most a−4: if a vertex has at least a−3 neighbors, its independent neighborhood is one part and the remaining at most three vertices span at most one edge; choose the two spoke colors constant across these two parts to avoid monochromatic triangles for any rim coloring.

Retain A as a block of a anchors. Initially delete A, its ambient neighbors, and v. Except for v, exterior neighbors of A are counted by summing outside incidences. Consequently the initial bound is 1+Σ_{u∈A}d_G(u)−2e(G[A]), where v is counted once. At u let h be its ambient restricted-link degree and c its core restricted-link degree. Its exterior core degree z is at least max(3,7−h). Indeed d_F(u)≥8 and the reciprocal marked link has degree bound d_F(u)−4 at the position v, so d_F(u)≥c+4, and z=d_F(u)−1−c.

Let s count those z exterior core neighbors having unique ambient contact in A. Some core neighbor y of u in A exists. The second core triangle on uy has witness x outside A by K4-freeness. Thus at least one exterior core neighbor contacts A at both u and y, giving s<z. Each repeated exterior contact contributes a half-unit saving, since an exterior vertex with λ≥2 contacts is counted λ times and deleted once. For the s unique core contacts choose an independent set of at least H(s), which is valid since the group lies in N_G(u) and is triangle-free. Those vertices are retained and have only nonbare edges to A, with no triangle joining A to any retained vertices. Hence any ambient free set in the rest extends by all of A.

The doubled saving at u is at least g(z)=min_{0≤s<z}(z−s+2H(s)). It is nondecreasing, since increasing z increases each old candidate by one and the new candidate 1+2H(z) is at least the previous candidate 1+2H(z−1). The exact small H gives g(3)=3,g(4)=4,g(5)=5. As h≥2, g(z)≥7−h. Therefore the actual deletion size is at most
```
D_v ≤ 1 + Σ_A d_G(u) − ceil(7a/2) − e(G[A]).
```
Summing the assumed inequality shows that some v satisfies Σ_A d_G≤70+t_F(v) if a=8 or ≤79+t_F(v) if a=9, because each core vertex u appears in exactly a(u) lists and Σ_v t_F(v)=3T(F). For that v the deletion cost is D8≤43 or D9≤48.

Suppose k=β(G)<H(n). Then n≥M(k)+1. The retained residual has free-set maximum ≤k−a and by induction has order at most M(k−a). When k≥18, triangle-free gluing gives M(k)≥M(k−a)+M(a)+a, since k−a≥a, and M(8)+8=43, M(9)+9≥48. This contradicts n≤M(k−a)+D_a≤M(k).

For k≤11 the whole ambient graph has maximum degree at most eleven, as all open neighborhoods are free, so use the existing degree-eleven theorem. For k=12,13,14,15,16,17 the lower bounds on n are 61,67,74,82,92,93. The last uses monotonicity from the 91-vertex witness for independence budget sixteen. The required upper Ramsey thresholds R(3,k−a+1) for a=8 are respectively 14,18,23,28,36,41, and for a=9 are 9,14,18,23,28,36. In every case n−D_a meets the threshold. The residual then has H≥k−a+1, also a contradiction. This completes the theorem. [Small witness sources and block gluing](../../degree11/README.md)

## Two separated neighborhoods at core vertices of ambient degree at most eleven

Suppose a minimal core F has two centers v,w with disjoint, ambiently anticomplete F-neighborhoods A_v,A_w. Suppose the ambient degree is at most eleven on the anchors. The same deletion construction costs at most 53 (q8) or 59 (q9) at each center, using t_F≥a. The union of the two anchor lists is free. The two choices are compatible: no deletion at one anchor family removes any anchor from the other, and no triangle can use one anchor from each family because the families are anticomplete. Simultaneously filtering all residual vertices by both compatible rules then extends any residual free set by all anchors.

The pairs have respectively q=16,17,18 anchors with D≤106,112,118. Ramsey gluing increases the extremal order by M(q)+q≥107,116,123 if k≥2q. For k<16 the anchor union is already too large. For k=16–20, a single dense center has D_8≤49 or D_9≤54 when all its anchors have ambient degree at most eleven. The lower witnesses give n≥92,93,106,111,122 for k=16..20. The largest two residual tests at the margins remain valid even after two extra deletions: for a=8 the necessary upper Ramsey thresholds are 36,41,50,59,68, and for a=9 they are 28,36,41,50,59. For k=21–35 the two-anchor bound compares in every applicable row by the following lower witness orders for n:
```
k    21  22  23  24  25  26  27  28  29  30  31  32  33  34  35
n ≥ 131 132 151 160 163 164 181 194 199 210 219 230 239 253 261
```
At k=22 and 26 the displayed value follows by adding an isolate to the lower-budget witness. Compare n−D_q against R(3,k−q+1). The largest threshold needed for any q is R(3,18)≤120, and the small Ramsey upper values otherwise are the usual 9,14,18,23,28,36,41,50,59,68,77,87,97,109. This proves exact comparison by strong induction if every edge-minimal nongood subgraph has such a compatible pair and every vertex in such a core has ambient degree at most eleven. These hypotheses are hereditary. [Small witnesses and block gluing](../../degree11/README.md) · [Larger witnesses, Table 7](https://arxiv.org/html/2608.18769v1#S7.SS4)

In the hereditary class with ambient degree at most eleven on uncolorable triangle-edge components, even without pair existence, every least-order counterexample has all its minimal core supports of size at most 648. Indeed if the support of F is larger, choose a dense vertex v by Seymour. Its anchor closed neighborhood has at most 65 (q8) or 72 (q9) vertices since |N_G[A]|≤1+Σ_A d_G−2e(G[A]). Each vertex belongs to at most nine F-neighborhoods. Therefore at most 648 centers have a neighborhood meeting N_G[A], while any other center gives a compatible pair and the preceding induction contradiction.

## Cascade application without a hereditary pair hypothesis

A triangle-edge component is a class of triangles connected by pairwise shared edges, together with its triangle edges. Minimal core supports in distinct uncolorable components are disjoint when ν≤9. Each component contains a minimal core, and every vertex belonging to a minimal core has at least eight core spokes in its component, leaving at most one for all other components, but membership in another triangle needs two. The centers and anchors used here may be taken in those minimal cores, whether or not the ambient components have additional shared vertices away from the cores.

Delete endpoints of any one component edge. Proceed through an ordering of triangles in its triangle-edge component, each sharing an edge with a previous triangle. Activate the third vertex of each triangle after both shared endpoints are activated. In the component graph it then loses at least two neighbors and has at most seven unactivated neighbors. In reverse order extend a good coloring by the seven-neighbor spoke theorem; the paid endpoints remain deleted. Thus the component becomes good-colorable. More generally if a component has a vertex of degree at most eight, deleting one of its neighbors allows that vertex to be activated first, starting the two-endpoint cascade. With higher degrees, all vertices of degree at least ten may be paid roots before the same cascade through the low vertices, because every encountered high vertex is already deleted.

Consequently, if there are exactly two uncolorable triangle-edge components, each having all vertices of its minimal cores of ambient degree at most eleven, and choosing one anchor neighborhood in each gives compatible lists, the pair argument applies directly. The anchor deletions include an edge from each component, and the final residual is good-colorable. The one-dense-center fallback for k=16–20 pays two extra vertices by deleting an edge in the other component, already covered by the arithmetic above. In this special case there is no need for every smaller induced graph to have compatible neighborhoods.

## Smaller support bounds via the cascade

In the same hereditary class with ambient maximum degree at most eleven on uncolorable component vertices, the first analytic bounds on a least-order counterexample are 157 vertices per minimal core, or 95 if the core is 9-regular. The refinements below reduce these to 143 and 83, respectively.

Let W be the support of an edge-minimal nongood core F, and let w=|W|. Such a core has a single triangle-edge component, since the triangle edge constraints of distinct components are disjoint. Every ambient triangle touching W uses an F-edge: a vertex of W has at least eight F spokes and ambient nonbare degree at most nine, so a triangle through it cannot use two spokes outside F. Thus all ambient triangles on W are in the single ambient component containing F. Delete the endpoints of any F-edge and apply the cascade to that ambient component. Its restriction to W minus the two paid vertices gives a good coloring of the nonbare edges there.

For the two comparisons retain one color apiece and every ambient bare edge. The sum of their degrees at a vertex is at most its original ambient d+b, which is at most 2·11−8=14 for every vertex of W. Thus some comparison has average degree at most seven. By discrete Shearer the corresponding free-set size is at least r=ceil(p(w−2)), with p=f(7)=92177/408850. Its discrete recurrence is f(0)=1 and f(j)=(1+j(j−1)f(j−1))/(1+j²); the convex interpolant applies to the average. If F is 9-regular, d+b≤13, and we may instead take p=(f(6)+f(7))/2. [Shearer's discrete bound and recurrence](https://www.sciencedirect.com/science/article/pii/0095895691900804)

Keep a set A of exactly r such vertices as anchors. Delete all of W and every exterior ambient neighbor of A, so any residual free set extends by A. Each anchor has at least eight F-neighbors in W and ambient degree at most eleven, hence there are at most three exterior neighbors per anchor, and the cost is D≤w+3r. For 9-regular F there are at most two exterior neighbors per anchor, so D≤w+2r. If D≤M(r), we have a contradiction in a least-order counterexample: apply induction to the remaining induced graph, whose order is at most M(k−r) when k=β(G); disjoint union of triangle-free witnesses gives M(k)≥M(r)+M(k−r) even without the extra gluing term. Thus n≤D+M(k−r)≤M(k).

For the general case, D≤2+(3+1/p)r. This is ≤M(r) for every r≥36. For budgets 36 to 48 use the circulant witness table. Budgets 49–54 use the order-410 witness at budget 48. For 55–59 glue that witness to an order-27 budget-seven witness. For 60–64, 65–69 and 70–71 use the same construction glued to budget 12, 17 or 22 witnesses of orders 60, at least 92, or at least 131, respectively. These give orders 444, 482, 519, and 563 for the four ranges beginning at 55. For r≥72, append a disjoint budget-36 witness of order 271 and induct from r−36. Thus whenever w≥158 we get r≥36 and the contradiction.

For the 9-regular case D≤2+(2+1/p)r. This is ≤M(r) for all budgets r≥23. For r=23..45 check the same witness table, filling the missing budget 26 by gluing a budget-one K2 block to the order-162 budget-25 witness to get order 165. For r≥46 induct by disjointly appending the order-150 budget-23 witness. At w≥96 this gives r≥23 and a contradiction. [Witness orders, Table 7](https://arxiv.org/html/2608.18769v1#S7.SS4)

### Refinement using the actual number of exterior contacts

Write E=Σ_{u∈W}d_G(u,V(G) minus W). In the preceding support proof choose a paid core edge avoiding a fixed degree-nine core vertex. Such a vertex exists by the degree-eight coloring theorem, and an edge avoiding it exists by minimum core degree eight. Put m=w−2. The surviving exterior-incidence sum is at least E'=max(0,E−6). For each survivor, removing an exterior bare edge saves two units in the summed comparison degrees, and removing a nonbare edge saves one. Each survivor had at most one nonbare edge outside W. Thus the exterior loss from the original d+b capacities is at least 2E'−min(E',m). The paid edge endpoints lose at least fourteen more F spokes to the surviving set. Lastly the surviving degree-nine vertex has capacity thirteen in place of fourteen. The cheaper comparison therefore has mean degree at most
```
(14m−15−2E'+min(E',m))/(2m).
```
From it retain r=ceil(m f(average)) free vertices, with f extended by linear interpolation. The total deletion cost is at most w+min(3r,E).

For a 9-regular core take E'=max(0,E−4). All exterior edges are bare, and the paid edge has sixteen core spokes to survivors, so the mean bound is (13m−16−2E')/(2m). The deletion bound is w+min(2r,E). The finite arithmetic in `ed151-degree9-support-sharp.py` tests every integer E∈[0,3w] or [0,2w] up to the previously proved support caps. Its last nonexcluded order is 143 in the general case and 83 in the all-degree-nine case. It uses the order-136 triangle-free witness with independence budget 22. [Wu–Su–Luo–Xu](https://doi.org/10.37236/474)

## Weighted extension to core maximum degree ten

The weighted comparison theorem only uses the maximum degree of the minimal nongood cores. It allows arbitrary degrees, bare or nonbare, outside their support. Suppose instead each such core has maximum degree at most ten, and require
```
Σ_F a(v)d_G(v) ≤ 70N_8+79N_9+89N_10+3T(F).
```
The same averaging selects a center of degree eight, nine or ten whose boundary deletion is at most 43, 48 or 55, respectively. The bound D≤1+Σ_A d_G−ceil(7a/2)−e(G[A]) used above applies unchanged. In the large-budget branch k≥20, full block gluing permits 56 for budget ten since M(10)≥46. In the small branch k≤11 use the degree-eleven theorem. For 12≤k≤19 the lower witness orders of n are 61,67,74,82,92,93,106,111. The q10 residual needs thresholds 6,9,14,18,23,28,36,41, which hold after deleting 55. The earlier q8 and q9 arithmetic extends through k=19 by the same witness orders. Thus the stronger weighted theorem also gives exact all-order comparison.
