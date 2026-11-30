# Tree-label surgery on a Ramsey extremum

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Write M(k) for the largest order of a triangle-free graph of independence number at most k. Let H be a graph attaining M(k), let T be an independent set of d vertices, and put W=H−T. A prospective counterexample replaces T by a K₄-free graph Q on d+1 roots. Identify T with the edges of a tree on the roots, and use the former neighborhoods in W to assign spokes. All vertices of W and their adjacencies are kept. Write β(G) for the largest size of a set inducing no triangle and containing no ambient bare edge.

## Independent deletion and common-neighbor tests

Extremality forces α(H−T)=k for every independent T. If no maximum independent set avoids T, adding one vertex with neighborhood T gives a triangle-free graph on M(k)+1 vertices with independence number at most k. The same argument shows that every vertex lies in a maximum independent set: attach one new vertex to its whole neighborhood. More generally, if the union of the neighborhoods of a set S is independent, attach the new vertex to that union. A maximum independent set avoiding it must contain all of S, since any missing member could be added.

In particular every new root in the surgery must have a bare spoke into every independent k-set I of W. Otherwise I together with the root is free, since I has no internal edges and the added root's incident edges to I are all nonbare. Let ℓ(p)=|N_H(p)∩T|. Every open neighborhood in a K₄-free graph is free, so β≤k implies degree at most k. For each I, the required new bare spokes are subject to the counting bound

  d+1 ≤ Σ_{p∈I} min(k−d_H(p)+ℓ(p), α(Q)).

The second entry of the minimum applies because bare spokes from one p cannot lead to adjacent roots. In a k-regular H, a maximum independent set W that sees each old label exactly once rules out every rerouting, since the right-hand side is at most d. This is a conditional obstruction. Extremality alone here gives no proof that such an I exists for arbitrary T.

## Literal duplication cannot preserve the spokes

One may take H edge-maximal triangle-free. Every pair of distinct labels then has a common outside neighbor, since T is independent. They have nonempty neighborhoods. An adjacent pair of Q roots necessarily has at least one incident label each. Duplicating both label neighborhoods gives a shared outside neighbor whether the two chosen labels are equal or distinct. The two resulting spokes are in a triangle and cannot both be bare.

Independently of saturation, for any exterior p the set of labels adjacent to p is a forest inside the labeling tree. If that forest has ℓ(p) edges and c(p) nonempty components, literal duplication gives exactly ℓ(p)+c(p) distinct spokes. The new degree at p is d_H(p)+c(p). Thus every p touching a label needs old slack k−d_H(p)≥c(p). In a k-regular H this rules out duplication even if spoke triangles are permitted.

## Restrictions on a split-label replacement

Suppose every label neighborhood is partitioned between the two endpoints of its tree edge, and all resulting spokes are bare. Suppose H is saturated, and say s labels are split between two nonempty sides. Any two roots receiving a whole unsplit label cannot be adjacent, since their assigned neighborhoods intersect. A root with empty attachments already gives β≥k+1. Thus all roots outside that independent class belong to the union of the split-label endpoints. They are a triangle transversal of the entire surgery, of size at most 2s, since cross triangles are excluded by bare attachments. The established exact result for triangle transversals of size at most eleven rules out s≤5. If s=6, every split endpoint must be distinct and must receive no whole unsplit label. In particular the split edges form a matching of size six. Any extra tree edge between two of those twelve endpoints would have to assign an unsplit label to one of them, so they form an induced matching in the labeling tree.

With only one split label there is also a direct argument. Any triangle in Q would use both split roots and one whole-label root. But that root's whole label neighborhood intersects the union of the two split halves, precluding simultaneous adjacency to both.

## A star obstruction from α-critical edges

Take instead H edge-minimal subject to α(H)≤k, so deleting any edge increases the independence number. Suppose T⊆N_H(p) for some exterior vertex p and the labeling tree is a star. For a label t, an independent (k+1)-set in H−pt contains p and t. Removing t leaves an independent k-set I in W, since all other labels are adjacent to p. Moreover I avoids N_H(t)−{p}.

Each star leaf only receives spokes from its own label neighborhood. To block I it must take p as a bare neighbor. This applies to every leaf, so all leaves are mutually nonadjacent in Q. Thus Q is triangle-free. Even if other cross spokes form triangles, the partition W,Q into two triangle-free parts gives a good coloring by coloring internal edges one color and crossing edges the other. Its monochromatic subgraph augmented by all bare edges is a triangle-free comparator, and β≥H(M(k)+1)=k+1. This rules out the common-neighbor or sunflower version of the star construction without needing saturation of H.

More generally, for any neighbor p of t moved away from that label's leaf, every independent (k+1)-set J in H−pt gives a useful witness. Replace all original labels in J by their corresponding leaves. Every leaf of this substituted set has no cross edge to its exterior part. Thus β≥k+1 whenever the selected leaves contain no triangle or bare edge. In particular, if Q has no bare internal edges then any such J with at most two labels forbids moving that incidence. A potential construction must hit all such witness patterns of size at least three by genuine triangles among their leaves.

## A profile for genuinely dynamic attachments

For a general bare-spoke rerouting let A_x⊆W be the attachment set of root x. Necessarily every A_x is independent in W, and A_x∩A_y=∅ for xy∈E(Q). These two conditions ensure there are no cross triangles. For each independent I⊆W, let U(I)={x:A_x∩I=∅}. Then the exact condition for the constructed graph to have β≤k is

  |I| + β_Q(Q[U(I)]) ≤ k for all independent I⊆W,

where β_Q keeps bare status relative to the whole root graph Q. Necessity follows by taking the union of I with any eligible root set. For sufficiency, a free set has independent exterior part because every exterior edge is bare, and it cannot contain both ends of any spoke because the spokes are bare.

For original labels let K(I)={t:N_H(t)∩I=∅}. The tree Hall criterion sought would prove the stronger bound β_Q(Q[U(I)])≤|K(I)|. In a saturated H, for I=N_H(t) the set K(I) is exactly {t}; if Q has no bare edges this means that at most one root can avoid all these old neighbors. If d_H(t)=k, the actual necessary bound is stronger: no root can avoid them. These tests and the degree bound work before searching over all independent I.

These results exclude the literal construction and some split reroutings, but they leave reroutings that use many split labels and satisfy the near-maximum avoidance profiles open.

## Private halves of exclusive splits

An exterior neighbor of a label t is private to t when it has no neighbors in T−{t}. Suppose the two roots x,y receiving a split label t are exclusive, so both attach only to subsets of N_H(t), and suppose A_x contains only private neighbors. Then A_x∪(T−{t}) is independent. By extremality a maximum independent set J of H avoids that set. If J omits t, it lies in W and extends by x. If J contains t, J−{t} lies in W and has no neighbor in either root's attachment. Thus it extends by both x,y unless xy is a bare edge. In particular, when Q has no bare edges, both shores of any exclusive split must contain neighbors shared with other labels. At the s=6 boundary above, all twelve split roots are exclusive. This also rules out a sunflower of old label neighborhoods with just one shared vertex in each neighborhood.

A second numerical test follows from |W|=M(k)−d. If β(G)≤k, each |A_x| must be at least M(k)−M(k−1)−d. Otherwise W−A_x alone has order greater than M(k−1), and an independent k-set there extends by x. This bound applies to the originally bare attachments even when other cross spokes are allowed.
