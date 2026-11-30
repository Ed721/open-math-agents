# Independent anchors and protected residual edges

Let I be an ordinary independent set of size a in a K4-free graph G. An edge is bare when it lies in no triangle of G. Put R = V(G) minus I and all bare neighbors of I. For x in R let M(x)=N_G(x)∩I. Let P have vertex set R and consist of all ambient bare edges inside R and all ordinary edges xy inside R with M(x)∩M(y) nonempty. Write Q for the ordinary complement of P on R.

A set X⊆R extends I to a free set precisely when X is P-independent and has no ambient triangle. A triangle using I has exactly one anchor, and its other two vertices make precisely the nonbare protected edge described above. A triangle wholly inside a P-independent X has three pairwise disjoint masks. Conversely an all-protected ambient triangle necessarily has three pairwise intersecting masks with empty triple intersection: all its edges are nonbare, and a common anchor would create a K4. In particular each vertex of an all-protected triangle has at least two mask labels.

## Direct comparator cases

Suppose that on X⊆R the masks are nonempty and contained in a common two-element label set. Then P[X] is triangle-free and meets every ambient triangle of X. Indeed an all-protected triangle needs three distinct labels witnessing its edges; an unhit triangle needs three disjoint masks. Thus X supplies H(|X|) free vertices compatible with I. More generally the same is true when every three pairwise intersecting masks have a shared label and there are no three pairwise disjoint masks.

If every mask in R is a singleton and I is a maximum ordinary independent set, each equal-label group is a clique of size at most two: any nonadjacent pair in it could replace its single anchor, increasing the ordinary independence number. Hence the nonbare protected edges form a matching. Suppose G[R] has a good edge coloring and each triangle-edge-connected component includes at most one protected nonbare edge contained in an internal triangle. Choose the red/blue orientation independently in each component so this edge is red. Keep red edges and every protected edge in no internal triangle. The result is a triangle-free comparator on R containing P and meeting every internal triangle. More generally, delete a vertex cover of the surplus protected edges until this single prescribed edge per component condition holds. Provided the remaining order reaches the threshold, the restriction gives the same augmentation.

## Sharp structure with a free triple forbidden

Assume no free triple extends I, as required by a hypothetical cap beta≤13 and a=11. Every Q-triangle is then an ambient G-triangle with pairwise disjoint I masks. Consequently Q is K4-free.

If T is a Q-triangle, any exterior x in R has at most one Q-neighbor in T. If it had exactly two, joining them with x in Q forces those two incident pairs into G, whereas the third pair is protected and also in G, creating a K4. If it had three, the same conclusion follows using all the Q-triangles through x. Hence x has exactly two protected edges into T, and its third pair into T is a G-nonedge by K4-freeness. There cannot be two vertices x,y missing the same T vertex z. They are common neighbors of the opposite edge of T, hence nonadjacent in G; then x,y,z is a Q-triangle containing G-nonedges, impossible. Therefore |R|≤6 whenever Q has a triangle.

For |R|≥7, Q is triangle-free with ordinary independence at most three since P is K4-free. Thus |R|≤8 by R(3,4)=9, and degrees in Q are at most three. Every vertex has degree at least |R|−4≥3 in P. Since ordinary independence in P is at most two, every P vertex is in a P-triangle, so every mask has at least two labels. In particular a singleton or empty mask in R with |R|≥7 forces the desired augmentation.

If |R|=6 and Q is triangle-free, R(3,3)=6 implies a P-triangle and hence at least three masks of size at least two. If Q has a triangle T, its three exterior vertices have two protected neighbors each in T. These pairs are nonbare, because the exterior vertex and its two neighbors form a triangle. Thus the exterior vertex's mask meets the two disjoint masks of its two T-neighbors and has size at least two. In either case at least three double-or-higher masks are needed to obstruct a triple.

When |R|=8, the three possibilities for Q can be enumerated independently with nauty geng -tq 8 and an independence test. The accompanying tight8.py also checks that every edge of P is in a P-triangle and therefore nonbare. Every such edge must have an I-root witnessing it. A root's neighborhood in R induces a triangle-free graph of ordinary independence at most two, and therefore has at most five vertices. The set-cover dynamic program takes every triangle-free subset of P of size at most five as a possible mask for that root. Covering all P edges requires at least 18 I–R incidences and four different nonempty root neighborhoods. The three individual minima are (20,5), (18,4), and (18,4); the two coordinates are minimized independently.

## Global bare-degree consequences at order 67

Assume beta(G)≤13 and a=|I| is 11,12, or 13. Set q=13−a. Let U be the outside vertices with a bare neighbor in I, so |U|=67−a−|R|. Free-extension cap q implies ordinary independence in G[R] at most q. Thus |R|≤8,3,0 respectively. For each i, let its private bare group contain the vertices whose only bare neighbor in I is i. Each such group is ordinarily independent, since the edge to i is bare. It can join I minus i as an ambient-free set, so its size is at most q+1. Counting incidences with weight at least two on nonprivate vertices gives

    D_b(I) = sum of bare degrees of the anchors
           ≥ 2|U| − a(q+1).

The resulting bare-degree minima for a=11,12,13 are 63,80,95. In a minimal edge-Folkman core each active vertex has at least eight nonbare neighbors, hence at most five bare neighbors under the ambient degree cap 13. Every bare neighborhood is ordinarily independent. If a=alpha(G), comparing upper and lower incidence bounds forces at least 2,3,4 off-core vertices in I for a=11,12,13 respectively. In particular a maximum 11-set with exactly two off-core vertices has D_b(I)≤67, so the private group bound gives |R|≥6 and the preceding sparse-mask restrictions apply. Any ordinary 11-set wholly supported by a core is already excluded.

The argument does not prove augmentation from every ordinary nine- or ten-set. Nor does the eight-vertex rooted census itself contradict the general degree budget.
