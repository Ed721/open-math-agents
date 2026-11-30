# Odd-wheel autarkies and one-vertex extensions at order 71

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Call an assignment of two colors to a nonempty set of nonbare edges a good partial coloring if every triangle touching a colored edge already has both colors. In a triangle-minimal counterexample to the free-set inequality, such an assignment cannot exist. Delete one color. Each original triangle touched has a surviving edge of the other color that is now bare, and all old bare edges remain. Thus no free set gained by the operation fails to be free in the original graph.

## Odd-wheel extension is an equivalence

Let C be a set of vertices each of whose nonbare link is an induced odd cycle, and assume no nonbare edge joins two vertices in C. Then G has a good partial coloring if and only if G−C does.

For the forward implication, retain the colors on edges entirely outside C. Every touched outside triangle already has both colors. If the restriction were empty, then a colored spoke at a C vertex would force both of its adjacent spokes in the link cycle to be colored with the opposite color. This propagates around the entire odd cycle, a contradiction. Edges from C that are bare never participate in a good partial coloring as defined here.

For the reverse implication, start with a good partial coloring of G−C and choose a C vertex whenever one of its rim edges is colored. At a selected wheel choose one colored rim edge as the defect. Color its two endpoint spokes equally, opposite to that rim edge, and alternate the other spoke pairs around the path obtained by removing the defect edge. Because the cycle is odd the last endpoint agrees with the first as required. Every triangle at that wheel is bichromatic using the assigned colors, regardless of the colors or absence of colors on the other rim edges. At unselected wheels leave all spokes uncolored. The star assignments are independent of each other since C has no internal nonbare edge. All triangles touching any new or original colored edge are covered.

For a triangle-minimal graph, the earlier cut argument gives exactly this hypothesis for C={vertices of nonbare degree five}. Also every rim edge incident to a C wheel has an additional triangle wholly outside C, so deleting C does not convert any surviving nonbare edge into a bare edge. One can repeat on the residual, peeling pure vertices and the degree-five wheels whenever they appear without changing the existence of a partial coloring. This is an inertness result. It does not imply that those vertices can be erased at the same order while respecting the free-set bound.

## An explicit obstruction to a universal wheel-flattening lemma

Lu's K₄-free Folkman graph L(9697,4) is the Cayley graph on Z/9697Z whose generators are the multiplicative powers of 4. Translations and multiplication by a power of 4 act transitively on its edges. On any edge-transitive graph, the existence of a good partial coloring implies a full good coloring. Translate the partial assignment so that a chosen uncolored edge becomes colored, and merge by keeping all earlier assigned colors and using the new colors just on previously uncolored edges. Each touched triangle was either touched earlier, in which case it already had both colors, or all its assigned colors come from the new partial assignment. Repeating covers all edges. Therefore Lu's graph has no good partial coloring.

The five vertices (1,8209,8208,4588,8246) induce a cycle in that order, checked by `verify_cycle.py`. Attach one new vertex to exactly those five vertices. This preserves K₄-freeness, since its link is triangle-free. The reverse and forward implications above show that the new graph remains without a good partial coloring. The added vertex has nonbare degree five. Add eight more degree-one leaves attached just to that vertex if a wheel apex of total degree thirteen and bare degree eight is desired. Pure bare leaf edges do not affect partial colorability. Thus a theorem eliminating each such wheel by a nonempty partial coloring is false at unrestricted orders and degrees. The example has high maximum degree and does not disprove an order-71 or degree-thirteen-specific erasure theorem. [Lu, Theorem 1](https://people.math.sc.edu/lu/papers/f234.pdf).

## One-vertex transfers from the order-72 theorem

Suppose H(71)=14 and let G be a hypothetical order-71 graph with β≤13. Then H(72)=14 too, by monotonicity and the known order-73 triangle-free witness of independence at most fourteen. Use the established exact order-72 comparison.

For every free set P in G, add a new apex z with neighborhood exactly P. This is K₄-free. No old bare edge belongs to G[P], so its bare status does not change, and all old triangles remain. A free fourteen-set in the new graph must contain z. Its other thirteen vertices form a free maximum set I in G, with I∩P independent in G[P] and avoiding every isolated vertex of G[P]. The first condition prevents new triangles and the second prevents new bare spokes. In particular *every independent set of G can be avoided by a maximum free thirteen-set.*

Every old vertex v additionally belongs to some maximum free thirteen-set, since one can duplicate v as a false twin. The new graph is K₄-free and has unchanged forbidden sets on the old vertices. Its guaranteed free fourteen-set must contain both twins: one alone could be replaced by v, giving the same size in G. Deleting the duplicate gives the asserted maximum set.

## The pure-center residual and its bare stars

Let u be any pure-bare center, let S=N(u), and put R=G−u and X=G−N[u]. The set S is independent. All free thirteen-sets of R hit S, or u would extend them. These free sets use ambient bare status relative to G, which agrees with intrinsic status in R and for edges of G entirely in X that stay nonbare there. More generally any intrinsically free set in X remains ambient free because an ambient bare edge surviving restriction is still bare. Exactly β(X)=12 with respect to G: the bound follows by adjoining u, and attainment follows by finding a maximum set through u via false twinning.

The trace hypergraph on S whose edges are I∩S over all free thirteen-sets I of R is non-two-colorable. If a bipartition of S put both colors in each trace, replace u by two adjacent vertices with disjoint bare neighborhoods on the two parts. The resulting graph has order 72 and is K₄-free. A free fourteen-set must use precisely one new vertex because their shared edge is bare, and then its remaining thirteen vertices would avoid that part of S. This contradicts the trace property. More generally R has no two disjoint independent transversals of its maximum free sets, since either one could be used as one part of the same two-vertex replacement. For any independent P⊂X, the set {u}∪P is independent in G. Applying apex avoidance shows that R−P always has an ambient free thirteen-set. Consequently no independent subset of X alone is a transversal.

For a full pure u, every outsider belongs to a bare star D_s=N_B(s)∩X for some s∈S, since otherwise it could join S. Each D_s is an ordinary independent set. For a fixed active Folkman core F with support W, if W is disjoint from S and five bare stars cover W, F is properly five-colorable. If W meets S it suffices to cover W−S by four bare stars and use W∩S as an additional independent color class. A proper five-coloring yields good edge coloring by pulling back the decomposition of K₅ into two 5-cycles. Either coverage is therefore impossible in a bad graph. In particular when all anchors in S are pure and five stars cover X, the whole triangle-bearing support is inside X and the inequality holds.

When all anchors are pure, a useful exact formulation is to let X_J contain outsiders whose bare traces into S are contained in J⊆S. Use ambient free-set numbers for these subgraphs. Then β(X_J)≤|J| because S−J can be adjoined freely. A set J is tight if β(X_J)=|J|. The traces of maximum free sets in R are precisely the complements of the proper tight sets. The split-center result says that in any bipartition of S at least one part is contained in a proper tight set. This uses the actual free-set numbers of the induced outsider subgraphs, not just their orders. Neither the five-star coverage nor the contradictory trace bipartition has been established for every pure center.

For a full pure center, the trace hypergraph has some edge of size at most seven, by considering a 6+7 split. If its minimum edge size equals seven, then every seven-subset of S is realized, since its six-element complement contains no trace. This forces |X_J|≥6 for every six-subset J even when the anchors are nonpure. Let p,q count outsider bare traces of sizes one and two. Counting the pairs (x,J) with |J|=6 and D(x)⊆J then gives

    6 binom(13,6) ≤ p binom(12,5) + q binom(11,4) + (57−p−q) binom(10,3),
    672p + 210q ≥ 3456.

Thus if all outsiders have at least three bare anchors, a maximum free set of R uses at most six anchors. This is a necessary condition from the order-72 transfer, without assuming the comparison holds at order 70.


## Replay

Run `python3 verify_cycle.py` to verify the ten pair incidences of the explicit induced C₅. The audit ran under the original runner on the original test machine. The order-72 transfers refer to the previously code-reviewed project proof for that order and do not assume unrestricted order-70 comparison.
