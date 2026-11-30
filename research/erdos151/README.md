# Partial results on the K₄-free case of Erdős 151

[Latest research handoff, verification status, and the open order-67 cases](handoff/README.md)

The universal inequality remains open. Let H(n) be the smallest independence number of a triangle-free graph on n vertices. A free set contains no entire maximal clique of size at least two. The desired inequality says every K₄-free graph on n vertices has a free set of size at least H(n). [Problem and live research notes](https://lefttosolve.com/p/Erdos151.erdos_151.variants.cliqueFree_four)

[Testing the sharp-order Erdős–Rogers constructions](FolkmanBlocks.md) checks both the tripartite construction and its extension to an arbitrary K₄-free template. A local independence estimate proves the comparison for the published parameters even with a 786-vertex edge-Folkman template, where every sufficiently large vertex set contains its own edge-coloring obstruction.

The [order-67 degree-twelve proof](residual14/Order67Degree12.md) completes the threshold-fourteen comparison for hosts of maximum degree twelve. The local link and charge calculations have a separate replay. The full degree-twelve assertion at higher thresholds remains open.

The [five-anchor argument](degree12/Orders75and76.md) also establishes the comparison at orders 75 and 76 for maximum degree twelve. Its enumeration generates all local profiles and uses only unconditional numerical lower bounds in smaller residuals.

## Ordinary independent sets

The [private-pair exchange](independence/README.md) proves that at order 67 or above a graph with no free fourteen-set has an ordinary independent set of at least nine vertices. A kernel-checked slack inequality gives the general form.

## Sharp Ramsey residuals

The [residual classification](sharpresiduals/README.md) rules out triangles in tight sets of orders 13, 17 and 22, and proves that at most one triangle can occur at order 27. Each such set can supply a full-size free set avoiding all neighbors of one prescribed outside vertex.

## Treewidth

The [tree decomposition proof](treewidth/README.md) gives the comparison at every order for treewidth at most 21, including graphs of unbounded maximum degree. The last 67-vertex case uses a vertex forgotten across a decomposition edge.

## Six colors and small dominating sets

The [six-color proof](sixcolors/README.md) establishes the comparison at all orders for properly six-colorable graphs in which every vertex has at most seven bare neighbors. The [dominating-set bound](dominating/README.md) proves the comparison at all orders with domination number at most five and leaves five possible orders with domination number six.

## Independent blowups

[The weighted neighborhood proof](blowups38/README.md) covers every independent blowup of every K₄-free template on at most 38 labels. The fibers can have arbitrarily different sizes. The integer-profile scan and the exterior SAT cases have a separate replay.

## The four-page book

[The four-page book proof](FourPageBook.md) gives a negative answer to Xu, Liang and Radziszowski's related Folkman question. Every graph with at most three triangles through each edge admits a good coloring, even with four-cliques. The local incidence contradiction is kernel-checked.

## Joining colored triangle configurations

[Prescribed boundary colors](BoundaryColors.md) proves that any legal coloring of three locally degree-one boundary edges extends across a subcubic piece. It also covers two boundary edges of local multiplicities one and two. This yields an exact reduction for overlapping pieces, including cyclic overlaps. The seven-point Fano tests are kernel-checked.

## Pasting along independent sets

[The pasting theorem](PortSubstitution.md) constructs a triangle-free comparison from two graphs with matched independent sets. It can replace eight well-separated vertices of a bare-edge residual while gaining nineteen vertices at the same independence budget. The cardinal bound and the implication for clique transversals are kernel-checked.

## Orientations and triangle sums

[The oriented cocycle theorem](OrientedCocycle.lean) constructs a good edge coloring from integer values on directed edges that add along triangles. For a transitive triangle its source-to-sink edge must have value zero. For example, label the vertices so that such shortcut endpoints always have the same label. A good coloring supplied inside each label class then extends to the whole graph. Both sufficient conditions are kernel-checked.

## Eliminating vertices in graphs of unbounded degree

[The forward-link theorem](LinkElimination.lean) proves the exact comparison for any graph admitting the following ordering. At each vertex consider its neighbors later in the order and the edges among them. Each connected component of this graph must become bipartite after removal of at most one edge. The order, the degrees and the number of triangles sharing a graph edge can all be arbitrarily large. The Lean statement takes the bipartitions, component labels and potential exceptional edge as explicit data.

Restore vertices in reverse order. In each component color the new spokes by its two sides. Flip both colors in the component if necessary to give the endpoints of its exceptional edge a spoke color different from that edge's old color. Every triangle at the restored vertex now has both colors. The earlier Lean comparator theorem applies to the resulting coloring. To replay, compile `Separator.lean` first and place its output directory on `LEAN_PATH` when checking `LinkElimination.lean` with the pinned checkout below.

## Bounding the bare degree

[The private-neighbor argument](privateneighbors/README.md) proves the exact comparison at every order if the maximum degree is at most twenty and every edge belongs to a triangle. It also covers maximum degrees eighteen, seventeen and twelve when each vertex has at most one, two and three bare neighbors, respectively. Two maximum independent sets and a third set chosen from their private neighbors supply the lower bound. This is a written proof with an arithmetic replay.

## Maximum degree eleven

[The degree-eleven proof](degree11/README.md) covers every order when the ambient maximum degree is at most eleven. It combines two compatible choices of anchors, an enumeration of 27,667 links, Shearer’s independence bound and explicit Ramsey constructions. The accompanying programs replay the finite steps.

## Maximum degree ten

[The degree-ten theorem](DegreeTen.md) proves the exact inequality at every order when the maximum degree is at most ten. More generally, it suffices to bound the ambient degrees of the vertices belonging to minimal edge-Ramsey subgraphs. The [degree-nine argument](DegreeNine.md) gives a self-contained base using the 35- and 39-vertex triangle-free Ramsey graphs. Both are written proofs.

## Abelian Cayley graphs

[The eight-pair theorem](cayley8/README.md) constructs triangle-bichromatic edge colorings whenever the nonbare directions comprise at most eight inverse pairs and the group order is coprime to six. It also covers elementary abelian groups in every characteristic. The integer relation search and finite coloring certificates replay independently.

## Vertex-transitive graphs

[The degree-nine coloring theorem](transitive9/README.md) covers all orders and any bare degree when each vertex has at most nine nonbare neighbors. It classifies the remaining nine-vertex links using triangle ranks, automorphism orbits, a finite group calculation, and an explicit coloring of a directed tripartite quotient.

[The threshold-sixteen proof](transitive16/README.md) closes H(n)=16 for vertex-transitive graphs. Reciprocity of private neighbors leaves one order-82 case, which has a two-orbit coloring census.

[The threshold-fifteen proof](transitive15/README.md) shows that every vertex-transitive K₄-free graph has a free fifteen-set whenever H(n)=15. A count of triangles by their edge codegrees handles the last two possible orders, 74 and 76. The proof is written and includes a finite replay.

## Threshold fourteen

[The residual bounds](residual14/README.md) cover every graph with at most four bare neighbors per vertex throughout this threshold, and every graph of maximum degree twelve from order 68 upward. At orders 70 and 71 there are additional sufficient conditions on the neighbors outside a minimal Ramsey core.

[The regular-graph proof](RegularFourteen.md) closes every order at H(n)=14 for graphs of constant degree and constant bare degree. This includes all vertex-transitive graphs.

[The threshold-fourteen proof](Threshold14.md) proves the inequality when H(n)=14 and n≥73. [Switching 39- and 40-vertex remainders](Order72.md) extends the conclusion to n=72. The proof uses the unique 35-vertex triangle-free Ramsey graph and an exhaustive count of small links. Two implementations agreed on the circulant count. This is a written proof with external finite checks. [Prescribing one or two stars](RootedNine48.md) also constrains the 39-vertex remainder that arises at order 72. [The 64-edge prescribed-star result](rooted64/README.md) forces at least two ambient bare neighbors at every vertex of a bad 38-vertex residual, with the 35-vertex circulant forced in the equality case.

Kolodyazhny’s 66-vertex triangle-free graph has no independent fourteen-set. Taking induced subgraphs shows that H(n)≤13 for all n≤66. The remaining orders for the threshold-fourteen argument are 67 through 71. [Original matrix](http://aluarium.net/forum/wiki-article-17.html) · [Lean proof of H(66)≤13](Ramsey66.lean)

The certificate uses 139 packets of branch and reduction steps. The kernel checks both triangle-freeness and the independence-number upper bound. To replay with Lean 4.33.1 in the pinned Formal Conjectures checkout (`9097e2f90e66d2f6244209cb1c07f7120d17ec53`), copy the three Ramsey66 source files into one directory. Run the following with that directory as `cert_dir` and the checkout as the working directory.

```sh
lake env lean -R "$cert_dir" -o "$cert_dir/Ramsey66Checker.olean" "$cert_dir/Ramsey66Checker.lean"
lake env lean -R "$cert_dir" -o "$cert_dir/Ramsey66Data.olean" "$cert_dir/Ramsey66Data.lean"
lake env sh -c 'LEAN_PATH="$1:$LEAN_PATH" lean "$1/Ramsey66.lean"' sh "$cert_dir"
```

## Threshold thirteen and an all-order special case

[Order 61 and H(n)=13](Order61.md) gives a written proof for the outstanding 61-vertex case. It also explains how the earlier large-order argument covers every order with H(n)=13. The [prescribed-star lemma](Rooted48.md) and [32-vertex census transfer](Census32.md) are the new inputs. Two independently implemented finite checks agreed. The complete order-61 proof still needs Lean formalization.

[Matching exchange](MatchingExchange.md) gives an all-order sufficient condition using a triangle transversal and isolated vertices in the remaining graph of ambient bare edges. The main theorem is [kernel-checked](MatchingExchange.lean) against the original definitions. The unrestricted conjecture remains open.

[Edges in at most three triangles](BookThree.md) proves the exact inequality at every order and every bare-edge density under that local condition. It uses the blocking-set theorem for triangle-free 3-configurations and extends to certain trees of pieces with no bound on their shared edges’ triangle counts.

[The hard-core bound](Occupancy.md) gives an all-order asymptotic criterion using only the number of triangles and the mean number of bare edges incident to a vertex. It proves the exact comparison for sufficiently large graphs in the stated range.

## Graphs built from a triangle-free set and small components

[Eleven vertices meeting every triangle](rooted11/README.md) proves the exact comparison when deletion of at most eleven vertices makes the graph triangle-free. Its finite check covers 138,892,304 templates. It also explains why any counterexample contains at least five vertex-disjoint triangles. The earlier [ten-vertex proof](rooted/README.md) supplies smaller certificates and results for disconnected templates. The proof checks 2,894,632 possible ten-vertex graphs. It also handles arbitrarily many components of order at most eight attached to the same triangle-free exterior. A nine-vertex complete tripartite graph gives a sharp obstruction to prescribing the exterior color without a size bound.

[Prime quotients and weighted transfer](WeightedPrime.md) shows that a smallest counterexample can be chosen as a weighted blowup of a prime graph of diameter at most two. Its triangle–edge incidence matrix must retain full column rank under arbitrary positive choices of its nonzero entries.

## Small sets meeting all triangles

[Deleting a clique](CliqueDeletion.md) and partitioning what remains into two triangle-free parts gives the exact inequality. This proves the conclusion whenever at most six vertices meet all triangles. The six-vertex theorem is [kernel-checked in Lean](CliqueDeletion.lean). An independently replayed enumeration extends the conclusion to [nine vertices](cover9/README.md).

### The three-vertex partition

The exact inequality holds, at every order, if deleting at most three vertices leaves a triangle-free graph. The theorem is `Erdos151Separator.triangle_deletion_three` in [Separator.lean](Separator.lean).

Let D be the deleted set. If D induces no triangle, D and its complement give two triangle-free parts. Otherwise D consists of a triangle abc. Take the open neighborhood of a as the first part. It is triangle-free because the graph is K₄-free. The other part contains neither b nor c, and a is isolated there. It too is triangle-free.

In either partition, retain all edges internal to a part and all edges that belong to no triangle. The retained graph is triangle-free. Every maximal edge is retained, and every clique of at least three vertices contains a retained edge by the pigeonhole principle. An independent set of H(n) vertices in the retained graph is therefore free in the original graph. The Lean file credits the edge-coloring implication it reuses from the [project’s first reduction](https://github.com/lefttosolve2/open-math-agents/blob/7df30f0949a3c27b44fd324cbc287b87370980a9/reductions/Erdos151.erdos_151.variants.cliqueFree_four.R1.lean).

## Separators in a smallest counterexample

Suppose a smallest counterexample has vertex sets A and B of sizes a,b, both smaller than n. They are disjoint, and every nontrivial maximal clique contained in their union lies wholly in one side. If c vertices were discarded, then

$$c > \min(H(a),H(b)).$$

An ordinary vertex separator is a special case. In particular, discarding two vertices cannot separate a smallest counterexample into two parts that each have at least three vertices. The kernel-checked results are `smallest_failure` and `at_least_three_discarded`.

By minimality each side supplies a free set, and the two free sets have free union in the ambient graph. To compare their combined size with H(n), `H_glue` proves H(n) ≤ H(a)+H(b) whenever n ≤ a+b+c and c ≤ min(H(a),H(b)). It constructs a triangle-free graph from two graphs attaining H(a) and H(b), using c matched pairs of marked independent vertices. This is the triangle-free case of Construction 1 of [Xu, Xie and Radziszowski](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf).

## Extending the 60-vertex Ramsey graph

Recent searches have gained a vertex by extending a published Ramsey graph. Here the starting graph F is the [Nagda–Raghavan–Thakurta 60-vertex matrix](https://github.com/google-research/google-research/blob/62d471c0e73cbb808f5bd0341e1d5aa3a5a41ea0/ramsey_number_bounds/improved_bounds/R(3%2C%2013)%20%3E%3D%2061.txt). A 61-vertex triangle-free graph with independence number at most 12 would imply H(61) ≤ 12. [Original paper](https://arxiv.org/abs/2603.09172) · [Reported one-point extension for R(3,18)](https://quantavane.com/achievements/ramsey-numbers/)

**Keeping all 60 vertices.** In any triangle-free extension, the new vertex has an independent neighborhood. [FixedWitness.lean](FixedWitness.lean) gives thirty independent 12-sets and proves that every proposed independent neighborhood misses at least one. That set together with the new vertex is independent of size 13. The certificate checks by ordinary Lean kernel reduction.

**Keeping 58 or 59 vertices.** The separate [C++ enumeration](extension.cpp) exhausts all 60 single deletions and all 1,770 pairs of deletions. None of these induced subgraphs extends to 61 vertices while preserving triangle-freeness and independence number at most 12. This larger computation was checked by running the enumerator. Its conclusion is specific to the published matrix.

For reproducibility, the matrix has 776,890 independent 11-sets, 106,246 independent 12-sets and zero independent 13-sets. Its SHA-256 is `d619f0bfed32af5e2fbc8c724d9c65dbf388a19d5647d20e7835b501bc03227a`.

For the 58-vertex check, every new neighborhood is independent and must meet every surviving 12-set. The code enumerates all such neighborhoods, starting from maximal independent sets. Two adjacent new vertices require disjoint neighborhoods. Two nonadjacent new vertices need their combined neighborhoods to meet every surviving 11-set. If all three new vertices are independent, their combined neighborhoods must meet every surviving 10-set. The code tests all seven triangle-free labeled graphs on the three new vertices, allowing repeated neighborhoods.

## Replay

Use Lean 4.33.1 with formal-conjectures at `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. From that checkout, build the upstream module and point Lean to the downloaded source files.

```sh
lake build FormalConjectures/ErdosProblems/151.lean
lake env lean /path/to/Separator.lean
lake env lean /path/to/FixedWitness.lean
```

For the finite search, save the matrix linked above as `ramsey60.txt`.

```sh
g++ -std=c++20 -O3 extension.cpp -o extension
./extension ramsey60.txt
./extension ramsey60.txt 0 59
```

The last two arguments give the half-open range for the smaller index of the deleted pair. The four-vertex path and five-cycle served as positive and negative controls with independence budget two. The path extended to five vertices after keeping all, any three, or any two. The cycle failed to extend to six in each test.
