# Prescribing one star with maximum degree nine and at most 64 edges

Every K₄-free graph of maximum degree at most nine with at most 64 edges has a red/blue edge coloring with no monochromatic triangle and with every edge at any specified vertex blue. The proof below uses finite checks.

## A smallest obstruction

Choose an obstruction F with globally minimum edge count, allowing the specified vertex v to vary. We may take v nonisolated. If an isolated root fails, the underlying graph admits no good coloring, so any nonisolated vertex also fails as root. Let P be the neighbors of v and U the other active vertices outside P and v. Write s and k for their respective sizes. The induced graph on P is triangle-free. No vertex of P is isolated there, since its prescribed blue spoke could be restored after deletion. No vertex of P meets all P-edges. Otherwise, color F−v with that vertex's entire star red by minimality, and restore the blue star at v. Thus 4 ≤ s ≤ 9.

Every u in U has degree at least eight by seven-neighbor extension. Its link is marked, meaning that some coloring of the link edges cannot extend to its spokes. Otherwise a good coloring of F−u with the specified blue star would extend. Every edge outside the specified star lies in at least two triangles, or deletion and suitable restoration would preserve the prescribed star. Thus the marked links at U vertices have minimum degree at least two. [Bikov, Theorem 8.2](https://arxiv.org/pdf/1604.03716#page=19)

Every p in P has at least two U-neighbors. To restore p after deletion, give its spoke to v blue and those to P red. Spokes into U are forced blue only by old red edges to the prescribed red neighbors. If p has at most one U-neighbor, or two nonadjacent U-neighbors, all its U-spokes can be blue. Therefore when p has exactly two U-neighbors they span an edge.

If p has just one P-neighbor, the forced-blue vertices are independent in its link. At most three U-neighbors would always permit extension. If none are forced, use a bipartition. If at least two are forced, give the at most one other spoke red. If exactly one is forced, give the other two spokes red unless their joining edge is red. In that case give one blue. They cannot both be adjacent to the already forced vertex because the link is triangle-free. Thus a P-leaf has at least four U-neighbors.

Let ℓ count P-leaves and x be the number of cross edges. Then x ≥ 2s + 2ℓ and 8k ≤ 2e(U) + x, so

    64 ≥ e(F) ≥ 4k + 2s + e(P) + ℓ ≥ 4k + 3s + ℓ/2.

The last inequality uses 2e(P) ≥ 2s − ℓ. In particular k ≤ 13. At order eleven we have s ≤ 6 and minimum U-degree at least two. At order twelve we have s ≤ 5 and minimum U-degree at least three. Using the exact edge identity gives the lower bound on the number of U-edges.

    e(F) = s + e(P) + sum over u in U of d_F(u) − e(U)
    e(U) ≥ 8k + s + e(P) − 64 ≥ 8k − 58

## Orientations and small U

Use the orientation certificates from [the rooted coloring argument](../rooted/README.md). The certificate colors chosen arcs blue and other U-edges red. It covers each triangle without making it all blue and has at most one arc into each vertex. For each red edge joining heads, the two incoming arcs span a vertex set containing a triangle. Give a P-vertex a red spoke to a head exactly when it also sees the tail. This leaves all P-edges red and permits the blue star at v.

The order-eight census supplies an orientation for every graph, covering smaller U by padding with isolates. At order nine the sole exception is K₃,₃,₃. More generally, when U is properly colored into independent sets A, B, C, call a vertex of P active for a pair of parts if it sees an edge between those parts. If the active subgraph on P for one pair, say A and B, is bipartite, color U-edges between A and B blue and all other U-edges red. Give active vertices red spokes to A or B according to a proper two-coloring of their induced subgraph on P. All other spokes are blue. Blue U-edges get a red spoke, red U-edges touch the third part or have no active P-neighbor, and adjacent active vertices choose different sides. For K₃,₃,₃ each P-vertex sees at most two parts. Some part pair therefore has at most three active vertices, and a triangle-free graph on that many vertices is bipartite.

To test a larger U, its inside link at u must be an induced subgraph of a marked order-eight or order-nine link. Let m_u be the smallest order of such a marked link. If no embedding exists, discard U. Otherwise any feasible s satisfies both inequalities.

    m_u − d_U(u) ≤ s for every u
    s + ceil(s/2) + sum over u in U of m_u − e(U) ≤ 64

The second uses the edge identity and the absence of isolated vertices in P. The minimizing embeddings need not be compatible with one another. The test only discards candidates that fail a necessary condition.

After this test and the orientation test at order ten there are two exceptions.

- One is K₃,₃,₃ with a single added vertex z. Place z in a part A it misses entirely, which exists by K₄-freeness. The active groups for A–B and A–C are disjoint. If a P-vertex were in both, its neighbors would include vertices of B and C, so no original A-vertex could be in its neighborhood. Both active pairs would then have to use z, giving a triangle in that neighborhood. The smaller active group has at most four members and is bipartite. Use the part-pair coloring above.
- The other is a complete join of an independent set I and a triangle-free graph H. Color join edges blue and H-edges red. A P-vertex seeing both sides has independent neighbors in H. Give its spokes to one side red and the other blue. Vertices seeing just one side take blue spokes. Since the join is complete, a P-edge cannot have shared neighbors on both sides without forming a K₄. Thus each active edge forbids at most one of the two equal-side choices. Regard each forbidden choice as the old color of a link edge, so the ordinary spoke extension rule on active P applies. Here the minimum-order test gives s ≤ 6, within the seven-neighbor limit.

## Two groups and exact attachments

For bipartite P use a separate orientation for each of the two vertex classes, with the same blue U-edge set in both. A P-vertex has a red spoke to a head if it sees any tail at that head in its own orientation. Within a group, two arcs ending at the ends of a red U-edge must still span a triangle. At a fixed head, arcs from opposite groups must have identical tails whenever both orientations use the head. The first condition rules out two red spokes on an internal red edge. The second rules out two red spokes on a P-edge, since both exterior endpoints would see the same inner edge. Multiple arcs at a head in the same group are allowed because its P-vertices are independent. The two-group checker tests these conditions directly.

Every order-eleven arc exception has such a certificate. If s = 6, the degree budget gives at most four P-edges, so P is bipartite. If s = 5 and P is not bipartite, it must be C₅. There are eight inside graphs for which the degree budget still allows that case, all with 34 or 35 U-edges. They are checked by exact attachments.

Every order-twelve arc exception has s = 4, so its P is bipartite. There are two-group certificates for 425 of the 465 exceptions. For each remaining graph the budget gives at most three P-edges. The absence of isolated vertices and of a one-vertex edge cover then makes P either a matching of two edges or a four-vertex path. These 40 graphs have 38 or 39 U-edges and are also checked by exact attachments.

In an attachment check, enumerate degree choices eight or nine at each U-vertex under the exact edge budget. Each trial P-neighborhood mask has size at least two, or at least four for a P-leaf, and size at most eight minus its P-degree. The mask is triangle-free. A size-two mask spans an edge. Across a P-edge the intersection of the two masks is independent, and it is nonempty or the P-edge could be restored red over its only triangle at v.

For every candidate mask, test the induced portion of each affected U-link on its old neighbors and that one new neighbor. It must embed into a marked link of the designated order. Repeat this test for the pair of masks at each of two disjoint P-edges. Tabulate the pairs by their attachment counts at each U-vertex. If checking C₅, first fix the fifth mask and subtract its counts. Look up complementary count vectors for the two pairs and check all remaining P-edges and full U-links. This exhausts the attachments. None survives.

At order thirteen the first bound forces s = 4, P = C₄, and two U-neighbors at each P-vertex. Those neighbors are adjacent. Choose any good coloring of U by minimality and give those two spokes opposite colors at each P-vertex. Across any P-edge there is at most one common U-neighbor, so at most one combination of its two endpoint choices is forbidden. A path of these restrictions forbids at most one endpoint combination by composing the two-element relations. The closing edge forbids at most one more. Use a surviving choice, with all P-edges red and the star at v blue.

## A 38-vertex residual

Suppose a residual R of order 38 has no ambient free ten-set. Its induced graph Q has maximum degree nine, since each open neighborhood is free. It admits a good coloring by the residual pivot argument in [Threshold14.md](../Threshold14.md). Keep the ambient bare edges in each of the two color comparisons. Each triangle-free comparison has independence number at most nine, hence has at least 139 edges. Counting nonbare edges once and bare edges twice bounds the number of ambient nonbare edges in R by 2·171−2·139=64. [Goedgebeur–Radziszowski, Table 5](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf)

We can therefore prescribe all nonbare spokes of any chosen x in R blue. If x has at most one ambient bare neighbor in R, at least 36 other vertices are nonneighbors in the red comparison. There is an independent nine-set among them, and adjoining x gives the forbidden free ten-set. Thus every vertex in R has at least two ambient bare neighbors in R. If x has exactly two, its 35 nonneighbors in the red comparison induce the unique (3,9;35) graph, the eight-regular circulant with differences ±1, ±7, ±11 and ±16. Every edge on those vertices outside the red comparison therefore lies in a matching by the degree cap of nine. The two red neighbors of x have disjoint neighborhoods in the circulant by the same cap, and their union meets every independent eight-set there. [Goedgebeur–Radziszowski, Theorem 3](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf)

## Reproduction

Use a compiled nauty 2.8.8 directory containing geng, nauty.h and nauty.a, a C++20 compiler and Python 3.

    bash run.sh /path/to/nauty2_8_8 /path/to/output

The run generates marked links using the unfiltered obstruction predicate in [link_catalog.py](../link_catalog.py). It uses the complete K₄-free census at orders 8–10 and the proved degree and edge bounds at orders 11–12. Both edge-range endpoints must be supplied, because geng 2.8.8 parses a dangling colon as a single edge count. At orders 10–12 it applies the local filter before [rooted/arcs.cpp](../rooted/arcs.cpp), whose checker validates each successful orientation directly. It then validates the pinned two-group certificates and performs the final attachment checks. A SAT solver is unnecessary to replay the certificates.

| Order | Input graphs | After local test | One-group arc failures | Attachment cases |
| --- | ---: | ---: | ---: | ---: |
| 8 | 6,431 | — | 0 | 0 |
| 9 | 103,164 | — | 1 | 0 |
| 10 | 2,894,632 | 88,925 | 2 | 0 |
| 11 | 1,050,320 | 75,208 | 191 | 8 |
| 12 | 1,149,263 | 621 | 465 | 40 |

The marked catalogue contains seven order-eight links and 61 order-nine links. The two-group file records 191 order-eleven and 425 order-twelve orientations. Its SHA-256 is 3af1ed74a881a8e0ea0589e9db267eb741018dfaffa43b5a86c4b39e0e38a413. Its two strings per graph follow the lexicographic list of U-edges. A dot indicates red, and a greater-than or less-than sign indicates the direction of a blue arc.

An independent Python backtracking isomorphism check, separate from the C++ canonical filter, confirmed the local and attachment outcomes on the minimum-edge slices. On the 72 order-eleven arc failures with 30 edges, exactly 17 passed the local filter. They force a matching P and four seven-neighbor masks. The only attachment before the full marked-link test uses masks 127, 1927, 127, 1927 on graph JCR`py^}a}?. All eleven full U-links are unmarked. At order twelve with 38 edges, an independent direct orientation replay confirmed 148 certificates among 504 locally feasible graphs. The other 356 force a matching P, and checking the single-mask and paired induced marked-link conditions left 294 pairs and no complementary pair combination. The table above gives the corrected full edge ranges, including graphs with more than the minimum edge count.
