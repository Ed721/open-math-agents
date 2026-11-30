# Erdős 151 for maximum degree at most nine

**Theorem.** Every \(K_4\)-free graph on \(n\) vertices with maximum degree at most nine has a free set of size \(H(n)\). The same conclusion holds under the weaker assumption that every vertex of every edge-minimal triangle-Ramsey subgraph has ambient degree at most nine. In particular the graph may have arbitrarily high degree away from vertices in triangles.

An edge-minimal triangle-Ramsey subgraph is one whose edge set is inclusion-minimal among those that force a monochromatic triangle in every red/blue edge coloring. Its vertex set in this proof is the set of endpoints of those edges. A set is free if it contains no nontrivial ambient maximal clique. For \(K_4\)-free graphs the forbidden sets are ambient triangles and bare edges, the latter meaning edges on no triangle.

## A dense link in a minimal core

If the graph has a red/blue edge coloring with no monochromatic triangle, keep one color and all bare edges. This is a triangle-free spanning graph whose independent sets are free. Hence suppose there is an edge-minimal triangle-Ramsey subgraph \(F\). Every edge of \(F\) lies in a triangle of \(F\), since an edge in no triangle could be omitted. Every vertex has degree at least eight. [Bikov–Nenov, (2.2)](https://arxiv.org/pdf/1904.01937)

The triangle-by-edge incidence matrix of \(F\) has full column rank over \(\mathbb R\). Otherwise take a nonzero kernel vector and mark the positive edge coordinates red and the negative coordinates blue, leaving zeros uncolored. Since every edge is in a triangle, both signs occur. Any triangle touching a marked edge contains both signs. Delete just the marked red edges and use edge minimality to color the resulting graph without monochromatic triangles. Restore the deleted edges and apply the prescribed colors to all marked edges. Every triangle containing a marked edge already has both colors, and the all-unmarked triangles keep their good coloring. This contradicts the defining property of \(F\).

Consequently \(t(F)\geq e(F)\), where \(t(F)\) counts triangles. Also
\[
\sum_v e(F[N_F(v)])=3t(F)\geq 3e(F)=\tfrac32\sum_v d_F(v).
\]
Select \(v\) with \(q=d_F(v)\in\{8,9\}\), \(A=N_F(v)\), and \(e=e(F[A])\geq\lceil3q/2\rceil\). The set \(A\) is ambient-free since \(A\subseteq N_G(v)\), which is triangle-free and has no ambient bare edge. The link graph \(F[A]\) is nonbipartite. Indeed, if its two sides gave the two colors on the spokes from \(v\), every triangle meeting a colored edge would contain both colors. This gives the same forbidden partial coloring as above. Each vertex of \(A\) has at least one neighbor in \(F[A]\), since its spoke in \(F\) belongs to a triangle there.

## Removing the constraints across the link boundary

Write \(W=N_G(A)\setminus(A\cup\{v\})\). For each \(w\in W\), write \(r(w)=|N_G(w)\cap A|\) and \(r_F(w)=|N_F(w)\cap A|\), setting \(r_F(w)=0\) for vertices outside \(F\). Every vertex of \(A\) is adjacent to \(v\). Thus
\[
|A\cup\{v\}\cup W|
=1+\sum_{u\in A}d_G(u)-2e(G[A])-\sum_{w\in W}(r(w)-1).
\]
Use this identity to account for repeated boundary contacts. If \(r(w)\geq2\) then \(r(w)-1\geq r_F(w)/2\).

Some vertices with a single contact can be kept. For each \(u\in A\), let \(U_u\) consist of the vertices \(w\in W\) with \(N_G(w)\cap A=\{u\}\) and \(uw\in E(F)\), and take a maximum independent subset \(I_u\) of \(G[U_u]\). Every selected contact edge \(uw\) is nonbare, since it is a core edge. No \(w\in I_u\) can complete a triangle with two vertices of \(A\), by its unique contact. A triangle with one vertex \(u\in A\) and two kept vertices of \(W\) would have those two in the independent set \(I_u\). Therefore, after discarding
\[
D=(A\cup\{v\}\cup W)\setminus\bigcup_{u\in A} I_u,
\]
every ambient-free set of \(G-D\) can be joined to \(A\). This includes free sets found in the induced graph \(G-D\), since every ambient maximal clique contained in a vertex subset stays maximal in its induced graph.

Each \(U_u\) lies in a triangle-free link and has size at most seven. Indeed \(u\) already has the distinct neighbors \(v\) and at least one vertex of \(A\), and \(d_F(u)\leq9\). For \(0\leq s\leq7\), every triangle-free graph on \(s\) vertices has independence number at least \(2s/5\), with equality possible only for \(s=0\) and \(s=5\). This follows from \(R(3,3)=6\), and the fact that a triangle-free graph on at least three vertices has a nonedge. Consequently the unique-contact classes save at least two-fifths of their incidences.

There are
\[
\ell=\sum_{u\in A}(d_F(u)-1-d_{F[A]}(u))\geq 7q-2e
\]
core incidences from \(A\) to \(W\). Each of them is counted either among the repeated contacts or in a unique-contact class. The combined savings therefore satisfy
\[
\sum_{w\in W}(r(w)-1)+\sum_{u\in A}|I_u|\geq\tfrac25\ell.
\]
With \(d_G(u)\leq9\) on \(A\) and \(e(G[A])\geq e\), this yields
\[
|D|\leq 1+\tfrac{31}{5}q-\tfrac65e.
\]
For \(q=8\) the integer bound is \(|D|\leq36\). If ambient degree is at most eight then \(q=8\) and replacing \(9q\) by \(8q\) gives \(|D|\leq28\).

For \(q=9\) the displayed bound first gives \(|D|\leq40\). Equality forces \(e=14\), \(\ell=35\), and \(d_F(u)=8\) for every \(u\in A\). It also forces no repeated contacts at all, since a repeated contact would save strictly more than two-fifths of its core incidence count, even if that count were zero. All unique-contact class sizes are therefore zero or five, with sum \(35\), so there are seven classes of size five and two empty classes. Each link vertex in a size-five class has degree \(8-1-5=2\) in \(F[A]\). Each of the two remaining vertices has degree \(8-1=7\). The latter two cannot be adjacent in the triangle-free link, since then their neighborhoods would be disjoint despite summing to \(14>9\). They are adjacent to all seven other vertices, which already have degree two. The resulting link is \(K_{2,7}\), contradicting its nonbipartiteness. Thus for \(q=9\) one has \(|D|\leq39\).

## Ramsey comparison and the small orders

Induct on the order \(n\) within the stated class. The hypothesis concerning all minimal cores is hereditary under induced subgraphs. A core in the induced graph is still the same edge-minimal triangle-Ramsey subgraph of the ambient graph, and ambient degrees only go down.

For \(n\leq35\), \(H(n)\leq8\), which is supplied by any open core neighborhood. For \(36\leq n\leq39\), \(H(n)\leq9\). If any vertex has degree at least nine, its free neighborhood suffices. Otherwise the bound \(|D|\leq28\) leaves a vertex to join to \(A\) of size eight. At \(n=40\), \(H(40)\leq10\) from a disjoint union of a triangle-free graph on 35 vertices of independence number eight and a five-cycle. If \(q=8\), then \(|D|\leq36\) leaves at least four vertices, so the induction hypothesis gives a free set of size at least two to join to \(A\). If \(q=9\), then \(|D|\leq39\) leaves at least one vertex. The Ramsey inputs \(R(3,9)=36\) and \(R(3,10)\geq40\) supply the claimed witnesses. [Grinstead–Roberts](https://doi.org/10.1016/0095-8956%2882%2990055-7) · [Exoo](https://doi.org/10.1137/0402043)

For \(n\geq41\), put \(b=n-|D|\), so \(b\geq1\). Induction and the boundary construction give a free set of size at least \(q+H(b)\). On the Ramsey side use a triangle-free graph on \(35\) vertices with independence number at most \(8\) when \(q=8\), or one on \(39\) vertices with independence number at most \(9\) when \(q=9\). Glue it to a triangle-free extremizer on \(b\) vertices by the Xu–Xie–Radziszowski construction with one mark in each graph. The new graph has independence number at most \(q+H(b)\) and order at least \(n\), since the first graph plus one mark supplies the entire deletion budget. Taking an induced subgraph on \(n\) vertices gives \(H(n)\leq q+H(b)\). This completes the induction. [Xu–Xie–Radziszowski, Construction 1](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf)
