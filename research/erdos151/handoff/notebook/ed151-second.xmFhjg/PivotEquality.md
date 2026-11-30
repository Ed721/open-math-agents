# Strictness in the full-neighborhood pivot inequality

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Write β(G) for the largest vertex set containing no triangle and no edge that is bare in G. An edge is bare if no triangle of G contains it. For a K₄-free graph these are exactly the maximal cliques of size at least two.

## Equality lemma

Let G be K₄-free, let S be a maximum free set of size d, and let X be any set disjoint from S. For x in X write

    c(x) = |N_G(x) ∩ S| + |{s in S : xs is bare}|.

Then

    4|X| ≤ 2d + Σ_{x∈X} c(x).

If equality holds, then |X| ≤ d + ⌊d²/4⌋.

A **pivot** for x is an s in S adjacent to x such that (S minus s) together with x is free. Every x in X has cost at least 2, since S is maximum. The possible profiles for costs 2 and 3 are as follows.

- At cost 2, x has one bare neighbor in S, giving a unique pivot, or two adjacent nonbare neighbors, giving two pivots.
- At cost 3, x has one bare and one nonbare neighbor in S, giving the unique bare pivot, or three nonbare neighbors. In the latter case their induced graph is triangle-free and has an edge, since x cannot join S. This induced graph is a path of length two, with a unique pivot at the middle, or one edge and an isolated vertex, with the two edge endpoints as pivots.

For distinct outsiders x,y sharing a pivot s, maximality forces xy to be an edge. Otherwise S minus s together with x,y would be free. The edge xy is nonbare, witnessed by s. Thus x and y must have a common neighbor z in S minus s, or the same augmentation would still work. K₄-freeness forces sz to be a nonedge. Also, three outsiders cannot share the same pivot, since their pairwise adjacency together with s would give a K₄.

Any cost-2 outsider has exclusive use of each of its pivots. In the bare case, another outsider sharing its pivot would contradict the bareness of the spoke, since the two outsiders must be adjacent. In the other case, its only other neighbor in S is adjacent to the pivot and therefore cannot be the shared neighbor z. For the same reasons, a cost-3 outsider with a unique pivot also has exclusive use of the pivot. In the nonbare cost-3 case, both other neighbors are adjacent to the middle pivot.

Assign each cost-2 or cost-3 outsider to one of its pivots. Its contribution 4−c(x) is 2 or 1, respectively. Every pivot receives total contribution at most 2, since each has at most two outsiders and a cost-2 outsider has exclusive use. Summing and accounting for the nonnegative excess c(x)−4 among the cost-at-least-four outsiders proves the inequality. At equality each pivot has contribution 2 and no outsider has cost above 4. This holds for every assignment, so no low-cost outsider can have a second pivot. Reassigning it would lower the load at its former pivot below 2. A unique-pivot cost-3 outsider has exclusive use of its pivot and gives it only 1, also impossible. Thus each s in S has one outsider p_s attached to S only by the bare edge sp_s, and all remaining outsiders have cost 4. The p_s are distinct. Exclusivity by the bare spoke also prevents any cost-4 outsider from having a pivot at all.

For each cost-4 outsider x, select a pair B_x of its neighbors in S whose deletion allows x to join S. Such a pair exists in every profile.

- Two bare neighbors. Use both.
- One bare and two nonbare neighbors. The two nonbare neighbors must be adjacent. Otherwise deleting the bare neighbor alone would be a pivot. Use the bare neighbor and either of the other two.
- Four nonbare neighbors. Their induced graph is triangle-free, and has an independent pair. The other pair is a vertex cover of their induced graph, so use it. Moreover this induced graph has no isolated vertex. If one of its four vertices were isolated, the edges on the remaining three vertices would share a common endpoint, giving a pivot, or there would be no edges and x would join S.

For s in B_x, x and p_s are nonadjacent, since both are neighbors of s and sp_s is bare. The clones indexed by B_x have no neighbors in S minus B_x. Thus the pair of clones indexed by B_x must be a bare edge. Otherwise these two clones and x would join S minus B_x, forming a free set of size d+1.

Distinct cost-4 outsiders x,y cannot have the same chosen pair B. Fix s in B. Both x and y individually join S minus B, and p_s joins this set and is nonadjacent to x and y. If x,y were nonadjacent, the three could be added, so xy is an edge. This edge is nonbare, witnessed by either member of B. Consequently x and y must share a neighbor z in S minus B, or we could again add all three. If either x or y has a bare neighbor in B, then xy together with that neighbor would contradict the bare edge. Otherwise both use the four-nonbare-neighbor profile. Since z is not isolated in the trace of x and B covers that trace, z is adjacent to some s' in B. Then x,y,z,s' form a K₄, a contradiction.

The cost-4 outsiders therefore inject into the edges of the ambient bare-edge graph on the d clones. This graph is triangle-free, so Mantel's theorem gives at most ⌊d²/4⌋ such outsiders. This proves the equality lemma.

## Application to order 62

Suppose G is K₄-free, |V(G)|=62, β(G)≤12, and C is a subgraph minimal under deletion of vertices and edges subject to C arrowing (K₃,K₃) under 2-edge colorings. In particular, every active C vertex has degree at least 8 by Bikov's Theorem 8.2, and every C edge belongs to at least two C triangles. For the latter assertion, a triangle-safe coloring after removing an edge in at most one triangle could extend over that edge by choosing the opposite color to the other two edges if they match. Every open G neighborhood is free, whence Δ(G)≤12.

Suppose v has G-degree 12 and positive C-degree a. Set S=N_G(v), X=V(G) minus ({v}∪S), and T=N_C(v). Write t for the number of C triangles incident to v. The C-link at v has a vertices, t edges and minimum degree at least two. In fact t≥a+1. If t=a, the link is a union of cycles. In any triangle-safe edge coloring of C−v, spokes can be colored consistently over each such cycle. If the cycle's edge colors alternate, use alternating spoke colors. Otherwise take a vertex between two same-colored edges and give its spoke the opposite color. Then extend greedily over the remaining path. This would color C.

For u in S, the contribution of its incident edges to Σ_{x∈X}c(x) is

    d_G(u) − 1 − d_{G[S]}(u) + b_X(u),

where b_X(u) counts the ambient bare edges from u into X. For u in S minus T, b_X(u)≤d_G(u)−1. For u in T, b_X(u)≤d_G(u)−d_C(u), since all C edges are nonbare. Using ∑_{u∈S}d_{G[S]}(u)≥2t gives

    Σ_{x∈X}c(x) + 2t + 7a + ξ + 2r ≤ 264,

where ξ=Σ_{u∈T}(d_C(u)−8)≥0 and r=|{u∈T:d_G(u)<12}|. Indeed each u in S minus T contributes at most 22 after its link degree is added back. Each u in T contributes at most 22−7−(d_C(u)−8)−2·1[d_G(u)<12].

Here |S|=12, |X|=49, and S is a maximum free set. The pivot lower bound gives Σ_{x∈X}c(x)≥4·49−24=172, so 2t+7a+ξ+2r≤92. This rules out a≥11 because t≥a+1. If a=10, then t≥11 forces Σ_{x∈X}c(x)=172, equality in the pivot bound. The equality lemma would give |X|≤12+36=48, a contradiction.

Thus at order 62 every active vertex of ambient degree 12 has core degree at most 9. The same conclusion holds for n≥63 directly from 2t+7a+ξ+2r≤340−4n and t≥a+1. These bounds leave the degree-8 and degree-9 full-ambient-neighborhood cases open.

## Source and boundary checks

- The baseline pivot inequality and the co-pivot facts are in @IUnknownClass's pinned archive, in `Clique151Pivot.neighborhood_cost_lower_general`: https://github.com/lefttosolve2/open-math-agents/blob/c2fe5bc623452da50386732222cbfce60d7733b9/proofs/Erdos151.erdos_151.variants.cliqueFree_four.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H4.lean#L217-L606
- The full-neighborhood upper cost estimate retaining ξ is in the previously checked order-64 proof at `full_profile64`: https://github.com/shawnveltman/open-math-agents/blob/988d5c18c7b393f0113cde71d1d4fbb21201e882/proofs/Erdos151.erdos_151.variants.cliqueFree_four.R2.H2.R2.H2.R1.H2.R3.H3.R1.H3.lean#L2696-L2755
- Bikov's degree-eight minimum and seven links are in Theorem 8.2 and Figure 13: https://arxiv.org/pdf/1604.03716#page=19 . The Figure 13 link data are not needed for this equality result.
- The separate order-53 residual recoloring uses the seven-vertex link extension to add vertices one at a time **after** seeding the whole induced closed neighborhood of a designated vertex, with blue spokes and red link edges. K₄-freeness makes the seed legal. It then adds ambient bare edges to the red comparison graph. Link extension alone would not justify fixing the link after coloring the rest. Neither this residual step nor the degree-eight coloring theorem is used in the order-62 equality lemma.
- The full-neighborhood coefficient is **7**, since for a core neighbor of ambient degree 12 and core degree 8 one has capacity 12−1+4=15 compared with 22. The candidate coefficient 8 and the resulting claimed order-63 closure were incorrect. No complete order-62 or order-63 conclusion is claimed.
