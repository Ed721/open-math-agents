# Degree-nine colorability audit

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

This note concerns ordinary red–blue edge colorability of a K₄-free graph of nonbare maximum degree at most nine. Removing bare edges leaves all triangles, so it is enough to consider a hypothetical edge-minimal noncolorable graph F of maximum degree nine. Every active vertex has degree eight or nine by the degree-seven link extension. Every edge belongs to at least two triangles by edge minimality. At each vertex the triangle-free open link is marked, meaning some precoloring of link edges does not extend to the spokes. The marked link catalogue has 7 entries at order eight and 61 at nine.

## An exact rank-wedge discharge

Let e and t be the numbers of edges and triangles of F, and let each edge's rank be its triangle count. Let L(v) be the open link, and let the rank pairs of its edges be degrees of the two positions in that link. Assign the following integer weights to unordered rank pairs.

| Pair | Weight |
|---|---:|
| 23 | −5 |
| 33 | −10 |
| 34 and 35 | 5 |
| 44 | −10 |
| Other supported pairs | 0 |

For each marked link L the sum of these weights over its edges is at least 62e(L)−108|L|. The only tight links are the cubic eight-link GCrb followed by backtick then o and the sixteen-edge nine-link H?rF followed by backtick then zo. The minimum positive excess above the bound is 24. Also every possible triangle of F has nonpositive total wedge weight. This is verified by filtering rank triples by which pairs occur in the marked links. In particular both 333 and 444 have weight −30. The short verifier checks these statements directly without a linear programming dependency.

Summing the vertex and triangle inequalities gives

    36e − 31t ≥ 4 N_loose + 5 (T_333 + T_444),

where N_loose counts vertices whose links are not tight. Any minimal core has either a loose link or one of the two constant-rank triangles. Otherwise all edge ranks are three and four because the tight links use only those ranks, and coloring by rank is good. Therefore 31t≤36e−4. This upper bound does not contradict Seymour's t≥e.

## Relation to the local profile linear program

Normalize vertex type masses by the vertex count. For each degree and incident-rank pair, equate the total link wedge supply with the sum of triangle wedge demands. A triangle type records its three ranks and the endpoint degrees, and is retained only if every wedge is supported and the sum of the two ranks at each vertex is at most that vertex's degree. The last condition holds because for a triangle uvw, the common neighbors of uv and uw are disjoint in a K₄-free graph.

Using exact rational primal and dual simplex, the maximum average local surplus 2e(L)−3|L| is 30/7. An optimizer consists of 6/7 of the sixteen-edge nine-link and 1/7 of the cubic eight-link. The triangle supplies are 12/7 triangles of ranks 334 per vertex (with degree-eight apex) and 24/7 triangles of ranks 344 per vertex (all degree nine). This is a feasible relaxed profile and is colorable by rank, so feasibility does not certify any noncolorable host. The alternative objective 31(2e(L)−3|L|)−15|L| gave optimum zero and the integral dual weights above. The scripts check both primal and dual arithmetic exactly.

## Square minimal incidence forces an odd local cycle system

Now assume t=e. More generally than for the unit incidence matrix, every real square matrix with positive entries exactly on the triangle-versus-edge incidences must be nonsingular. Any nonzero kernel vector gives a partial coloring by sign. Every triangle touching a nonzero entry has both signs, and the zero-only triangles are colorable by edge minimality. Combining the assigned signs with such a coloring contradicts minimality. If there were two determinant terms with opposite signs, emphasizing the entries of either of their perfect matchings would give positive matrices with opposite determinant signs. Interpolation would give a singular matrix, impossible.

Fix any perfect matching of the incidence graph. Contract each matched triangle row to its edge-column. In the resulting digraph D on E(F), an edge points to the two other edges of its assigned triangle. An even directed cycle would exchange the matching along that cycle and reverse the permutation sign. Thus D has no even directed cycle.

For every vertex v of F, restrict D to its incident spokes. Each such spoke has exactly one outgoing arc in this restriction, because its assigned triangle contains exactly one other edge through v. A 2-cycle is impossible since the two spokes would have to be assigned the same triangle. Directed cycles correspond to cycles of the link, which is triangle-free. Every restriction has exactly one directed cycle C_v of length ℓ_v in {5,7,9}. A directed functional graph has at least one cycle, and two cycles would need at least ten spokes.

Let Q be the graph on the original vertices with uv an edge precisely when uv lies on both C_u and C_v. Then Q is bipartite. Otherwise a shortest odd Q-cycle is induced. Follow the directed C_v paths between consecutive shared edges along it, once in each orientation around this Q-cycle. These give two simple directed cycles in D because distinct spoke cycles can intersect only in the edge between their centers, and the Q-cycle is induced. The lengths of the two routes sum to the sum of the ℓ_v over the odd cycle, which is odd. One route is therefore even.

Let q=e(Q) and L=Σℓ_v. Counting shared cycle vertices gives q≥L−e. There is also q≤L/3. To see this, if a doubly cyclic edge uv is assigned to uvw, then its two successors uw and vw are cyclic at u and v respectively. If both were also cyclic at w, then uvw would form a Q-triangle. Charge uv to one of these singly cyclic successors. Each singly cyclic edge can be charged only once since it has a unique predecessor in its one cycle. There are L−2q singly cyclic edges, giving the stated bound.

Hence every perfect matching in a square obstruction satisfies

    n/2 ≤ L−e ≤ q ≤ L/3,
    L ≤ 3e/2,
    2 N_7 + 4 N_9 ≤ 3e/2 − 5n,

where N_7 and N_9 are numbers of local cycles of those lengths in the chosen matching. These are nonlinear restrictions on the square case. The marked-link catalogue does not force longer local cycles by girth alone, since every marked link contains a 5-cycle.

## Strict Hall and a witness for each nonconformal local 4-cycle

For strict Hall one may take any minimally noncolorable subsystem H of triangle clauses, even in a rectangular incidence problem. It still uses every graph edge by graph-edge minimality. The same kernel argument proves that every positive realization of its incidence support has full column rank: the rows untouched by a nonzero sign vector form a proper row subsystem and have a good coloring.

For any proper nonempty column subset S, Hall's inequality is strict. If N(S) had size |S|, then the incidence matrix would be block triangular with a square diagonal block on S and N(S). The latter is universally invertible because its columns have zero entries outside that row block. The lower block consists of complete triangle clauses avoiding S. It must itself be universally full-column-rank: any lower kernel can be extended to a full kernel by solving the top block on S. But a good coloring of that proper row subsystem gives a sign vector on its columns and positive row coefficients canceling it, contrary to full column rank. Thus |N(S)|≥|S|+1.

When t=e, the minimal subsystem must be the full set of triangles, since it uses all e columns and therefore has at least e rows. In particular every incidence is contained in a perfect matching, by applying Hall after deleting its row and column.

A 4-cycle in an open link gives four spoke columns and four triangle rows forming an 8-cycle in the bipartite incidence graph. This cycle cannot be conformal, meaning removable with a perfect matching left, since combining either alternate set on the cycle with a complementary matching produces two matchings of opposite sign. Therefore Hall applied after removing the four spokes and four rows finds a nonempty set S of outside columns with

    1 ≤ |N(S)|−|S| < |S ∩ J|,

where J is the set of four rim edges in the local link cycle. Each removed row contains just one outside edge, namely its rim edge, which gives the inequality. Thus this witness set uses at least two rim edges and has Hall surplus at most three. In particular an incidence graph in which every matching of four edges extends to a perfect matching cannot be a square obstruction with a local 4-cycle. At least one such cycle exists by the dense link forced by t≥e; a triangle-free 8-link with ≥12 edges or 9-link with ≥14 edges violates the common-neighbor pair bound for a graph with no 4-cycle.

As another necessary condition, for any vertex cut, form the conflict graph with crossing F-edges as vertices and with two edges adjacent when they occur in one triangle. Every component must be nonbipartite. A two-coloring of one bipartite component is a good partial coloring because each triangle contains zero or two crossing edges and co-occurring crossing edges lie in the same component. This condition applies whether incidence is square or rectangular.

## Replay and limits

```sh
python3 verify_dual.py
python3 profile.py
python3 ratio.py
```

The marked graph6 input files are from the nauty 2.8.8 enumeration and the existing marked-link verifier in the degree-nine audit. The checks above ran on the original test machine. The unrestricted independent-leaf star extension also ran using the previous palette machinery and all surviving gluing classes, but left every positive-surplus link: for each position some opposite profile can have an empty palette after deleting the leaf's root. No full maximum-degree-nine edge-colorability theorem follows from these necessary constraints.
