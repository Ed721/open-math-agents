# The degree-eleven case at every order

Every finite K₄-free graph G of maximum degree at most eleven has a free set of size at least H(n), where n is its order and H(n) is the smallest independence number of a triangle-free graph on n vertices. The proof uses a finite link enumeration and a numerical induction. Both checks below run outside Lean.

## Two ways to keep vertices

Write β for the largest size of a free set. The forbidden configurations are ambient bare edges and triangles. A good edge coloring is red and blue with no monochromatic triangle. In a graph with a good coloring, the red edges together with the ambient bare edges form a triangle-free spanning graph whose independent sets are free. This gives β≥H(n). This spanning graph also has maximum degree at most eleven. Shearer's discrete bound gives β≥f(11)n, where f(0)=1 and f(d)=(1+d(d−1)f(d−1))/(1+d²) is decreasing for integer d≥0. [Shearer, 1991](https://www.sciencedirect.com/science/article/pii/0095895691900804)

Otherwise take an edge-minimal subgraph F without a good coloring, dropping isolated vertices. Every F-edge belongs to at least two F-triangles, since one could otherwise restore that edge to a good coloring after deletion. The marked-link lemma gives minimum degree eight. The triangle count gives a vertex v of F with q neighbors in F spanning at least 3q/2 core edges. Write A for those neighbors and L=G[A]. The graph L is triangle-free, and A is free because each internal edge lies in a triangle with v. [Core lemmas and counting argument](../DegreeNine.md)

The link at every vertex of F is marked. Indeed, a good coloring after deleting that vertex cannot extend to its spokes. Extra ambient link edges preserve the obstruction upon arbitrary coloring. Every marked triangle-free link on q vertices has maximum degree at most q−4. Otherwise the neighbors of a maximum-degree vertex form one independent part, and the other part consists of that vertex and at most two of its nonneighbors. That part spans at most one edge. For any old edge coloring, color all spokes into the second part opposite the color of that edge, choosing either color when the edge is absent. Give the other spokes the other color. This extends the coloring across the vertex, a contradiction. In particular each degree h in L lies between 2 and q−4.

For each choice below, D denotes the number of deleted vertices including the anchors. An intrinsically free set in the residual is ambient free, since every ambient maximal clique that survives remains maximal. Each choice guarantees the union of such a set with its anchors is free.

**Keep the whole neighborhood A.** Delete A, v and every exterior neighbor of A, with the following exceptions. At each u∈A, take the exterior vertices whose only ambient contact in A is u and whose edge to u belongs to F. Keep an independent subset of this group of maximum size. Each kept edge to A is nonbare, every kept vertex has at most one contact in A, and the kept neighbors of each anchor are independent. These are precisely the crossing configurations to check.

Before crediting repeated and saved contacts, D is at most 1+11q−2e(L), by summing ambient degrees in A. A vertex with t≥2 contacts was counted t times, freeing at least half a unit per incident core edge. For an anchor of link degree h and core codegree c≤h with v, the opposite core link shows d_F(u)≥max(8,c+4). Thus the number z=d_F(u)−1−c of exterior core contacts is at least max(3,7−h) and at most eight. If s of them are unique, the saving doubled is at least z−s+2H(s). Put g(z)=min_{0≤s≤z}(z−s+2H(s)). This is nondecreasing since g(z+1)=min(g(z)+1,2H(z+1)). With q anchors we may use

    D ≤ 1+11q−2e(L)−ceil(Σ g(max(3,7−h))/2).

**Keep a star.** Choose any nonempty independent J in L and any subset B of J. Keep v and the vertices of B as r=1+|B| anchors. Delete v and its neighbors outside J at cost at most 12−|J|. For each u∈B, delete u and all its neighbors outside the closed ambient neighborhood of v, except for an independent set chosen from its exterior core neighbors. If d is the ambient codegree of uv, at least max(0,7−d) such core neighbors exist by minimum degree eight. The incremental cost is therefore at most 11−d−H(max(0,7−d)). Replacing d by h≥2, where h≤d, preserves the upper bound because H rises by at most one per vertex. The retained neighbors of v lie in the independent set J and their spokes are nonbare. The retained neighbors of a leaf lie in its chosen independent exterior set, with nonbare spokes. No exterior vertex is adjacent to v and the leaves are independent. This verifies compatibility with every residual free set, including when two deletion sets overlap.

## Arithmetic and inputs

The profile of L lists the best of the available costs D_r at each anchor count r. For fixed J and |B| one takes the cheapest leaves. Both formulas use just H(0),…,H(8)=(0,1,1,2,2,2,3,3,3). The C++ program below includes all triangle-free L on 8 through 11 vertices satisfying minimum degree two, maximum degree q−4 and 2e(L)≥3q. The respective counts are 23, 146, 2,232 and 25,266. Some included types cannot be marked, which only weakens the guarantee.

Every profile contains a choice with 4D_r≤25r. Strong induction gives β≥4n/25 at every order. Good colorings give this from f(11)≥4/25. Otherwise r anchors extend a free set in a residual of size at least max(0,n−D_r), as required.

Write M(k)=R(3,k+1)−1. The Ramsey gluing construction gives M(a+b)≥M(a)+M(b)+min(a,b). An extremizer at M(a) has independence exactly a, since otherwise adding an isolate contradicts maximality. We also use M(k+1)≥M(k)+1. [Construction 1](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf) · [Lean gluing lemma](../Separator.lean)

The starting orders for budgets 1 through 9 are the classical small triangle-free Ramsey inputs used in the [degree-ten proof](../DegreeTen.md). For budgets 10,14,15,19 use the following constructions. [Exoo's order 46](https://doi.org/10.37236/3137) · [Kolodyazhny's order 73](http://aluarium.net/forum/wiki-article-17.html) · [Exoo's order 81 and order 110](https://cs.indstate.edu/ge/RAMSEY/)

For budgets 16,18,20,21 use orders 91,105,121,130 respectively. For budgets 23,24,27 use orders 150,159,180 respectively. [Wu, Su, Luo and Xu, 2009](https://doi.org/10.1016/j.aml.2008.04.010) · [Generalized Paley constructions](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_17/PDF/v17i1n25.pdf) · [Coniglio et al., Proposition 12](https://arxiv.org/html/2608.18769v1#S7.T7)

Let l(n) count thresholds ≤n in (1,3,6,9,14,18,23,28,36,41,50,59,68). The classical upper bounds on R(3,j) imply H(n)≥l(n). At n≤66 the exact comparison in this degree class follows from the results for H(n)≤12, the degree-eleven case of H(n)=13 and the 66-vertex witness. [Angeltveit](https://arxiv.org/abs/2401.00392) · [Ramsey upper bounds](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf) · [Order 53 and prior cases](../RelatedProofs.md) · [Degree-eleven base case](../ActiveDegree11.md) · [Order-66 certificate](../Ramsey66.lean)

Set p(0)=0. A valid unconditional lower bound p(n) is obtained successively by taking the maximum of p(n−1) and the smaller of these two bounds:

* For a good coloring, max(l(n),ceil(n f(11))).
* Otherwise b(n)=min over profiles of max over available r of r+p(max(0,n−D_r)).

At n≤66 also take the maximum with l(n). Monotonicity follows by deleting one vertex and using the induced-graph observation. Thus every noncolorable graph satisfies β≥b(n). At each order 67 through 138 the computed witness order M(b(n)) is at least n, proving β≥H(n). For the colorable branch the direct comparator already gives the result.

Finally the same witness and gluing arithmetic gives M(k)≥floor(25k/4) for 23≤k≤45. Gluing a block of budget 23 increases the available order by M(23)+23≥173, which exceeds ceil(25·23/4). This proves the bound for all k≥23 by induction. At n≥139 take k=ceil(4n/25). Then H(n)≤k≤β by the linear estimate, finishing the proof.

## Replay

Use nauty 2.8.8 geng, a C++20 compiler and Python 3. The two programs consume every resulting profile. The Python assertions must be enabled.

```sh
set -o pipefail
g++ -std=c++20 -O3 profiles.cpp -o /tmp/erdos151-link-profiles
for q in 8 9 10 11; do geng -qtd2 "$q"; done |
  /tmp/erdos151-link-profiles | python3 verify.py
```
