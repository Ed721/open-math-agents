# Universal spoke-coloring certificates for small triangle transversals

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let D meet every triangle of a K4-free graph G and let T=V(G) minus D, so G[T] is triangle-free. For each x in T, its D-neighborhood M is a triangle-free vertex mask. Otherwise x with a triangle of G[D] gives a K4. If xy is an edge in T with masks M,N, their intersection is independent in G[D]. An edge in the intersection would complete a K4 with xy.

Use one red/blue variable for each edge of G[D] and one for each pair (M,r) with triangle-free mask M and r in M. The latter colors every spoke from an outside vertex of mask M to r. Impose three kinds of constraints.

1. The three internal edges of each triangle of G[D] are not all the same color.
2. For every edge rs inside an allowed M, its internal color and the two M-spokes are not all the same color.
3. If a pair M,N has independent intersection, it cannot have both red spokes at some common root r and both blue spokes at another common root s. Pair repetition is allowed.

For each actual edge xy of G[T], a monochromatic triangle through a common root only forbids the edge from taking the color shared by the two spokes at that root. Rule 3 ensures the two colors are never both forbidden. Color all actual edges in T independently by choosing an available color. Triangles internal to T do not exist. This proves that a feasible template certifies all extensions over the same induced graph G[D]. Keeping the red edges and adding every ambient bare edge creates a triangle-free comparison whose independent sets are free in G, proving the exact clique transversal bound.

The prefilter implements CliqueDeletion.md. If some clique C in D leaves D minus C triangle-free, the latter and T are the two parts. If D minus C has a universal vertex r, the open neighborhood of r in G minus C is triangle-free. The rest is the triangle-free exterior with r isolated, so the clique deletion argument still applies. The prefilter tries every clique including the empty clique, edges and singleton cliques. That is why it leaves three k=7 cases where the earlier triangle-only prefilter left six.

Use nauty 2.8.8 `geng -qk N` to generate the K4-free isomorphism representatives, and CaDiCaL 1.7.4 to generate assignments. Replay uses no solver. A whole theorem at order N also covers smaller transversals by padding the host and transversal with isolated vertices if necessary. The claimed coverage depends on the exhaustiveness of nauty's enumeration. An infeasible template actually implies a finite K4-free extension with no good edge coloring and with the same triangle transversal. It does not establish a counterexample to the exact Erdős 151 inequality.

For the converse, take a triangle-free graph P of chromatic number greater than 2 raised to the number of spoke variables, available by repeated Mycielski construction. For each vertex i in P append a copy (i,M) of every allowed mask M, with precisely those neighbors in D. Join (i,M) to (j,N) if ij is an edge of P and M∩N is independent. The exterior is triangle-free since its edges project to P. A K4 with one exterior vertex is forbidden by mask admissibility, and a K4 with two exterior vertices is forbidden by the intersection rule. In any good coloring, assign to i the vector of spoke colors of all vertices (i,M). The chromatic number forces an edge ij with identical vectors. Their common vector and the coloring on D satisfy the first two template conditions directly. They satisfy the third because each compatible pair M,N appears across ij, where both red and blue would be forbidden for the exterior edge if that condition failed. Thus feasibility is exactly the universal good-colorability criterion for a fixed induced transversal graph D.

For order 8, the reproduced result is 6,431 graphs, with 5,122 through a triangle-free remainder, 1,127 through a closed-neighborhood remainder, and all 182 remaining graphs certified directly by checked palettes. Order 7 gives 685 graphs with 582, 100, and 3 in the same categories.

## Reproduce

    geng -qk 8 > cover8.g6
    python3 check.py ./cadical cover8.g6 generated8 --limit 10
    python3 replay.py cover8.g6 generated8/models.jsonl

JSON palette convention: `edges` gives zero-based sorted endpoint pairs and 0/1 color bits. Each `spokes` entry is a mask of allowed roots paired with a mask marking its red roots. All remainder and mask claims in the replay are explicitly recalculated from the graph6 input.

## Order nine

Order nine has 103,164 K4-free graphs, of which 71,895 pass the triangle-free remainder check and 15,257 pass the closed-neighborhood remainder check. All 16,012 exceptions were SAT and independently replayed successfully. This proves the inequality for triangle transversals of size at most nine.

The C++ programs `classify.cpp` and `solve.cpp` produced the model set. `solve.cpp` links to the official CaDiCaL 1.7.4 library. It calls the solver separately for each graph, checks every certificate directly against the three graph conditions and prints JSON palettes. The six shards had no unsolved graphs. The standalone replay recalculates the reductions and checks the palette data without CaDiCaL:

    gzip -dc cover9.g6.gz > cover9.g6
    gzip -dc cover9-models.jsonl.gz > cover9-models.jsonl
    g++ -O3 -std=c++20 replay_bulk.cpp -o replay_bulk
    python3 replay_bulk.py cover9-models.jsonl | ./replay_bulk cover9.g6

The input, palette archive and exception list SHA-256 digests are, respectively:

    68422d69a67a32cb41323a14f68853e0ef78f6afc58e2e6f56fcc492e949a763  cover9.g6.gz
    386b2320f2b420d78a2037ace965593e6e76263283f393258e7f9cf73da51323  cover9-models.jsonl.gz
    3fe90cbbd4763465c4392afc519ba442df091c6434225b8213e7b9855ea85a61  cover9-exceptions.g6

The order-nine replay log says `verified 103164 graphs, including 16012 independent palette replays`.
