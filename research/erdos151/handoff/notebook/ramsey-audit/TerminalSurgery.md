# Triangle-free surgery and the orders it covers

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let β(G) be the largest size of a vertex set inducing no triangle and containing no ambient bare edge. Let H(n) denote the minimum independence number of an n-vertex triangle-free graph, and put R_t=R(3,t), so H(n)≥t iff n≥R_t. Let D be a triangle transversal of size d and W=G−D. For v∈D let A_v⊆W be its bare neighborhood. Each A_v is independent in W. In addition, if uv∈E(G[D]), then A_u∩A_v=∅, since a common neighbor would make the corresponding spokes nonbare.

## A forced-edge comparator

Write F for the graph of those edges uv of G[D] for which u and v have a common G-neighbor in W. Suppose there is a triangle-free subgraph S of G[D] containing F and every bare edge internal to D, with at least one edge on every triangle in G[D]. Then keep all W-edges, just the bare spokes, and the edges of S. This is triangle-free because every retained spoke is bare in G, and the two parts are triangle-free. An independent set in this comparator is free in G. A triangle with two W-vertices has their edge retained, one with two D-vertices has its D-edge retained, and an internal D-triangle is hit by S.

The criterion can be checked without searching over all extensions of F. If F is triangle-free and each triangle internal to D is either hit by F or contains an edge lying in only that triangle of G[D], then adjoining the bare D-edges and extending to any maximal triangle-free S inside G[D] suffices. An unhit unique edge could be added without a triangle unless another edge of the same unique triangle was already present.

Exactly the same argument works on W together with any chosen subset of D, preserving the meaning of bare edges relative to the whole host. In particular one may retain any two terminals, since every constraint inside a 2-vertex set can be met. Thus β(G)≥H(n−max(0,d−2)). Another sufficient class is when D admits a partition into two parts for which every internal triangle meets both parts and every F-edge crosses. Keep all crossing G[D]-edges and all bare internal edges. The latter lie in no G[D]-triangle, so adding them preserves the triangle-free property. This permits unrestricted transversal size.

## Cloning and changing cross edges

One may replace the d terminals by a different multiset of terminals, using the same triangle-free W. Choose nonnegative integer multiplicities m_v with sum d. Give the m_v copies of v its independent bare neighborhood A_v and leave the new terminal part independent. The result is triangle-free, on the same order. Its independence number is exactly

  max over independent I⊆W of [|I| + Σ_{v:A_v∩I=∅} m_v].

Therefore it proves the exact inequality if all these quantities are at most β(G). This is a sufficient certificate for surgery that can move the whole terminal budget to one original trace. A particularly simple certificate is β(G)−α(W−A_v)≥d. It applies regardless of the triangle structure in the original D. The same proof allows independently enlarging or replacing A_v by any independent set in W. Enlargements can only help this independent-terminal certificate. This sufficiency does not give a general clone packing, since the original host permits some compatible sets of terminals to contain triangles.

One can also use edges on the new terminal part. Choose a triangle-free replacement S and independent attachments A'_v⊆W with A'_u∩A'_v=∅ for each uv∈E(S). The triangle-free comparator condition becomes

  |I| + α(S[{v : A'_v∩I=∅}]) ≤ β(G) for every independent I⊆W.

Only I of size greater than β(G)−α(S) matter, so in a near-critical residual this is a bounded deficit avoidance-profile condition. The maximum of |I| over each resulting terminal mask is the only residual information needed to certify a given choice of attachments. Keeping all attachments fixed and using only rewiring inside the triangle support cannot succeed in general, by the strict barrier in SaturatedComparisonBarrier.md.

## Exact for almost all orders, and relative asymptotics

Suppose every host under consideration at order n has a triangle transversal of size at most d(n). At any n for which [n−max(0,d(n)−2)+1,n] contains no R_t, the two-terminal bound above gives β(G)≥H(n). On a dyadic interval [N,2N], with d_N=max_{N≤n≤2N}d(n), each Ramsey threshold can exclude at most d_N orders. There are at most H(2N)=O(√(N log N)) thresholds in range, by the lower Ramsey bound. Thus the exact inequality holds uniformly outside O(d_N√(N log N)) orders of that interval. In particular the density of exceptions tends to zero for d(n)=o(√(n/log n)), including logarithmic and bounded transversals. The first d−2 orders starting at each threshold remain the relevant exceptional block for the standalone two-terminal comparison. If the existing exact result for transversals of size ten is available, retain any ten terminals and use that result on the induced host. A free set in an induced host remains free in G, since each ambient bare edge that survives remains bare. This sharpens the bound to β(G)≥H(n−max(0,d−10)) and restricts the exceptional block to the first max(0,d−10) orders starting at each threshold.

For any transversal, β(G)≥H(n−d)≥H(n)−H(d), since disjoint union gives subadditivity of H. The classical two-sided orders H(s)=Θ(√(s log(2s))) imply β(G)≥(1−o(1))H(n) whenever d=o(n). These statements apply in particular to triangle-bearing support of the corresponding sizes. The relative estimate does not imply the exact inequality at threshold orders.

## Ramsey gap audit and a necessary condition at the exceptional orders

The constructive theorem of Xu, Shao and Radziszowski yields R(3,t+1)≥R(3,t)+3. Its general two-input bound also yields R(3,s+t−1)≥R(3,s)+R(3,t)+1 for s,t≥3. These are comparisons of Ramsey thresholds and do not imply that the consecutive differences tend to infinity. Even a divergent consecutive gap would leave a bounded block of orders immediately above each threshold. Primary sources: https://doi.org/10.1137/10080868X and https://doi.org/10.1007/978-3-319-31940-7_4. For a contemporary primary lower Ramsey bound giving the stated asymptotic order, see https://arxiv.org/abs/2505.13371.

Put b=β(G) and suppose n≥R_{b+1}. Every independent set J⊆D in G can be retained along with W, using just bare spokes. The resulting graph on n−d+|J| vertices is triangle-free with independence number at most b. Deletion of a vertex and its neighborhood leaves independence number at most b−1. Therefore for each v∈J,

  |A_v| ≥ n−d+|J|−R_b ≥ (R_{b+1}−R_b)−d+|J|.

The same minimum-degree argument works inside any of the forced-edge comparators on partial terminal sets. This local condition is useful when the numerical gap is large relative to d. A uniform growing lower bound on the gap is unavailable, and the condition does not on its own establish pointwise exactness for every fixed d above the existing resolved cases.
