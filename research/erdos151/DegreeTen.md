# The degree-ten case at every order

Every K₄-free graph of maximum degree at most ten has a free set of size H(n). More generally, it suffices that each vertex of every edge-minimal triangle-Ramsey subgraph has ambient degree at most ten. The latter hypothesis passes to induced subgraphs, since an edge-minimal Ramsey subgraph there is still an edge-minimal Ramsey subgraph of the original graph.

We write β for the free-set number. The argument is a written proof. It uses the previously verified small-order cases, finite Ramsey numbers and the known list of seven marked links of degree eight.

## Abbreviating the boundary of a free neighborhood

If the ambient graph has a good edge coloring, one color together with the bare edges gives the required triangle-free comparison. Otherwise the incidence count in [the degree-nine proof](DegreeNine.md) supplies a minimal uncolorable edge subgraph F and a vertex v for which A=N_F(v) has order q in {8,9,10} and F[A] has e≥3q/2 edges. Every edge of F lies in at least two triangles of F: delete the edge and restore its color if it lies in at most one. The set A is ambient-free.

Delete A, v and the exterior neighbors of A, apart from selected vertices with a unique contact in A. For u∈A let c be the codegree of uv in F, and put z=d_F(u)−1−c. There are exactly z core edges from u to vertices outside A and v. If such an exterior vertex has two or more ambient contacts in A, credit one half per core incidence to the saving from duplicated boundary counts. Otherwise its contact is unique and nonbare. Among the s unique core contacts at u keep a maximum independent set. All kept vertices are compatible with A. Indeed, a kept vertex touches just one member of A, and the kept neighbors of that member form an independent set. The [boundary identity](DegreeNine.md) then starts at at most 1+10q−2e deletions, before these savings.

We have s≤z≤7 since c≥2. For any triangle-free graph on s≤7 vertices independence is at least s/2 if s≤4, and at least (s−1)/2 if s≥5. It follows that the saving allocated to u is at least
$$
 (z-s)/2+\alpha(G[U_u])\ \geq\ (z-\mathbf1_{z\geq5})/2,
$$
where U_u is the group of unique core contacts.

We claim z−1_{z≥5}≥5−c/2. The codegree c ranges from two through eight. The upper bound follows because a vertex adjacent to everybody else in a triangle-free link of order at least eight would leave all its neighbors of degree one. Each link has minimum degree two. For c=2,3,4 the bound d_F(u)≥8 suffices. For c=5,6 the seven marked order-eight links have maximum degree four, so d_F(u)≥9. For c=7,8 one has d_F(u)=10. In particular a triangle-free order-nine link of minimum degree two with a degree-seven vertex must be K₂,₇: all its seven neighbors need a second neighbor and only one other vertex is available. A bipartite link extends every old coloring by using the two sides as spoke colors and therefore cannot occur in the minimal core. The same degree-eight list and the source of its completeness appear in the [marked-link lemma](Rooted48.md).

Summing c over A gives 2e. We can thus delete at most
$$
 D \le 1+10q-2e-(5q-e)/2 = 1+(15q-3e)/2.
$$
For q=8,9,10 respectively, use e≥12,14,15 to obtain integer bounds D≤43,47,53. Every free set remaining after deletion can be enlarged by all q vertices of A.

## Closing the induction

Write M(q)=R(3,q+1)−1, so a triangle-free graph of order M(q) has independence number at most q for some choice of graph. The independent-set gluing construction on two triangle-free graphs with independence numbers a,b creates a triangle-free graph with independence number at most a+b, adding up to min(a,b) extra vertices. In particular
$$
H(m+M(q)+j)\le H(m)+q\qquad (0\le j\le\min(q,H(m))).
$$
Here the extremal witness on M(q) has independence exactly q, as adding an isolate would otherwise contradict maximality. The construction and its Lean specialization are in [Xu–Xie–Radziszowski](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf) and [Separator.lean](Separator.lean).

Proceed by strong induction on n. Use the established bound for H(n)≤12, including the exceptional n=53 input from the [archive survey](RelatedProofs.md). For H(n)=13, an order at least 61 is necessary by the triangle-free 60-vertex witness with independence number twelve. At n≥61 the three deletion bounds leave at least 18,14,8 vertices respectively. Induction and the small Ramsey numbers give at least 5,4,3 more free vertices as required. Thus the proof here for H(n)=13 does not require the order-61 Ramsey catalogue transfer. Moreover H(n)≤13 at every n≤66 by [Kolodyazhny's kernel-checked witness](Ramsey66.lean).

For n=67 through 73 one has H(n)≤15 by gluing the order-66 witness to the five-cycle on two marks. The three pivot choices leave at least 24,20,14 vertices. These supply at least 7,6,5 free vertices by induction, giving fifteen in every case. At n=74,75 one has H(n)≤16 by gluing two order-35 witnesses with independence number eight using eight marks. The remainders have at least 31,27,21 vertices and supply at least 8,7,6 free vertices respectively.

For n≥76 use M(8)=35, M(9)≥39 and M(10)≥46. The last bound uses [Exoo's order-46 witness](https://doi.org/10.37236/3137). In the three cases, after deleting at most D vertices we have m≥33,29,23, respectively. Hence H(m)≥8,8,7, respectively. Gluing at most that many marks to a witness of order M(q) covers the deletion budget, since 35+8≥43, 39+8≥47 and 46+7≥53. By monotonicity this gives H(n)≤q+H(m). The residual satisfies the hereditary hypothesis so induction gives an ambient-free set of size H(m) that joins with A. This proves the assertion.
