# Graphs in which each edge lies in at most three triangles

**Theorem.** Every finite simple graph in which each edge lies in at most three triangles has a red–blue edge coloring with both colors on each triangle. In particular the generalized edge Folkman number for two triangles with a forbidden four-page book does not exist. This gives a negative answer to Problem 3.1 of Xu, Liang and Radziszowski and to the four-page case of their Problem 3.2. The statement allows four-cliques. [Original questions, page 6](https://arxiv.org/pdf/1705.06268)

For the Erdős problem, take all red edges together with every bare edge (an edge in no triangle). This is a triangle-free spanning graph. An independent set in it contains no bare edge and no entire triangle, hence no nontrivial maximal clique of the host. Thus every such graph satisfies the exact comparison at its order, even without a clique-number hypothesis. The general K₄-free conjecture allows edges in arbitrarily many triangles and remains open.

## The Heawood subgraph forced by failure

Use one point for each graph edge and one hyperedge for each triangle. If there is a non-two-colorable system, choose one minimal under deletion of hyperedges and retain just its incident points. This system is connected. Seymour's inequality for a minimal non-two-colorable hypergraph gives at least as many hyperedges as points. Counting their incidences gives the opposite inequality, so every point has degree three. Its incidence graph is simple, cubic and bipartite. By Theorem 3.5 of Choi, Kwon and Park it is det-extremal. This means that the absolute determinant of its bipartite incidence matrix equals the permanent. [Seymour](https://doi.org/10.1093/qmath/25.1.303) · [Choi–Kwon–Park, Section 3](https://arxiv.org/html/2609.33902v1#S3)

Every connected simple det-extremal cubic bipartite graph contains the Heawood graph minus one vertex as a subgraph. In the 3-connected case use McCuaig's characterization (Theorem 1.1 in Choi–Kwon–Park). A single Heawood graph contains the desired subgraph. A vertex-sum made from two or more copies contains two vertex-disjoint copies of the desired subgraph by their Lemma 4.2(3). In the other case use the 2-cut argument in their proof of Lemma 5.5. It supplies a 3-connected det-extremal cubic bipartite piece P with one marker edge f, with P−f contained in the original graph. For a single Heawood piece, delete one endpoint of f. For a vertex-sum of two or more copies, deletion of one edge cannot destroy both vertex-disjoint subgraphs. [Characterization and Lemma 4.2](https://arxiv.org/html/2609.33902v1#S4) · [Leaf-piece argument in Lemma 5.5](https://arxiv.org/html/2609.33902v1#S5)

## Why graph triangles exclude that subgraph

The Heawood graph is the point–line incidence graph of the Fano plane. Its two parts can be interchanged by duality. In an alleged occurrence with point nodes mapping to ordinary graph edges, name a Fano point p as follows. If a point was deleted, take that point. If a line was deleted, take any point on that line. The four lines avoiding p have complete incidence triples. At least one surviving line through p contains two surviving points e and f. Its image is an ordinary triangle containing the graph edges e and f; let g be its third graph edge.

Write each ordinary graph edge as the indicator vector of its two endpoints over the two-element field. The three vectors of a graph triangle sum to zero. Model the seven Fano points by the nonzero vectors of the three-dimensional space over the same field. The labels e and f have Fano sum p. Choose a Fano point a outside their span and label the four remaining points using these coordinates. The complete lines avoiding p include those expressing the graph-edge vectors b=a+e, c=a+f, and d=b+f. The ordinary triangle through e and f gives the graph-edge vector g=e+f. Thus seven ordinary edges, counted with multiplicity if necessary, represent
```
a, e, f, a+e, a+f, e+f, a+e+f.
```
At each ordinary vertex the seven membership bits therefore have either zero or four ones. This follows by evaluating all seven nonzero linear forms on its three bits of membership in a,e,f. Summed over vertices, the total number of incidences is divisible by four. Each of the seven graph edges has exactly two endpoints, giving fourteen incidences. This contradiction excludes the required subgraph. Together with the preceding argument it proves the theorem.

[Lean checks the seven-column obstruction](FanoIncidence.lean), including the implication from the four parity equations and the parity identity for an ordinary graph triangle. The structural graph classification, the minimality argument and their assembly above are written deductions from the cited papers.

## Extension to binary matroids

The same argument works for the three-element circuits of a finite simple binary matroid having no Fano restriction, as long as each point lies in at most three such circuits. Use a binary representation in place of edge indicators. The six surviving Fano points give six distinct nonzero columns. The three columns a,e,f are independent, since a=e+f would force b=f. The additional column g=e+f supplied by the surviving line then completes all seven nonzero vectors in their span, a Fano restriction. Hence the circuit hypergraph has a good coloring.
