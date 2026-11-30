# Critical triangle blocks with bare edges

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free with β(G)≤13. Let its triangle support (vertices in at least one triangle) partition into t≥1 disjoint blocks such that each triangle lies in a block, and the graph on each block is vertex-minimal for failure to admit an edge two-coloring with no monochromatic triangle. There are r remaining vertices, called outside vertices. Edges crossing blocks and all edges incident to outside vertices are necessarily bare. Bare edges within blocks are allowed. By the primary edge Folkman lower bound, each block has order at least 21. At n≤73 this gives t≤3. [Bikov–Nenov](https://ajc.maths.uq.edu.au/pdf/77/ajc_v77_p035.pdf)

The same statements hold if blocks are the vertex-disjoint supports of edge-minimal noncolorable triangle systems, with no other ambient triangles. For the proof, the block hypotheses only give a spanning minimal core of minimum degree eight and the existence of a coloring on deleting any block vertex.

## Arbitrary bare edges

Write w(v)=d_G(v)+b_G(v), where b is the ambient bare degree. Each ambient neighborhood is free, so d_G(v)≤13. Every block vertex has at least eight nonbare core neighbors (the minimal-core link bound) and thus w≤18. Outside vertices have w=2b≤26.

Greedily choose one deletion vertex per block, maximizing w among vertices nonadjacent to those already chosen. Each earlier choice forbids at most five vertices of another block because at least eight of its neighbors lie in its own block. Thus there are at least eleven choices per block and at least ten unchosen, unblocked witnesses in that block with w no larger than the chosen value. The deletion set A is independent. Color the surviving blocks and put every surviving bare edge into both comparison graphs R and B. Both are triangle-free. Each independent set in either is ambient free.

Let m=n−t, s9=f(8)−f(9), s13=f(12)−f(13) for the discrete Shearer f in README.md. The average of the two independence lower bounds is at least the sum over surviving vertices of F((d_R+d_B)/2), with F the convex interpolation of f. At a block vertex use baseline f(9) and credit at least s9 times its degree deficit from 9. At an outside vertex use f(13) and slope s13. Original and deletion-induced deficits can be added.

Each selected vertex a removes w(a) weighted incidences at surviving vertices, at least eight of which land inside its block. Thus its deletion earns at least [8s9+(w(a)−8)s13]/2. The remaining within-block witnesses have original total weighted degree deficit at least 10(18−w(a)), worth at least 10(18−w(a))s9/2. Summing yields
```
β(G) ≥ (m−r)f(9)+r f(13)+t(8s9+10s13)/2+s13 D,
D=Σ(outside x)(13−b(x)).
```
For r=0, all incidences instead earn slope s9 and the witness slack pays for raising each selected weight to 18. This also yields the global residual weighted degree cap 18m−18t and can be rounded by choosing the smaller comparator.

The formulas give β≥14 for all-active graphs with one or two blocks at orders 67–73, and with three blocks at 68–73. For one block, the arbitrary-bare bound permits up to 1,6,11,16,21,26,32 outside vertices at respective orders 67–73.

## Bipartite bare skeleton

Take a bipartition of the full ambient bare graph. On each side i let r_i be the outside count, q_i the block-vertex count, and j_i=13−r_i. All r_i outside vertices can accompany any induced triangle-free subset of the q_i block vertices on their side, so j_i≥0 and the pure triangle constraint on the latter set has maximum j_i. Its maximum degree is at most j_i since vertex links are triangle-free. Two successive greedy independent sets give the elementary bound q_i≤j_i(j_i+1)/2 even without any critical-block hypothesis. Consequently any graph with bipartite bare skeleton and r≥17 has n≤62 when β≤13.

For the additional critical-block hypothesis, delete a vertex from each of the c_i blocks wholly on side i. The remaining graph on those q_i−c_i vertices admits a good edge-coloring and is bare-free relative to the ambient constraints. Each color comparator has independence at most j_i. Its smaller edge class has mean degree at most j_i/2, so q_i−c_i≤floor(j_i/F(j_i/2)). The resulting side capacities already exclude all r≥14 at orders 67–73 for t≤3.

For sharper accounting, let X_i be bare edges from outside vertices on side 1−i to block vertices on side i. The degree sum of the side-i graph before deleting c_i vertices is at most 13q_i−X_i, by the ambient degree cap. This gives an additional necessary inequality
```
(q_i−c_i) F((13q_i−X_i)/(2(q_i−c_i))) ≤ j_i
```
whenever q_i−c_i>0. Let X_i^max be the largest integer satisfying this inequality, up to 13r_(1−i) and 13q_i. Among the total outside deficit D, the vertices on side 1−i contribute at least max(0,j_i r_(1−i)−X_i^max), since each such vertex has at most r_i bare neighbors among the opposite outside vertices. Apply the arbitrary-bare bound above with the sum of these two lower bounds for D.

Exact rational enumeration in extenders.py uses c_0+c_1≤t and 21c_i≤q_i. It leaves the following outside counts.
```
n   t=1     t=2     t=3
67  2..11   1..13   0..4
68  7..10   4..11   1..5
69  none    9..10   none
70–73       none for every t
```
These are residual possibilities of the inequalities. The 66-vertex M(13) witness guarantees H(n)≤13 through order 66. For n≥74 with bipartite bare skeleton, use the unconditional r≤16 consequence just proved. Delete any vertex per block, using t≤n/21 and ignoring all deletion credits. The two color classes already give β≥(20n/21−16)f(9)+16f(13)>13. Thus the table leaves no gaps above order 73 for bipartite bare skeleton. For n≥74 and r=0 the same argument with r=0 applies even to an arbitrary bare skeleton.
