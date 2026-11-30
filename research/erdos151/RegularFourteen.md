# The H(n)=14 case for regular graphs with uniform bare degree

Suppose G is K₄-free, regular of degree d, and every vertex has exactly b incident bare edges. Then β(G)≥H(n) whenever H(n)=14. In particular this proves the comparison for all vertex-transitive graphs at this threshold. The proof below is a written deduction.

Recall that an open neighborhood is free. If β≤13, then d≤13. Up through degree eleven use [the all-order theorem](degree11/README.md). If d−b≤8, the graph of nonbare edges has maximum degree at most eight and admits a good red/blue edge coloring by the lemma below. Add every ambient bare edge to the red class. Its independent sets are free and its order-n graph is triangle-free, a contradiction.

We may assume d−b≥9. When d=12 this gives b≤3 and the result follows from the [private-neighbor theorem](privateneighbors/README.md). It remains to treat d=13, b≤4. A good coloring would suffice, so choose an edge-minimal uncolorable subgraph F. Its minimum active degree is at least eight and it has at least as many triangles as edges. Summing the edge counts of the links in F counts its triangles three times. Some active v therefore has at least 12 edges in its F-link, and at least as many in its ambient link. [Bikov and Seymour inputs](DegreeNine.md)

Let A=N(v), let X consist of the n−14 vertices outside A and v, and write t=e(G[A]). For an outsider x give weight two to every bare edge from x to A and weight one to every other edge from x to A. The total weight over X is exactly

    (13+b)·12 − 2t.

Indeed each of the 13 anchors has weighted degree 13+b, the spokes to v subtract 13+b, and internal edges subtract 2t because each is nonbare. The pivot counting bound at a maximum free neighborhood gives total weight at least 4(n−14)−26. For clarity, a vertex whose weight is below four must be incompatible with all of A and become compatible when one appropriate anchor is removed. Two such vertices using the same removed anchor must be adjacent, or they would extend the remaining twelve anchors to fourteen. All candidates for a given removal are neighbors of that anchor, so at most two can participate, because its link is triangle-free. A single bare spoke and no other contact (weight two) uses the whole allowance of its anchor, since no other candidate could be adjacent to this vertex. Two nonbare spokes to adjacent anchors (weight two) use one unit at each of their two possible removals. A weight-three vertex contributes one unit, split if desired between valid removals. All other incompatible profiles have weight at least four. These charges bound the total deficit below four by 2·13. [Earlier pivot argument](Threshold14.md)

The order-66 witness gives n≥67. The lower weight bound is then at least 186, while the upper bound for the chosen v is at most 17·12−24=180. This proves the assertion. [Kernel-checked order-66 witness](Ramsey66.lean)

## Why nonbare degree eight suffices

If a K₄-free graph of maximum degree eight contained an edge-minimal uncolorable F, all its active degrees would be eight. Each link belongs to Bikov's seven marked triangle-free graphs on eight vertices. They all have at most twelve edges, while the triangle-to-edge count forces the mean link to have at least twelve. Every link must therefore have twelve. The two choices have graph6 codes ``G?rF`w`` and ``GCrb`o``. The latter is cubic. In the former every rank-two vertex has two rank-four neighbors, and in neither graph are two rank-four vertices adjacent. Here rank is link degree, hence the triangle codegree of the corresponding spoke.

If an edge xy of F had codegree two, choose an F-triangle xyz through it. In the links at both x and y, the third vertex has rank four. The incident spokes zx and zy would then be adjacent rank-four positions in the link at z, impossible. Consequently all links are cubic and every F-edge lies in three F-triangles. The [three-triangles-per-edge theorem](BookThree.md) gives a good coloring, a contradiction. [Bikov, Figure 13](https://arxiv.org/pdf/1604.03716#page=19)
