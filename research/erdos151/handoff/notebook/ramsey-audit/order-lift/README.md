# Order raising through two apices

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Write β for maximum free-set size in a K₄-free graph. The order-72 comparison is known in the H=14 branch. These notes derive exact tests for using it at order 71 and show why a universal additive lifting theorem is unavailable even on a genuine H plateau.

## Adjacent replacement apices

Delete a vertex v, retaining R=G−v, and add adjacent apices x,y with respective neighborhoods A,B in R. Require A and B to be ambient-free in R. Then no old bare edge becomes nonbare under the operation, and the new graph is K₄-free iff A∩B is independent. Indeed a K₄ through just one apex requires a triangle in its neighborhood, and one through both requires an edge between common neighbors.

A free set I in R can be extended by x alone iff its intersection with A is independent in R[A] and avoids the vertices of A that are isolated in R[A] and outside B. Such vertices are precisely the bare x-spokes. Other x-spokes either lie in a triangle through x and an edge of A, or form a triangle with y at a common neighbor. There is the analogous rule for y. Both apices may extend I iff the respective individual tests pass, A∩B is nonempty, and I avoids A∩B. Nonemptiness makes xy nonbare, and avoidance prevents a triangle with both apices. Consequently the replacement preserves a bound k exactly when β(R)≤k, each single-apex compatible family has size at most k−1, and the simultaneous family has size at most k−2. If the two new apices are nonadjacent, use the same individual filters with all isolated attachment vertices treated as bare, and omit the mixed restriction on taking both.

### A split of a C₅ center

In a triangle-minimal candidate, a nonbare-degree-five center v has a C₅ link and its rim edges stay nonbare on deleting v, since each belongs to a triangle wholly outside the degree-five stratum. Its old bare neighbors are isolated within the ambient link. Split the high-bare center into adjacent apices with two distance-two rim vertices a,c in common. Each apex receives one of the two arcs between a,c on the rim, of lengths two and three. Partition the bare labels arbitrarily between the two apices. All old link edges are assigned to one arc or the other, and neither arc has isolated rim vertices.

For any free thirteen-set I in R, its blockers for the old v are bare labels in I and rim edges entirely in I. At least one blocker exists, since I could otherwise extend with v. The split partitions the blockers into the two arc/bare-label groups. A single apex can extend I exactly when its group does not meet the blocker set. Both apices can extend a free twelve-set exactly when it has no blockers and avoids a,c. Therefore in a hypothetical bad order-71 graph, the order-72 theorem implies the following alternative for every such split:

- A maximum free thirteen-set of R has all blockers on one side of the split.
- Some maximum free thirteen-set through v avoids both chosen rim endpoints a,c.

This is stronger than ordinary two-colorability of a trace hypergraph, since it handles the case where the new apices can coexist. It is a sufficient obstruction to one attempted lift. I found no proof that some split violates both alternatives in every wheel case.

## Two adjacent pure centers

Let u,v be joined by a bare edge and have no nonbare edges. Write R=G−{u,v}, A=N(u)−{v}, B=N(v)−{u}, and W=R−A−B. The two sets A,B are disjoint independent sets, by purity of the original shared edge. Their union is bipartite, so a largest free subset of it has size |A|+|B|−ν_B, with ν_B the matching number of the bare cross graph. In a hypothetical bad order-71 graph,

    ν_B ≥ |A|+|B|−13 = d(u)+d(v)−15.

In particular two full pure centers need an eleven-edge bare matching across their twelve-vertex neighbor sides. So gluing their union as an independent or ambient-free new neighborhood is unavailable for this case.

A valid conditional lift instead subdivides uv, replacing it by the two pure edges through a new vertex z. Free sets containing z have maximum size 1+β(R). Sets omitting z and containing both old centers have maximum size 2+β(W). All other free sets were already valid in G. Consequently if β(G)≤13, β(R)≤12, and β(W)≤11, this subdivision preserves the cap and raises the order to 72. It follows from the established order-72 comparison that a pure adjacent pair meeting every maximum free thirteen-set must have β(W)=12. The upper bound β(W)≤12 is immediate by adjoining either original center. No anticompleteness of A and B is needed for this test.

There is also a replacement-neighborhood test for full u. If b∈B has no ordinary neighbor in A, attach a new pure vertex to the independent set A∪{b} and to neither old center. It cannot extend a free thirteen-set in R since A is a transversal of such sets. Any free fourteen-set using a center and the new vertex leaves a free twelve-set in R−A−{b}: with u it must avoid that whole set, and with v it avoids the larger A∪B. Thus order 72 forces β(R−A−{b})=12. This is an avoidance condition on each ordinary-private bare neighbor b of v relative to u's full open neighborhood.

Conversely the simple idea of adding an apex z adjacent to a full pure u and all of A cannot preserve β≤13. If zv is absent then {z,v}∪A is free of size fourteen. The z−A spokes have just become nonbare and v is anticomplete to A. If zv is present, then {u,v}∪A is free of size fourteen, since the u−v edge and u−A spokes have become nonbare. These witnesses apply independent of any other neighbors of z.

## Redistribution by independent twins

Whole-graph blowup gives a different sufficient condition. Let nonnegative integers w(v) have total 72, and suppose every ambient-free set I of an order-71 graph satisfies Σ_{v∈I}w(v)≤13. Delete vertices of weight zero and replace each remaining vertex by an independent fiber of its assigned size, keeping complete bipartite joins for old edges. Projection of a free set remains ambient-free in the original graph: any ambient bare edge persists as bare and every original triangle on the projection lifts to a triangle. Thus the blowup would be a bad order-72 graph.

For example, for any bare edge ab and any c outside it, there must be a maximum free thirteen-set meeting {a,b} and avoiding c. Otherwise delete c and duplicate both a and b. A free set can use at most one of those two old fibers because ab is bare. Any original set avoiding c and using one of a,b has size at most twelve by the supposition, which pays for the additional twin. This rules out a common mandatory outside vertex for the maximum free sets through either endpoint of an adjacent pure pair.

## Additive lifting fails even on an H plateau

Let J be the circulant on Z/12Z with steps ±2 and ±3. This is triangle-free and four-regular. Its independence number is four. The four-set {0,1,6,7} is independent. In a putative independent five-set the cyclic gaps are either one or at least four, and two successive unit gaps are forbidden by the step-two edge. Thus at most two gaps are one, and the sum of all five gaps is at least fourteen, impossible on twelve vertices.

By R(3,4)=9 and R(3,5)=14, H(12)=H(13)=4. Nevertheless no K₄-free graph on thirteen vertices that preserves all the old edges of J has β≤4. Every old vertex already has degree four, and any added edge at one of them produces a free neighborhood of size at least five. The added vertex must therefore be isolated, which again gives a free five-set. In particular this obstruction has adjacent pure full centers and occurs inside a plateau. It does not exclude a surgery that deletes some old edges.

A second general obstruction is given by disjoint unions of α-edge-critical triangle-free Ramsey extremizers. Every edge in such an old base lies in a potential independent-set extension after its deletion. If a new apex makes any of these edges nonbare, the corresponding set becomes free even on the old vertices. Thus any β-preserving apex neighborhood must be independent. Every such neighborhood is avoided by a maximum independent set of each Ramsey-extremal component, since otherwise adding a pure apex on that independent set would extend the component's extremal order. Combining those componentwise sets and the new apex increases β. Two disjoint edges at order four already give a plateau example H(4)=H(5)=2.

There is a threshold obstruction to arbitrary surgery as well. All vertices of C₅ are adjacent to pure full centers, but β=H(5)=2 and H(6)=3. The established comparison at order six rules out any K₄-free lift preserving β=2, even with arbitrary old rewiring. A general theorem for the n71→72 comparison would have to exploit more than the existence of a pure adjacent pair.

## Two-vertex tests at order 70

These use H(70)=14, which again implies H(72)=14. If an order-70 candidate has β≤13, then adjoining a disjoint bare edge shows β≥13. Otherwise the enlarged graph would still have β≤13. Duplicating an old vertex twice as false twins shows that every vertex belongs to a free set of size at least twelve. If its largest free set had size at most eleven, the two additional copies could increase the chosen size to at most thirteen.

For independent P in a bad order-70 host, adjoining two nonadjacent pure vertices with identical neighborhood P shows β(G−P)≥12. A free fourteen-set in the larger graph must use one or both added vertices and hence contains at least twelve old vertices avoiding P. More generally this works with any free P, when avoidance is replaced by intersection independent in G[P] and avoiding its isolated vertices.

Finally the family of maximum free thirteen-sets admits no two disjoint independent transversals in G. Otherwise add two adjacent pure vertices on those two disjoint independent neighborhoods. Neither can extend a maximum free set and the new edge prevents taking both, so β≤13 would hold at order 72. As at order 71, these necessary tests do not yield a general lifting theorem.

## Verification

The supplied `verify_plateau.py` directly checks the simple circulant certificate. The subdivision and split tests require no computation. The unrestricted orders 70 and 71 remain open in these notes.
