# Shortcut orientation and cohomological obstructions

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be a K4-free graph, and let F be the spanning graph on its nonbare edges, omitting isolated vertices if convenient. The resulting clique complex X is two-dimensional. An autarky here is a nonempty partial two-coloring of the edges of F such that every triangle containing a colored edge already contains both colors. In an edge-minimal triangle-Ramsey graph, such a partial coloring would extend after taking a good coloring of the graph with the colored edges deleted. In the general comparison problem, deleting red edges from an autarky leaves formerly colored blue edges bare. Every free set of the new graph is free in the old graph: old bare edges remain bare, and every old triangle that was deleted has an intact now-bare blue edge. Thus one may assume no autarky in a triangle-minimal counterexample.

## A shortcut graph for each orientation

Orient the edges of F arbitrarily. A transitive triangle has one edge from its source to its sink, called its shortcut. Let D be the graph of every such edge. Keep the same vertex set in D. The signed simplicial cochain operator B maps a real edge cochain to its oriented sum on each triangle. Orient every triangle face cyclically to make B's row all +1 on a directed cycle, or +1,+1,−1 on a transitive triangle, with −1 at its shortcut. Let A denote the ordinary all-positive triangle-edge incidence matrix. For any 1-cocycle z that vanishes on D, Az=Bz=0. Its positive and negative coordinates give an autarky whenever z is nonzero.

**Necessary condition in any autarky-free core.** For every orientation, edge restriction Z¹(X;R)→R^{E(D)} is injective. In particular, D connects each connected component of F (otherwise a nonzero vertex gradient vanishes on D), and D carries all first homology of X: the inclusion H₁(D;R)→H₁(X;R) is surjective. To see this, a 1-cocycle whose restriction to D is exact can be adjusted by the gradient of a vertex potential agreeing on D; the resulting cochain vanishes on D and must be zero. By duality over R this gives surjectivity on homology. Conversely, connectivity and this homology surjectivity imply injectivity on cocycles. Hence |E(D)|≥|V(F)|−c(F)+b₁(X), with c(F) the number of components of F.

A direct exact case appears when some orientation has each shortcut component admitting a good edge two-coloring. Give a vertex potential distinct values on different components of D. Color each crossing edge by the sign of its potential difference according to its orientation. Any triangle with crossing edges has both signs by the cocycle argument, while triangles inside components can be colored independently. Thus use one color plus all ambient bare edges as a triangle-free comparator. The test imposes no ambient degree or codegree bound.

### Connected shortcut graph can still miss homology

Use at least four K_(2,2,2) blocks in a ring, consecutive blocks sharing a junction vertex and otherwise disjoint, with the two junctions in each block the two vertices a0,a1 of its first part. Triangles are confined to individual blocks. Orient all but one block by the order a0,b0,c0,a1,b1,c1; the shortcut graph inside each is connected. In the remaining block orient by a0,b0,b1,c0,c1,a1. Its only shortcuts are a0c0,a0c1,a1b0,a1b1, so it separates the two junctions. Global D is connected via the long way around the ring. Use the 0/1 vertex gradient on the two parts of D inside the special block and define the cochain zero on every other block. This is a well-defined triangle cocycle, zero on D, with nonzero circulation around the ring. Thus topology identifies an autarky even though the shortcut connectivity test does not.

## Quantitative inequality

Let W be any linear subspace of Z¹(X;R) supported on a set S of edges. Injectivity requires |D∩S|≥dim W for every orientation. Assign vertices independent uniform positions on the unit circle and direct each edge along its shorter arc. Conditional on its shorter-arc length x, which is uniform on [0,1/2], an edge is a shortcut precisely if some common neighbor lies in that arc. For c_e common neighbors,
  P(e∉D) = 2 integral_0^(1/2) (1−x)^c_e dx
           = 2(1−2^(−(c_e+1)))/(c_e+1).
Consequently
  dim W ≤ sum_{e∈S} [1−2(1−2^(−(c_e+1)))/(c_e+1)].
With W=Z¹ and S=E(F), this says rank B is at least the sum of the displayed edgewise nonshortcut probabilities. Unlike raw T≥E, it constrains the rank of actual signed triangle boundaries and applies to every cochain subspace supported on a chosen set of edges.

## Cut formulation and a split-graph certificate

For a fixed cut partition V=A∪B, make an auxiliary graph J whose vertices are crossing edges, and join two if they are the two crossing edges of some triangle. A proper 2-coloring of J gives an autarky on all crossing edges, since each mixed triangle has two crossing edges. Conversely any autarky supported on precisely all crossing edges colors J properly. Equivalently there exists an orientation with every shortcut internal to one side: orient each crossing edge by its proposed color relative to the potential difference across the cut. The two crossing spokes in each triangle then point along a directed path whose endpoints are in the same side, allowing either a directed cycle or an internal shortcut irrespective of the internal edge's direction.

For each v, the edges crossing at v form a fiber of J, with adjacency given by the graph on its opposite-side neighbors. If each fiber is bipartite, split each v into the connected components of its fiber, and attach each crossing edge to its corresponding split endpoints. Fix a bipartition on each fiber component. For an edge e of the split graph, put a bit on e equal to the xor of the local colors given to e by its two ends. Then J is bipartite exactly when these bits sum to zero around every cycle in the split graph. In fact each fiber coloring is determined up to one flip, and endpoint consistency is exactly that xor system.

Thus a crossing forest with bipartite fibers always works. A cut of maximum crossing degree two works as well, as its crossing graph has only paths and even cycles and each cycle surviving the split has a local color change at every vertex. Also J is triangle-free. A J 5-cycle must be inside a single fiber: writing a crossing edge as its endpoint pair, a mixed 5-cycle would have 2 changes in one coordinate and 3 in the other. The latter walk is a triangle; at least two consecutive changes lie in one fixed fiber between the two changes of the other coordinate, exposing all three vertices of a triangle to one common neighbor and giving K4. Thus any cut with bipartite fibers and at most six crossing edges works.

For related terminology, Mottet's cyclic orientation problem imposes D empty, a stronger requirement than the partial orientation condition here: https://fmt25.labri.fr/slides/Mottet.pdf . None of the tests proves that all orientations of a putative core violate its boundary rank or that a shortcut component of arbitrary G is always colorable.
