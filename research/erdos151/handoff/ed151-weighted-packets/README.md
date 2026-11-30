# Routed triangle-free packets

Let H(n) be the minimum independence number of an n-vertex triangle-free graph. Let β(G) be the largest set avoiding all ambient bare edges and triangles of a K4-free graph G. Put W=V(G)∖D for any triangle transversal D, and let Q be the ambient bare graph restricted to W. Then α(Q)≤β(G). Any triangle-free replacement of Q of order at least |W|+|D| and independence at most α(Q) proves H(|V(G)|)≤β(G), by taking an induced subgraph of the required order.

## Replace marks by lists

Let M be an independent set in a triangle-free graph Q, and let X=V(Q)∖M. For each m∈M put N_m=N_Q(m)⊆X. Choose a triangle-free graph P, and for each p∈P a nonempty list L_p⊆M. Replace M by P, leave Q[X] intact, and attach p to the union U_p of N_m for m∈L_p. Assume each U_p is independent in Q[X] and U_p∩U_q=∅ whenever pq∈E(P). These conditions prevent triangles using one or two added vertices, respectively, so the replacement is triangle-free.

Suppose that every independent set A of P obeys |A|≤|⋃_{p∈A}L_p|. For any independent set I of the replacement, Hall's theorem applies to the lists of I∩P since every subset of I∩P is independent. Route the added vertices in I injectively to their matched marks. Their images are mutually independent in Q, and no image has an old neighbor retained in I, since p saw every old neighbor of its eligible mark. Thus the replacement has independence number at most α(Q).

The test also supports independent false-twin fibers of sizes w_m over the old marks, using the same old neighborhood N_m for every clone over m. Replace p by a false-twin fiber of size u_p. The capacity version of the sufficient condition is Σ_{p∈A}u_p≤Σ_{m∈⋃_{p∈A}L_p}w_m for every independent support A in P. For any particular independent set, make one copy of each list per selected p clone, and one copy of each label per available old clone. These inequalities give Hall for every subset of the selected copies. The increase in order is Σu_p−Σw_m. In particular, equal weights w on all fibers multiply the unweighted gain by w.

A sufficient distance hypothesis for an unweighted packet is that all its distinct marks have pairwise distance at least four in Q, and every edge of P joins disjoint lists. Each N_m is independent by triangle-freeness. The distance condition makes the N_m pairwise disjoint and anticomplete. The direct U_p tests may be weaker in particular templates. Several packets may be used at once on disjoint groups of marks whose union is independent. There are no edges between distinct packets and their routing ranges are disjoint, so the gains add. The marks need only satisfy the distance condition within each group.

## Two explicit packets

The Petersen packet uses five marks. Its ten vertices are the unordered pairs of marks, with adjacency for disjoint pairs. There are no three disjoint pairs. A pairwise-intersecting family of distinct pairs either shares a common mark or is the three edges of a triangle. In both cases its union is at least its size. The net increase is five vertices.

An eight-mark packet has nineteen vertices, with the following integer masks describing triples of marks numbered from 0 to 7.

```
137 164 100 41 14 98 42 81 193 133 11 52 26 148 146 176 69 70 73
```

Again join disjoint lists. Three disjoint triples require nine marks, so the graph is triangle-free. The standalone check.py enumerates all independent sets and compares their cardinalities with the popcounts of their unions. Since the check includes all subsets, this verifies Hall directly. The net increase is eleven vertices. The seeded C++ search is included separately. Its success is unnecessary for verifying the displayed certificate.

The ordinary distant-marks star adds only seven vertices from eight marks. For example a matching of eight edges permits the full gain of eleven and has no isolated vertices and at most eight independent marks, so the prior star construction on that residual cannot give more than seven. This compares the capacities of the two methods on a fixed residual.

## Gluing triangle-free blocks

For disjoint triangle-free blocks Q_i, choose a maximum independent set in each. Assign the selected vertices of block i to distinct rows, using rows numbered from one through α(Q_i). Within each row put any eight marks into each eight-mark packet, or five into a Petersen packet, using no two marks twice. Within a row the marks come from distinct blocks. Across rows all marks are independent. Each eight-mark packet earns eleven vertices and each Petersen packet earns five. The earlier distant-marks stars can still be used on rows or on disjoint groups of marks not assigned to packets, since they use only their own old marks and original neighborhoods. More precisely, the neighborhoods have no original edges to any mark in another group, so the new comparator edges in one group do not affect triangle prevention in another.

In particular, for eight block orders n_i and a=min_i H(n_i), use one eight-mark packet in each of the first a rows. The construction on eight extremizers proves
```
H(Σ n_i + 11a) ≤ Σ H(n_i).
```
For eight equal independence budgets this gives M(8k)≥8M(k)+11k, where M(k) is the greatest order of a triangle-free graph of independence at most k. The same packet rules apply to disconnected ambient bare residuals even when the host connects them through nonbare edges.

## Appending packets without changing the old graph

Let T be triangle-free and for each i∈V(T) choose an independent port S_i⊆V(Q) and a nonnegative integer t_i. Attach an independent packet of t_i new vertices to all of S_i. Join packets completely when ij∈E(T), requiring S_i∩S_j=∅ on those edges. This graph is triangle-free. If A is the support of a selected set of new vertices, A is independent in T and the old selection is in Q−⋃_{i∈A}S_i. Conversely a maximizing independent set may take all t_i vertices in its support. After deleting zero-weight packets the exact independence number is
```
max { Σ_{i∈A} t_i + α(Q−⋃_{i∈A} S_i) : A independent in T }.
```
Thus any choice of total capacity at least |D| with the maximum at most β(G) proves the desired comparison. It suffices to use any independently certified lower bound on β(G) as the target budget.

With a single port, one can append α(Q)−α(Q−S) twins at no increase in independence. This can apply to diameter-two saturated residuals. For example take a C5 blow-up with class sizes t,1,1,1,1. Its independence number is t+1, and removal of the first class leaves a path of independence number two. Thus one can append t−1 twins while preserving the independence number. All nonadjacent pairs of the residual have a common neighbor, and there are no isolates.

Conversely, an induced extension from order |Q| to any larger triangle-free graph with budget α(Q) requires some independent S⊆V(Q) with α(Q−S)<α(Q). Restrict to Q and any one new vertex, whose old neighborhood is such an S. Thus every triangle-free order-extremizer for a fixed independence budget satisfies α(Q−S)=α(Q) for every independent S. If Q has order M(k)−h and α(Q)≤k, every independent S has α(Q−S)≥k−h, since attaching h+1 twins would otherwise exceed M(k). This obstruction is for retaining the old induced graph. Routed packets avoid it by replacing a group of old vertices.

## Auxiliary extremizers and the exact neighborhood conflict test

If F is triangle-free with a maximum independent set A, use the vertices of F−A as a packet. The list of x is N_F(x)∩A, under a bijection from A to the removed marks. These lists are nonempty by maximality. For an independent set I in F−A, the independent set (A∖N_F(I))∪I shows |I|≤|N_F(I)∩A|. Two adjacent packet vertices have disjoint lists by triangle-freeness. This gives a net gain of |F|−2|A| at pairwise distance four. In particular one may substitute an extremizer of order M(m) at m marks and gain M(m)−2m. This subsumes the fixed gains of the two explicit packets when the corresponding extremizer is available.

The precise conflict test is asymmetric between lengths two and three. Define J₂ on A by joining a,b if F contains a length-two walk a–p–b. Define J₃ by joining a,b if F contains a length-three walk a–p–q–b. As A is independent and F triangle-free, the interior vertices of these walks are in F−A. Define K₂,K₃ analogously on the independent marks in Q. Under the labeling bijection π, the substitution preserves triangle-freeness exactly when π(J₂) is edge-disjoint from K₃ and π(J₃) is edge-disjoint from K₂. Indeed, an auxiliary vertex p makes a triangle with an old exterior edge exactly if two of its labels have neighborhoods joined by that exterior edge. An adjacent pair p,q makes a triangle with an old vertex exactly if one label of p and one of q have that vertex as common neighbor. Triangle-freeness eliminates these conflicts for equal labels already. Thus distance three is allowed wherever the corresponding auxiliary marks do not have a common neighbor. Distance two is allowed wherever the auxiliary marks have no length-three walk. Marks may exhibit both conflicts at once if there are five-cycles.

## When the odd-cycle path test can fail

On any fixed independent mark set I, let R join distinct marks if they have no length-three walk in Q, and let K₂ record common neighbors. There is a usable simple path in R precisely when some connected component of R contains a pair not joined in K₂. Any path between them can be shortened to a simple path. Thus a failure on I is exactly the condition that all components of R are cliques in K₂, with every pair in different components admitting a length-three walk.

Write B₃ for the maximum over x∈I of the number of other marks reachable from x by a length-three walk, and C₂ for the maximum clique size of K₂. Each component of R has order at least |I|−B₃, so a path is forced by |I|>B₃+C₂. If Q has girth at least seven, each K₂ clique of size at least three shares a single common neighbor. Indeed common neighbors of pairs are unique by the exclusion of four-cycles, and three distinct pair witnesses would give a six-cycle. This gives C₂≤max(2, max_x |N_Q(x)∩I|). In bipartite Q a single side has no length-three walks between its marks. Two vertices of that side without a common neighbor suffice. In any diameter-two triangle-free graph, any independent pair has a common neighbor. The path test fails on every mark set in such a graph, and this is also an obstruction to all auxiliary packets that need pairwise disjoint old neighborhoods on auxiliary length-three pairs.

One can pack distance-four marks from any subset U of a graph Q, even if the complement of U is dense. Take an independent set in the distance-at-most-three conflict graph on U. The random priority construction chooses each vertex that precedes all its conflict neighbors, giving a packing of size at least Σ_{x∈U} 1/|U∩B_Q(x,3)| in expectation and hence for some priority order. At maximum degree Δ≥1 the simpler bound is |U|/[1+Δ+Δ(Δ−1)+Δ(Δ−1)²]. An m-mark packing provides capacity M(m)−2m toward the triangle transversal. The gain is quadratic up to a logarithm by the triangle-free Ramsey lower bound. Globally bounded-degree regimes already admit direct greedy independence bounds, so the useful case here is a large sparse pocket inside a much denser bare residual. [Hefty, Horn, King and Pfender](https://arxiv.org/abs/2510.19718)
