# Terminal extension for subcubic 3-uniform hypergraphs

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let H be a finite 3-uniform hypergraph of incidence girth at least eight and maximum vertex degree at most three. Choi–Kwon–Park Corollary 6.2 proves that every triangle-free 3-configuration has a blocking set. Here triangle-free means incidence girth at least eight. Their statement applies to subcubic H via cubic completion. First balance the incidence bipartition with isolates and pair missing stubs across the two sides. For each stub pair use a fresh cubic bipartite graph of girth eight with one edge removed, connecting one endpoint to each opposite-side stub. Every new cycle entering such a gadget must traverse an internal path of length at least seven and both attachment edges. A concrete gadget is the incidence graph of the triangles of KG(7,2), with its triangle edges as variables. It is cubic because each graph edge is in three graph triangles, and its incidence girth is at least eight by K4-freeness. Each original constraint node was already cubic, so the original 3-edges are unaltered. [Primary theorem](https://arxiv.org/html/2609.33902v1#S6)

## Audited Fano substitution

Suppose three degree-at-most-one terminals are pairwise in no common edge. If an assignment fails to extend, its complement also fails.

For a forbidden uniform assignment, substitute a copy of H along each Fano line, identifying its three terminals with the three line vertices. Each outer vertex has at most three incidences and the gadget interiors are disjoint. A coloring of the whole would split every Fano line.

For a forbidden mixed assignment, fix a Fano line L and keep it as an ordinary hyperedge. Substitute H along the six other lines, taking the terminal whose forbidden bit differs from the two others to the unique intersection with L. In any coloring of the whole, flip the bits at the three vertices of L. This keeps L nonmonochromatic. On every other line a monochromatic assignment after the flip would have been the forbidden mixed pattern, up to complement, before the flip. This would again split every Fano line.

The Fano plane is not 2-colorable. For a short proof, a coloring must have a color class of size at least four. If this class is line-free it is exactly the complement of some line, and the other class contains that line. Indeed three noncollinear points are independent over F2 in the plane's vector representation. A fourth nonzero vector avoiding all three pair sums must be their total sum; the complement comprises their pair sums and is a line. Five points necessarily contain a line.

The substituted hypergraph is 3-uniform and subcubic. A cycle within a single block has length at least eight. A simple cycle traversing several blocks must make at least three terminal-to-terminal transitions, because any two different outer Fano blocks share at most one vertex. Every substituted transition has length at least four, and the one ordinary edge, when present, contributes at most one transition of length two. Thus all crossing cycles have length at least ten. This contradicts the subcubic property B theorem and proves extension in both cases.

## Stronger two-terminal theorem

Any two marked variables of respective degrees at most one and at most two admit every precoloring. This does not require the terminals to be in different edges.

If a preassigned same-color pair fails, both same-color pairs fail by complement, so any coloring of H forces its terminals different. Arrange five copies in a directed odd cycle, identifying the higher-degree terminal of each copy with the lower-degree terminal of the next. The joint degrees are at most three. All crossing incidence cycles have length at least ten because every traversal of a copy between distinct terminals costs at least two. Thus the result has property B, contradicting the forced odd-cycle inequalities.

If an opposite-color pair fails, every coloring of H forces its two terminals equal. Make a three-armed star with two copies along each arm. The center is the shared lower-degree terminal in the three first copies. In each arm identify the higher-degree terminal of the first copy with the lower-degree terminal of the second. The ends of the arms are the higher-degree terminals of the second copies. Add an ordinary 3-edge consisting of those three ends. All degrees are at most three, including the center and the arm ends. A crossing cycle uses the ordinary hyperedge and four gadget traversals, hence has length at least ten. The copied equalities force all three arm ends equal, contradicting property B.

## Three low-degree terminals with shared edges

Every legal precoloring of at most three degree-at-most-one variables extends, where legality only forbids a monochromatic edge consisting entirely of marked variables.

The pair theorem handles fewer than three marks. For three marks that are pairwise in no common edge use Fano substitution. If all three share one edge, legality is the only requirement, since they have no other incidences. Otherwise at most one pair p,q shares an edge e={p,q,z}, since marked degrees are at most one. Remove e and its now isolated p,q. If their prescribed colors differ, e is automatically satisfied and a global flip permits the third marked color. If they agree, prescribe the opposite color at z. Now z has degree at most two and the other marked variable has degree at most one, so the strengthened pair theorem extends these assignments and e is satisfied upon restoration.

## Composition with unbounded original degrees

Partition all constraints of a 3-uniform hypergraph into pieces of incidence girth at least eight and maximum local degree three. A boundary variable is shared by at least two pieces. Suppose each piece has at most three boundary variables, all of local degree at most one, or at most two boundary variables with local degrees at most one and two respectively. The original hypergraph has property B exactly when the hypergraph of fully boundary-supported 3-edges has property B. Necessity is restriction. Sufficiency is independent extension of the same boundary coloring in every piece, using the port theorems above. The intersections of pieces can have cycles, and boundary-variable degrees in the original graph can be arbitrarily large. If no piece has a 3-edge wholly in its boundary, the result is unconditional. This applies directly to triangle-edge incidence systems and gives a good graph edge coloring.

## Obstruction to extension for arbitrarily many separated leaves

Ten separated degree-one marks already admit a forbidden precoloring in a subcubic hypergraph of incidence girth at least eight. Start with a simple triangle-free graph of unmarked vertices with edges
```
u-a, a-v, v-c, c-b, b-u, v-e, e-d, d-u, c-f, f-d.
```
For each edge add an individual marked vertex to make a 3-edge, assigning its color respectively
```
0, 1, 0, 0, 1, 0, 1, 1, 1, 0.
```
Every marked variable has degree one and no edge contains two marks. The unmarked graph is subcubic and triangle-free, so replacing edge incidence by 3-edge incidence with one leaf per edge has girth at least eight. Each edge of the unmarked graph forbids its endpoints from both equalling the marked color. On the first cycle u-a-v-c-b-u, c=0 would force b=v=1, then a=0 and u=1, contrary to b-u. Hence c=1. On u-a-v-e-d-u, d=1 would force e=u=0, then v=1 and a=0, contrary to u-a. Hence d=0. Then c-f requires f=0 and f-d requires f=1. No extension exists. The four- to nine-separate-terminal range is not settled by this example.
