# One high book spine and the graph of residual components

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let (H) be a finite 3-uniform hypergraph with incidence girth at least eight and a distinguished point (s). Every point other than (s) is on at most three triples. The triples through (s) are pages ({s,x_i,y_i}). Their associated pairs are pairwise disjoint by linearity. Delete the page triples and (s), and let the remaining ordinary triple components include isolated boundary points. Each component has a proper two-coloring by Choi–Kwon–Park's subcubic property-B theorem, using a minimal subsystem and Seymour, or a cubic completion. The same assumptions hold for the triangle-edge hypergraph of a (K_4)-free simple graph with one high triangle-codegree edge. [Choi–Kwon–Park, Corollary 6.2](https://arxiv.org/html/2609.33902v1#S6)

## Arbitrarily many pages under a component-quotient condition

Form a multigraph (P) on the ordinary components. Each page joins the components containing (x_i,y_i), allowing a loop. Fix one good coloring of each ordinary component. A Boolean variable at that component independently chooses whether to flip all its colors. Fix (s) red. Each page forbids exactly one joint assignment of its two flip variables if they differ. If it is a loop, the clause is a unit or tautology. Thus the flip extension is precisely a signed 2-CNF formula supported on (P), with one clause per edge.

The following graph condition is sharp for this flip argument.

**Quotient theorem.** Every such formula on (P) is satisfiable if and only if each connected component of (P), after deleting pendant trees, is edgeless, a single cycle, or a subdivision of three parallel edges joining two distinct vertices. A loop counts as a cycle, as do two parallel edges.

For sufficiency, pendant edges impose no restriction on the remaining variables, as each pendant variable can be assigned to satisfy its own clause. At an internal degree-two variable on a path, if the two clauses contain the same literal on that variable, set it to satisfy both and drop the clauses. If their literals have opposite signs, ordinary resolution eliminates this variable and replaces the clauses with one on the two neighbors. Consequently a cycle reduces to at most one unit clause, and a three-path subdivision reduces to at most three clauses on two variables. Each of those clauses excludes at most one of the four endpoint assignments, so there is a satisfying assignment.

For necessity, endpoint clauses lift to subdivisions: an endpoint clause (Llor R) on a path is equivalent after existentially quantifying the internal variables to the path of clauses (Llor z_1,
eg z_1lor z_2,ldots,
eg z_tlor R). This includes a unit by taking the endpoint literals identical on a closed path. Two cycles meeting in no vertices or one vertex support unsatisfiability. In the disjoint case use a connecting path internally disjoint from both cycles, each cycle forcing its attachment variable and the connecting path forbidding that pair of forced values. In the shared-vertex case the cycles force opposite values at it. Four parallel paths can exclude all four endpoint assignments. Also a (K_4) subdivision supports an unsatisfiable formula. On (K_4) label the vertices (0,1,2,3). Forbid (00) at (01,02), (10) at (03), (11) at (12), and (01) at (13,23) in the indicated endpoint order. If variable 0 is zero, variables 1 and 2 are both one. If it is one, variable 3 is one and again variables 1 and 2 are both one. Either case violates the (12) clause. Extra edges do not restore satisfiability.

These obstructions exhaust the topological possibilities needed here. If two cyclic blocks occur, take a cycle from each and then a shortest connecting path if necessary. Distinct blocks share at most one vertex, giving the first obstruction. If exactly one cyclic block occurs, a block with more cycles than a single cycle contains a theta, obtained by adding an ear between two distinct vertices of a cycle. In a 2-connected block properly larger than that theta there is a further ear with distinct endpoints on the theta, either an edge between existing vertices or a path through an outside component with at least two attachments. If both endpoints are theta branch vertices, there are four parallel paths. If the endpoints lie on one theta path and are not both branch vertices, the new cycle meets the cycle formed by the other two theta paths in at most one vertex. In the remaining case the endpoints are interior to different theta paths, and those two paths, the third theta path, and the new ear form a subdivision of (K_4). This proves the characterization, including parallel edges. Loops are already individual cyclic blocks.

In particular the book is colorable for arbitrarily large page count if its quotient has the stated structure. This includes an arbitrarily long cyclic quotient or an arbitrarily long theta. All its pages can belong to one component after deleting (s) but retaining page pair links. The obstruction patterns in the quotient characterize failure for arbitrary fixed component colorings. They do not prove that the original hypergraph is uncolorable, since it may be possible to change a local coloring without just flipping it.

## A necessary degree budget and local composition

In a minimal non-2-colorable subsystem with (r) retained pages, every nonspine point has degree at least two. If (n) points and (m) triples are retained, Seymour's theorem gives (mge n). Counting incidences yields
[
sum_{x
e s}(3-d_H(x))=r-3-3(m-n)le r-3.
]
Thus at least (r+3) of the (2r) page variables must have degree three in the minimal subsystem, or degree two after removing the page triples. This gives all-page colorability whenever every subset of (rge4) pages supplies (r-2) distinct boundary variables of residual degree at most one in the original system. In particular it suffices that every page supplies a low-degree endpoint. A bad subsystem at (r=4) must have (m=n) and exactly one degree-two nonspine variable. At (r=5) it must have (m=n) and exactly two such variables. [Seymour, On the two-colouring of hypergraphs](https://doi.org/10.1093/qmath/25.1.303)

The quotient condition composes with terminal extension. One can select a set of ordinary components, assign each page incident to this set to an incident selected component, and prescribe blue on the chosen page endpoint there. The prescription extends if a component receives one endpoint, two endpoints of degrees at most one and two, or three endpoints all of degree at most one, by the preexisting terminal extension theorem. Every remaining page has both endpoints in unselected components, so it suffices that their page quotient passes the theorem above. As a local necessity, a critical subsystem cannot contain a component incident to just one page, a component with just two boundary variables and at least one of degree at most one, or a component with just three boundary variables all of degree at most one. Remove the component and its incident pages, color the proper subsystem with spine red, and then prescribe enough blue endpoints in that component to restore all removed pages. [Terminal extension proof](ed151-terminal-audit.md)

These arguments leave open arbitrary quotients with flexible component colorings and, in particular, a single ordinary component containing the boundary of an arbitrary book.

## Critical quotient congruence and small books

The quotient of a minimal bad subsystem is connected. Otherwise one can independently color each connected group of ordinary components and pages as a proper subsystem with (s) red. Every quotient vertex has degree at least two, since a component with just one incident page is reducible by a global flip. Degree counts page ports, so a loop contributes two.

In ordinary component (j), let (b_j) be the number of ports, (n_j) the number of variables, (m_j) the number of ordinary triples, and (delta_j=sum_{xin j}(3-d_H(x))), with degrees taken in the retained full subsystem including the pages. Ordinary incidence counting gives
[
b_j+delta_j=3(n_j-m_j).
]
Thus (b_jequiv-delta_jpmod3). The minimum local deficiencies at quotient degrees (2,3,4) are (1,0,2), respectively.

* **At most four pages and loopless quotient.** A minimal failure would have (r=4), total deficiency one and a connected loopless quotient. Two vertices would both have degree four, which needs at least four deficiency units. Three vertices require degree multiset (2,3,3), since (2,2,4) needs four units. The quotient with degrees (2,3,3) is a theta. Four vertices would all have degree two, forming a cycle. Each possible case is excluded.
* **At most five pages and simple quotient.** It is enough to consider (r=5). Minimum quotient degree two implies at most five vertices, and simplicity implies at least four. Five vertices form a cycle. Four vertices with five edges form the diamond, a theta.
* **At most six pages and simple (K_4)-free quotient.** At (r=6) the total deficiency is either zero or three. The only four-vertex simple quotient would be (K_4), while a six-vertex quotient would be a cycle. At five vertices the degree sequence is (4,2,2,2,2) or (3,3,2,2,2). The first requires six deficiency units. The second must be a theta: a figure-eight would need a vertex of degree four, and a barbell needs two vertex-disjoint cycles of length at least three.

The quotient conditions stated for the input pass to the minimal subsystem. Taking fewer ordinary triples can split a component but cannot merge components. Thus no loop or repeated component pair is created from a loopless or simple quotient, respectively. A clique in the new quotient projects to distinct old vertices if the old quotient has no loops, so the (K_4)-free condition also passes.

## Quotient girth and the limiting case

Let the page quotient have girth at least (g), and count every page as one edge. Any of the four flip obstructions has at least (2g) edges. Two cycles with at most one common vertex account for (2g) directly. The sum of the six pair-cycle lengths in a four-path subdivision is three times its number of edges, so it is at least (6g). The sum of the lengths of the four lifted triangles of a (K_4) subdivision is twice its number of edges, so it is at least (4g). Consequently a page count less than (2g) suffices for coloring. In particular at most seven pages suffice when the quotient is simple and triangle-free.

At exactly (2g) pages, a minimal bad subsystem would have to use all the pages and be a balanced (K_4) subdivision in the quotient. Indeed, two vertex-disjoint cycles would need a further connecting path. A figure-eight or a four-path subdivision on exactly (2g) edges has all quotient degrees two or four, so its component deficiencies sum to at least (2g), contrary to the budget (r-3). Only the (K_4) subdivision remains. All four lifted triangles must then have length (g), forcing equal lengths for opposite pairs of subdivided edges.

This conclusion refers to the quotient of the minimal subsystem. Girth cannot decrease as ordinary components split. Any cycle in the new quotient projects to a closed trail of distinct old page edges, which contains a cycle no longer than that trail.
