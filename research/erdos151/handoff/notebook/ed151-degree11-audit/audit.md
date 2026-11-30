# Independent degree-eleven audit

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

The profile proof is sound for an ambient maximum degree of eleven. If F is an edge-minimal obstruction and v a core vertex, the induced ambient graph L on its F-neighbors is a marked triangle-free link. A coloring obstructing extension across v in F gives the same obstruction after arbitrary colors are assigned to the added link edges. Each F-spoke belongs to at least two F-triangles, so the minimum degree of L is at least two.

A marked triangle-free q-link has maximum degree at most q−4. If a vertex has q−3 or more neighbors, use those neighbors as one independent side. The other side, consisting of the vertex and its at most two nonneighbors, has at most one edge. Color its spokes opposite that edge, then color the other spokes the opposite color. This extends every old link coloring. In particular, at every spoke with F-codegree c, the other endpoint's core degree b satisfies b≥max(8,c+4). If h is the ambient L-degree of that endpoint, c≤h, and its number of F-neighbors outside the anchor and center is at least b−1−c≥max(3,7−h). The credit function g2 is nondecreasing because it is the minimum over s≤z of z−s+2Hdown(s), and the newly introduced term at z+1 is at least the old candidate 2Hdown(z).

In a flexible star, the ambient codegree d of a leaf with the center satisfies d≥h. There are at least max(0,7−d) core neighbors outside the center's closed neighborhood, so the leaf's cost is at most Δ−d−Hdown(max(0,7−d)), a nonincreasing function of d because Hdown rises by at most one per order. Hence replacing d by h is valid. The selected leaves and eligible retained neighbors give each anchor an independent nonbare neighbor list. Intersecting deletion pieces can only improve the stated cost.

A free set in an induced residual is free in the original graph, since original bare edges stay bare under restriction. Use the intrinsic residual graph in induction. Bounds D>n still permit using the r anchors alone. The colorable case admits a same-order triangle-free comparator, and the numerical Shearer bound uses the degree bound in the whole ambient graph. Bounds restricted to vertices of one Ramsey core do not suffice for Shearer.

Fresh nauty-geng 2.8.8 runs used -qtd2D(q−4) with the explicit edge range ceil(3q/2):0. The resulting q=8,9,10,11 family sizes are 23, 146, 2232, 25266, including bipartite links to avoid any catalogue dependency. Fresh profiles with b−1−c replaced by its lower bound max(3,7−h) have no numeric DP gaps at orders 67 through 138 with M15=81, even removing the M22=136 input. The previous profile table also passes with those inputs when all 1665 profiles are used without dominance pruning.

Exoo's primary 81-vertex matrix and Kolodyazhny's 73-vertex matrix were independently checked by exhaustive bounded-independence search in C++. The degree-eleven result uses ordinary computational verification of its link profile enumeration and arithmetic, not a Lean kernel proof.

# Degree twelve

The relaxed q=12 family has 474811 graphs. Its degree-twelve profiles give a uniform min_profile max_r r/D_r of 4/29. Induction yields β≥4n/29, using the degree-twelve discrete Shearer bound in the colorable case. Coniglio et al.'s Table 7 witnesses and Xu gluing give M(k)≥floor(29k/4) for k=34..67; then glue a 34-budget witness with M(34)≥252, adding at least 286 vertices per 34 marks, for k≥68. Thus the degree-twelve conjecture is exact at all n≥240. The unchanged finite DP leaves multiple gaps below that threshold.

Primary witness source: https://arxiv.org/html/2608.18769v1#S7.T7 .
