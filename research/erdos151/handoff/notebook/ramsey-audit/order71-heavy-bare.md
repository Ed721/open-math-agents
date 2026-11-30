# Heavy bare neighborhoods at order 71

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Consider the H(71)=14 branch and suppose G is a K₄-free counterexample of order 71 with β(G)≤13. Here free sets avoid all ambient triangles and ambient bare edges. Every open neighborhood is free, hence Δ(G)≤13. These are necessary conditions for the remaining unresolved order-71 branch. The arguments use the verified exact comparison on orders at most 66 where indicated.

## Triangle erasure and the degree-five stratum

Among counterexamples choose one minimizing the number of triangles, then maximizing the number of edges. A nonempty partial red–blue coloring of nonbare edges is admissible for erasure if every triangle touching its colored edges already has both colors. Delete the blue edges. Every triangle touched by this operation has a red edge that has become bare, and every old bare edge remains bare. Thus a free set in the resulting graph is free in G. Such a nonempty partial coloring contradicts minimality of the number of triangles.

At each vertex consider the link on its nonbare neighbors. A bipartite connected component would allow the corresponding spokes to be colored with opposite colors along the component, a forbidden partial coloring. Thus the nonbare degree ν of a vertex is zero or at least five. At ν=5 the whole nonbare link is C₅. Write C for the set of these vertices and W for the vertices of nonbare degree at least six. In particular a degree-plus-bare degree of at least 21 arises only at a pure-bare vertex of degree at least 11, or at a degree-13 member of C with bare degree eight.

The following structural conditions hold for the entire degree-five stratum C, at every order where triangle minimization is applicable.

1. **No nonbare edge within C.** Suppose u,v∈C and uv is nonbare. Its two common neighbors are the ends of the paths obtained by deleting the appropriate position in each of the two C₅ links. To color the nonbare crossing spokes of the cut {u,v}, form the graph where spokes are adjacent when they occur in one triangle, so they must receive opposite colors. It consists of the two length-three paths, with their ends coupled across the two common neighbors by one edge each. The resulting C₈ is bipartite, giving a forbidden partial coloring. Also, two C vertices with a common neighbor cannot be joined by a bare edge. Consequently the C-neighbors of any fixed vertex are independent in G.
2. **Every W vertex has an odd link cycle entirely within W.** Fix v∈W. Each position corresponding to a nonbare neighbor in C has link degree two, since its spoke at its other endpoint lies in the C₅ link. These positions are pairwise nonadjacent. Suppose deleting all of them leaves a bipartite link, and choose a two-coloring of that remaining link. Put into a cut with v precisely those C positions whose two page vertices have opposite colors. A C position omitted from the cut has same-colored page vertices, so give its spoke the opposite color. A C position included in the cut contributes a path of length five between the two page positions in the crossing-spoke conflict graph. It comes from the length-three path of that leaf's C₅ after deleting v, and its two endpoint couplings to the central link. Thus its page endpoints have opposite prescribed colors, and the coloring extends along this path. There is no triangle involving two selected C leaves, so the paths have no additional conflict edges. All crossing spokes can be colored, giving the forbidden partial coloring. This proves the assertion. Consequently each v∈W has at most ν(v)−5 nonbare neighbors in C. In particular a nonbare-degree-six vertex has at most one such neighbor.
3. **Every C₅ rim edge belongs to a triangle entirely within W.** Let xy be such an edge. If all its triangle apexes were in C, color each of their C₅ stars with one defect on the xy wedge, getting the same color on those two spokes in every star and opposite colors on all other consecutive spokes. Color xy opposite to the defect color. All triangles containing xy now have both colors, as do all other triangles touching a colored spoke. The C stars overlap in no spoke because there is no nonbare edge within C. This is a forbidden partial coloring.

Thus the triangles at heavy C₅ vertices cannot be supported only by one another. The surviving set W has an odd cycle in every open nonbare link induced there. The incidence count 5|C| ≤ Σ_{v∈W}(ν(v)−5) follows as well. Every active Folkman-core vertex remains in W, though its minimum core degree gives a stronger bound than this last inequality on how many C neighbors it can have.

## Bare distance two around a pure center

Edge maximality implies every nonedge has a common G-neighbor. Otherwise adding that edge creates no triangle and makes a new bare constraint, without increasing β. Thus the ordinary graph has diameter two. The maximum degree bound gives 71≤1+13d(v), hence d(v)≥6 everywhere. This ordinary diameter statement does not make the bare graph diameter two.

Let u be pure bare, with S=N(u) of size k. The set S is independent. For each x outside its closed neighborhood define the bare trace D(x)=N_B(x)∩S, where B is the spanning bare graph. The outsiders with D(x)=∅ induce independence number at most 13−k, since any independent set among them combines with S to give a free set. By K₄-freeness and R(4,3)=9, a pure center of degree 13, 12, or 11 has at most 0, 3, or 8 vertices at bare distance greater than two, respectively.

Let P_i be the set of pure centers of degree i and let P be their union for i∈{11,12,13}. For any vertex v, the bare radius-two ball aside from v has size at most Σ_{s∈N_B(v)}b(s) ≤13b(v). In particular every nonpure vertex v has b(v)≥⌈|P_13|/13⌉. For any b₀ with |P|>13b₀, the number of nonpure vertices with b(v)≤b₀ is at most

    (3|P_12| + 8|P_11|) / (|P|−13b₀).

This follows by counting missed domination pairs. It gives a quantitative restriction for many heavy pure centers. For example, if |P_13|≥40, every nonpure vertex has at least four bare edges and the nonbare graph has maximum degree at most nine. The all-order ordinary coloring conjecture at that latter maximum degree is still open, so this does not finish that case.

If there are at least 51 pure vertices in total, the remaining triangle-bearing support has size at most 20, so the nonbare graph has an ordinary good edge coloring by the edge-Folkman lower bound. This closes the exact comparison in that case. [Bikov–Nenov, Theorem 1.2](https://ajc.maths.uq.edu.au/pdf/77/ajc_v77_p035.pdf).

## Bare trace constraints at a full pure center

Now let k=13, with 57 outsiders. Every trace is nonempty. If x,y have intersecting traces, they are nonadjacent, since a common bare neighbor forbids their adjacency in G. For J⊆S let X_J consist of outsiders with D(x)⊆J. Then α(G[X_J])≤|J|, by combining an independent set from X_J with S−J. If all retained anchors S−J are pure, that combination works for any free set of X_J because it is anticomplete across. For those J the verified comparison through order 66 gives |X_J|≤R(3,|J|+1)−1. In the last step any intrinsically free set of G[X_J] remains ambient free.

A singleton trace has multiplicity at most one. A two-element trace has multiplicity at most two, and at most one if either label has a singleton representative. This follows by adding its outsiders and the available singleton representative to S minus the one or two labels, since they all share a bare neighbor. In particular

    Σ_{s∈S} b(s) ≥ 13 + 2·57 − p ≥ 114,

where p is the number of singleton representatives. Every anchor with b≥9 is pure in a triangle-minimal graph, since otherwise its nonbare degree would be at most four. An active core anchor has b≤5. In particular if a is the number of active core anchors then 114≤5a+13(13−a), so a≤6. A sharper formulation for r pure anchors of degrees d_i and a active anchors is 114≤104−3a+Σ_{i≤r}(d_i−8).

When both s,t have singleton representatives x_s,x_t and the pair trace {s,t} occurs, its outsider is nonadjacent to both representatives. The order-14 exchange replacing s,t by the three outsiders fails only if x_sx_t is bare, or if it is a nonbare edge and its endpoints share a neighbor among the retained S−{s,t}. Therefore define a forced graph on the representatives by those occurring pair traces. If S has at most two nonpure vertices, this forced graph is triangle-free. A triangle would have three nonbare edges, each of which needs a common retained nonpure anchor, and reusing an anchor for two edges gives a K₄. Thus when p=13 and S has at most two nonpure anchors, the forced graph has at most 42 edges by Mantel, whereas 44 outsiders remain after the singleton traces. At least two traces must then have size at least three and Σb(S)≥116.

## Anticomplete residuals from independent anchors

For any independent set J of r anchors in a common neighborhood, its ordinary neighborhood has size at most 1+Σ_{s∈J}(d(s)−1), since all the anchors share the center. Therefore at least 70−Σ_{s∈J}d(s) vertices lie outside J and its ordinary neighborhood. If this is at least R(3,14−r), with that threshold at most 66, the established comparison gives an ambient-free (14−r)-set in the residual. It is anticomplete to J, giving a contradiction.

In particular every such J in a bad order-71 graph satisfies

    Σ_{s∈J} d(s) ≥ 71−R(3,14−r).

This implies that a pure center has at most three degree-at-most-seven anchors, and any three anchors have degree sum at least 21. Use R(3,10)≤41 for the first assertion and R(3,11)≤50 for the second. [Angeltveit, R(3,10)≤41](https://arxiv.org/abs/2401.00392) · [Goedgebeur–Radziszowski, R(3,11)≤50](https://arxiv.org/abs/1210.5826).

The degree-five stratum restrictions, dominant pure-center counts, and trace constraints above do not exclude every mixture of heavy pure vertices and active core vertices. In particular a single heavy pure center need not generate enough further full pure centers by these arguments, and the bare trace bounds do not cover arbitrary nonpure anchors.
