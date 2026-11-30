# Sharp deletion bounds and fixed-support transfer

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be a smallest-order K4-free counterexample, n its order, and k its maximum free-set size. Every free set of an induced subgraph is ambient free, because any ambient maximal clique contained in that vertex set stays maximal there. Therefore k >= H(n-1). As H increases by at most one, H(n)=k+1 and n=R(3,k+1). Write delta=n-R(3,k). In particular every set of at most delta vertices is avoidable by an ambient-free k-set. Also d(v)<=k for every v, since N(v) is free: it is triangle-free and every edge in it forms a triangle with v.

## Constraint boundary of a free set

For a nonempty free set A of size a, form an outside deletion set from these pieces:

- all vertices joined to A by an ambient bare edge;
- every outside third vertex of a triangle having two vertices in A;
- a vertex cover of the graph of the remaining outside pairs that form a triangle with some vertex of A.

Call the union of these pieces U. No nontrivial maximal clique surviving outside U straddles A and its complement. Thus if n-a-|U|>=R(3,k-a+1), minimality gives an ambient-free set of size k-a+1 on the surviving outside vertices, whose union with A contradicts k. This statement concerns the forbidden sets, and often removes fewer vertices than the ordinary neighborhood of A.

For A={v}, let L_v be the nonisolated part of G[N(v)]. The isolated link vertices are exactly the bare neighbors B_v. The least possible |U| is |B_v|+tau_vertex(L_v)=d(v)-alpha(L_v). Consequently
    d(v)-alpha(L_v) >= delta.
In a K4-free graph the common neighbors of endpoints of an edge are independent. For a nonbare edge from v, they lie in L_v. It follows that every edge has triangle codegree at most k-delta. Using the Choi–Kwon–Park blocking-set theorem on a completion of the triangle incidence system, degree at most three on edge-vertices implies a good edge two-coloring. Hence a smallest counterexample must satisfy
    delta <= k-4.
In a triangle-minimal such counterexample, each nonisolated link component contains an odd cycle, so every triangle-bearing vertex satisfies d(v)>=delta+2, and each extra link component contributes at least two to the required degree. [Choi–Kwon–Park, Corollary 6.2](https://arxiv.org/abs/2609.33902)

A self-contained regular completion for the preceding invocation is as follows. The triangle incidence graph has girth at least eight: two graph triangles cannot share two edges, and three pairwise shared edges in three distinct triangles would be a three-spoke star whose leaves form a triangle, thereby creating K4. To complete a bipartite graph of this girth and degree at most three, first add isolates to balance the bipartition sizes, so missing edge stubs can be paired across the bipartition. For every stub pair u (left), v (right), take a fresh disjoint cubic bipartite gadget of girth at least eight, remove an edge a–b (a left and b right), then add u–b and a–v. The only way a new cycle can traverse the gadget is an internal a–b path of length at least seven plus the two connector edges. No short cycle is created, and the gadget vertices all have degree three. One concrete gadget is the triangle incidence graph of KG(7,2): the graph vertices are the two-subsets of a seven-set, and adjacency is disjointness. It is K4-free, and the common neighbors of an adjacent pair are exactly the three two-subsets of the remaining three points. Every original triangle node already had degree three, so a blocking set in the completion restricts to a valid coloring.

For A={x,y} where xy is nonbare, the pair is free. Let C=N(x) intersect N(y), c=|C|, and let A_x be the nonbare neighbors of x excluding y and C; define A_y similarly. The set U consists of C, the two bare neighborhoods, and covers of the induced links on A_x and A_y. The two exclusive neighborhoods are disjoint, so taking minimum covers gives
    a+|U| = d(x)+d(y)-c-alpha(G[A_x])-alpha(G[A_y]).
This must exceed n-R(3,k-1). Since G is not edge-two-colorable, choose a minimal edge-Ramsey subgraph. Each of its edges is in one of its own triangles and all its vertices have degree at least eight. Choi–Kwon–Park forces one core edge xy to lie in at least four core triangles. In ambient G, c>=4 and both exclusive nonbare neighborhoods have size at least max(0,7-c). Hence
    c+alpha(G[A_x])+alpha(G[A_y]) >= c+2H(max(0,7-c)) >= 7.
For c=4,5,6 this follows respectively from H(3)=2, H(2)=H(1)=1; for c>=7 it is immediate. Thus
    n-R(3,k-1) <= 2k-8.
The minimum core degree input is [Bikov–Nenov, (2.2)](https://arxiv.org/pdf/1904.01937).

## Fixed triangle-bearing support and exact profile reduction

Let S be the set of vertices in triangles and T be the induced graph on its complement. T is triangle-free and every cross edge is bare. Put I_v=N(v) intersect V(T) for each v in S. These sets are independent and I_u and I_v are disjoint whenever uv is an edge of G. Define the rank deficit of a root set Y by
    r(Y)=k-alpha(T minus union_{v in Y} I_v).
For every ambient-free Y inside S, failure gives r(Y)>=|Y|, because Y can be combined with an independent set outside its attachments. This is exactly the condition on the roots of a candidate comparator with T and all attachments unchanged: an internal triangle-free graph F_S works if it uses only root pairs with disjoint attachments and satisfies r(Y)>=|Y| for every F_S-independent Y. Selecting such F_S is a finite test on the profile for fixed |S|, but there is no general proof that every realizable profile passes it.

If Y consists of the three vertices of an ambient triangle, all three pairs are free and their three attachment sets are pairwise disjoint. A residual independent k-set avoiding all their neighborhoods is impossible by extension with any one root. A residual independent (k-1)-set avoiding all their neighborhoods is impossible by extension with any root pair. Thus r(Y)>=2, and Y is a genuine obstruction precisely when T outside the three attachments contains a (k-2)-set. Root sets of size greater than three must still be checked separately. In particular a triangle can be left unhit as a triple if that (k-2)-set is absent.

There is also an on-the-threshold test when deleting one support vertex v leaves a colorable triangle system. Form a triangle-free comparator F on n-1 vertices from a good color class of G-v and keep all surviving original ambient bare edges. Then alpha(F)=k by the Ramsey threshold. Form the graph of eligible link edges of v: retain xy in the link only when some independent k-set in F contains x and y. If there is an independent set P in F containing every bare neighbor of v and meeting every eligible link edge, attach v adjacent exactly to P. The result is triangle-free. Every independent (k+1)-set in it would contain v and an independent k-set in F avoiding P. That k-set is ambient free and compatible with v, a contradiction. Hence in a smallest counterexample no such P can occur for any of these comparator colorings. This is narrower than the usual extension test because ineligible link edges need not be met.

## One-hole comparators and the rooted bottleneck

If deleting one triangle-supported edge xy makes the graph edge-colorable without monochromatic triangles, keep either color plus the original bare edges in a triangle-free comparison F on the full vertex set. Every independent set in F becomes free in G on removing x, because any missing forbidden triangle contained xy. Thus alpha(F)<=k+1. At the threshold n it equals k+1, and every maximum independent set must contain x,y and a common neighbor in G completing a triangle. The common neighbors of x,y in F are all confined to the fixed support. If they were empty, adding xy to F would give an exact comparator. More generally, adding xy after deleting its common neighbors gives order n-codeg_F(xy) and independence at most k, which gives only one unit or more of order slack.

A universal claim that triangle-free graphs on the threshold order cannot have a forced maximum-independent-set pair is false. Let J be triangle-free of order n-1 and alpha(J)=k, so it is order-critical. Every vertex of J belongs to some maximum independent set: otherwise duplicating such a vertex as a false twin would extend J to order n with alpha at most k. Duplicating any vertex therefore produces a triangle-free graph of order n and alpha exactly k+1 with both twins in every maximum independent set. The common neighborhood in this construction has size at least delta-1, because deleting the closed neighborhood of either original vertex from J must leave a graph with alpha at most k-1. This leaves room for a stronger rooted stability argument targeting forced pairs of *small* common codegree, as required by the fixed-support reduction, but the note does not prove one.

The gap delta need not be assumed to grow. That pointwise asymptotic assertion is the separate Erdős–Sós problem. Deleting the whole triangle support and invoking avoidance therefore cannot assume delta>=|S| even for fixed |S|. [Zhu–Xu–Radziszowski](https://arxiv.org/abs/1507.01133)

For the saturated extremal choice (minimize triangles then maximize edges), G has diameter at most two. Let R consist of vertices of T anticomplete to S. Every I_v dominates R inside T: the path of length two from v to a vertex of R must have its intermediate vertex in T. Since each member of I_v already uses one edge toward v, it can dominate at most k-1 vertices of R. It follows that |I_v|>=|R|/(k-1), in addition to the gap bound from the constraint boundary. For fixed support size, |R|>=n-|S|-|S|k. Every pair of vertices of T with one endpoint in R is at T-distance at most two, because a common ambient neighbor cannot lie in S. Thus distant-mark extensions, which require distance at least four, can only use pairs entirely within the attachment set V(T)\R in this extremal form.
