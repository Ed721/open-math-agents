# Order 67 via two-fold parity covers

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

A candidate has 33 two-vertex orbits, one fixed apex, and an involution swapping the two members of every pair. This differs from the previous six-layer cyclic action of order 11, the cyclic order-67 search, and surgery over the 66- or 73-vertex witnesses. No triangle-free graph with independence at most 13 was found. The computations below give exact obstructions for several cover families. The separate unrestricted-cross SAT searches are time-limited.

## Signed quotient obstruction

Let \(Q\) have one vertex for each two-vertex orbit and an edge for each adjacent pair of orbits. An orbit pair can have one edge orbit, either parallel or crossed, or two edge orbits, one of each. Call the latter a doubled pair. It cannot be part of a triangle of \(Q\): choose one sign on the other two edges, then one of the two available signs on the doubled pair completes a triangle in the lift. A doubled pair also forbids a vertical edge within either endpoint orbit.

For a singly adjacent pair let \(s_{ij}=0\) for parallel edges and \(s_{ij}=1\) for crossed edges. To select one vertex from each orbit in \(S\) independently, it is necessary and sufficient that \(Q[S]\) have no doubled pair and the binary equations
\[
x_i+x_j=1-s_{ij}
\]
be consistent. This occurs if and only if the edge values on the right sum to zero on every cycle, by propagation along a spanning forest. In particular an induced forest on at least 14 orbits avoiding doubled pairs gives an independent 14-set. Also, triangle-freeness of the lift makes the right-hand values sum to zero on each triangle of \(Q[S]\). Thus any induced 14-or-more vertex subgraph with no doubled pairs whose triangle boundaries span its binary cycle space is an obstruction. For example an induced chordal subgraph on 14 orbits suffices. The same argument applies independently of the apex and vertical choices.

Write \(D\) for the nonvertical orbits. For any independent set \(S\) of \(Q\), single selections on \(S\) together with double selections on \(S\cap D\) give an independent set of size \(|S|+|S\cap D|\) in the lift. When \(Q\) is triangle-free, applying this to each neighborhood gives the necessary inequality
\[
d_Q(v)+d_D(v)\le13.
\]
A vertex of degree at least 13 in a triangle-free quotient always obstructs the construction. If any neighbor is in \(D\), use the preceding inequality. Otherwise all its neighbors have vertical edges, so all adjacent pairs to the center are single, and its closed star gives an independent transversal of size at least 14.

A triangle-free order-67 graph with independence at most 13 has at least 334 edges and maximum degree at most 13. The latter holds because each open neighborhood is independent. If \(u\le6\) is the number of apex-neighbor orbits and \(e_{\mathrm{dbl}}\) is the number of doubled pairs, the edge count is
\[
2e(Q)+2e_{\mathrm{dbl}}+33-|D|+2u.
\]
Only nonvertical orbits can be adjacent to the apex, and \(2u\le12\) because the apex degree is even. [Goedgebeur–Radziszowski, Table 10](https://arxiv.org/pdf/1210.5826#page=20)

## Exact exclusion of triangle-free circulant quotients on 33 orbits

Take \(Q\) to be any triangle-free circulant on 33 vertices. Its degree \(d\) is even and at most 12 by the star obstruction. Allow arbitrary edge-orbit signs, any doubled pairs, arbitrary vertical choices, and any apex attachment preserving triangle-freeness.

* \(d\le4\) cannot reach 334 edges, even doubling all quotient edges and adding 39 vertical and apex edges.
* \(d=6\) requires \(|D|\ge19\). Indeed \(2e_{\mathrm{dbl}}\le6|D|\), so the order-67 edge count is at most \(243+5|D|\). Every one of the 230 triangle-free degree-six distance sets has an independent nine-set, by check6.cpp. Translating such a set gives a copy meeting \(D\) in at least \(\lceil9\cdot19/33\rceil=6\) vertices. This yields at least 15 independent vertices in the lift.
* \(d=8\) requires \(2e(Q[D])-|D|\ge25\) by the edge count, using \(u\le6\) and \(e_{\mathrm{dbl}}\le e(Q[D])\). Also \(d_D(v)\le5\) gives \(2e(Q[D])\le5|D|\) and \(|D|\ge7\). Translation of a maximum independent set of \(Q\) bounds \(|D|\le\lfloor33(13-\alpha(Q))/\alpha(Q)\rfloor\). The program doubled8.py uses these necessary conditions, then excludes all 23 multiplier-normalized triangle-free quotients by exact SAT.
* \(d=10\) requires \(d_D(v)\le3\), so \(10|D|=\sum_v d_D(v)\le99\) and \(|D|\le9\). The program doubled10.py excludes all 50 distance sets.
* \(d=12\) gives \(12|D|\le33\), hence at most one doubled pair. All five quotients have an induced 14-vertex forest, checked in quotient_forest.cpp. If one doubled pair occurs, translate the forest to omit one of its endpoints.

The SAT tests only concern \(D\), not an edge signing. A genuine surviving \(D\) would have to occupy both endpoints of at least one edge in every induced forest of order 14. Otherwise that forest avoids every doubled pair. The formulas encode this necessary condition by one clause per tested forest, using an AND variable for each pair's endpoint membership. Additional clauses exclude a weighted independent set of weight at least 14, or for degree ten an independent seven-set in \(Q[D]\). The algorithms test exact trial forests or independently find them by greedy extension, and the final formulas are UNSAT. Taking \(0\in D\) is valid by translation. The empty case is independently covered by the induced-forest scan.

## Exact exclusion with irregular simple circulant deletions

For a simple quotient, the edge bound gives \(e(Q)\ge148\) because the apex and verticals contribute at most 39 edges. The maximum quotient degree is at most 12 if \(Q\) is triangle-free.

The same induced-forest obstruction excludes every simple triangle-free \(Q\) obtained from a circulant on \(33+r\) vertices by deleting \(r\) vertices for \(0\le r\le3\). A triangle in the original circulant would survive these deletions: its \(33+r\) translated copies are hit by at most \(3r\) translations involving a removed point. If the seed degree is \(d\), the retained edge count is \((33-r)d/2+e(\text{deleted labels})\). This forces \(d\ge10\), excludes \(d\ge14\), and excludes \(d=13\) when \(r\le2\), since some retained label then loses no neighbors. Enumerate all admissible distance sets, and use translation to include 0 among the deleted labels when \(r>0\).

| Seed order | Triangle-free seed masks in the scanned degree range | Eligible deletions |
| --- | ---: | ---: |
| 33 | 55 | 55 |
| 34 | 244 | 244 |
| 35 | 194 | 6,596 |
| 36 | 340 | 202,300 |

Every eligible quotient has an induced forest on 14 vertices. To find each forest, the checker grows a forest by adding a vertex only when it touches each existing forest component at most once. A full-seed forest on \(14+r\) vertices covers all deletion choices. Otherwise the program directly checks the surviving vertex set by greedy construction, with exact subset recursion as a fallback. All recorded cases had a greedy witness. The obstruction does not depend on the signs chosen.

## Exact fixed-layer cross restriction

In a distinct family, fix each of the two same-layer graphs to the induced graph of \(C_{35}(1,7,11,16)\) after deleting the same two cyclic positions. Allow off-diagonal crossed pairs governed by any symmetric cyclic distance set on the original labels, and arbitrary individual vertical and apex choices. The whole quotient need not be triangle-free.

There are at most two nonzero inverse cross-distance pairs. Indeed if the original combined off-diagonal degree were at least \(8+6=14\), deleting two positions leaves sum of degrees at least \(31\cdot14>33\cdot13\) on one layer of orbit labels, impossible. Enumerating all 17 deletion gaps and up to two inverse distances leaves 1,054 triangle-free off-diagonal candidates. In each add every individually safe vertical edge, which cannot create a triangle involving two verticals because verticals form a matching. Exact independence searches give minimum independence 16 on the 66 nonapex vertices even in these augmented graphs. Deleting any vertical edges and adding an apex cannot remove such an independent set.

## Flexible-cross searches and verified sample

The exploratory search.py fixes the same irregular within-layer graph but allows each symmetric cross pair separately, with arbitrary verticals in its flexible mode and six apex-neighbor orbits. It enforces triangle-freeness and maximum degree 13 by explicit clauses and adds independent-fourteen cuts lazily. The triangle-free 67-vertex sample candidate67-alpha16.matrix has 435 edges, degree 13 at all nonapex vertices, degree 12 at the apex, and independence exactly 16. The standalone C++ brancher verify.cpp checks its symmetry, its specified involution, all triangle constraints, and its exact independence number.

Matrix SHA-256 is 130a727177b1159dfff51daedee8f5d054b4a5c9224076f62f30f8a990bcd5cd. The brancher finds the independent set \(\{0,2,5,8,14,17,23,31,33,35,39,48,56,60,62,65\}\). The six rigid runs and the four full-degree flexible runs timed out with best sampled independence around 16. They are not proofs of UNSAT.

## Exact dihedral bases

Take a Cayley graph on the dihedral group of order 66, with rotation generator \(r\) of order 33 and reflection generator \(s\). In the two layers label the orbits by \(r^i\) and \(r^{-i}s\), paired by left multiplication by \(s\). The rotation generator set \(S=-S\subseteq\mathbb Z_{33}\setminus\{0\}\) governs both layers. A cross edge between labels \(i,j\) exists when \(-(i+j)\) is in the reflection generator set \(T\). Triangle-freeness means the rotation layer is triangle-free and \(T\) is independent in that layer. In particular this is a two-fold family whose quotient need not be circulant.

An unedited regular base that extends to a candidate with at most six apex-neighbor orbits has degree between 10 and 12. The upper bound holds because a nonisolated apex needs room at its neighbors. If the apex is isolated, base independence is at most 12 and still bounds its degree. The lower bound follows from \(33d+12\ge334\). The empty rotation set and one inverse rotation pair already give an independent 14-set in a layer. For the other cases enumerate \(S\) up to unit multipliers. There are 1,483 classes containing a triangle and seven more with an independent 14-set in the rotation layer. For every other class, dihedral.py tests \(T\) by an exact lazy SAT loop. For a base independent 14-set in the two layers, the associated sums give a clause requiring at least one corresponding reflection generator. All translates and negatives of the clause are valid by translation and reflection in the rotation layers. Nonempty reflection sets can be shifted to contain zero. Every one of the 58 remaining formulas was UNSAT, with no timeout and no base of independence at most 13. This excludes all such unedited dihedral bases before the apex attachment matters.

## Degree-preserving switches

The exploratory flexible-cross SAT sample was improved using actual orbit switches. An orbit switch replaces two edge orbits while preserving both physical vertices' degrees at every touched orbit. It rejects any triangle caused by the inserted edges. There is an exact incremental objective counting independent 14-sets. Removing one ordinary edge creates exactly the independent 14-sets containing both endpoints and an independent 12-set in their common antineighborhood. Adding an edge deletes the corresponding sets. Apply this update sequentially to every ordinary edge in the orbit move. The checker recounts the final objective from scratch.

The first 35-second run, using switch_original.cpp, reduced the count of independent 14-sets from 103,569 to 7,948. This gives candidate67-alpha15.matrix. A restart using switch.cpp allowed sign swaps and matched apex/vertical exchanges as additional degree-preserving moves, and reduced the count to 6,938 in candidate67-alpha15-refined.matrix. The exact brancher independently checks both graphs are triangle-free, have 435 edges and have independence exactly 15. Their SHA-256 digests are:

    a7a2307e3d64a71d405eb61cddb5e9b8cb93b1f078b9d16d181ffd59f474f5ec
    782b4b3566a565a22b2d2c18df33a9ee1279b8dfeff592ad425e622d6d8033d1

The switch runs are heuristic and time-limited. The matrices and their exact independence checks are the reproducible artifacts.

## Replay

Compile check6.cpp, quotient_forest.cpp, cyclic_cross.cpp and verify.cpp with C++20 and optimization. Run quotient_forest with arguments 0, 1, 2 and 3, and pipe the sample into verify. Run doubled10.py and doubled8.py with Python-SAT including CaDiCaL 1.9.5. Run dihedral.py with the same solver and separator. The bounded flexible-cross search additionally uses the previously available iset.so exact separator, whose source is iset.cpp from the earlier orbit search. The exact verification and searches ran on the original test machine via the original runner.
