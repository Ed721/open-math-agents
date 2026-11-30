# Joint density upgrade at budget 13

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Use the setting and dual comparator construction of Extenders.md, or any K4-free G with β≤13 and vertex deletion set A leaving a graph whose edges can be two-colored without monochromatic triangles. Retain ambient bare edges in both color comparators R,B on m=n−|A| vertices. Every comparator independent set is ambient free and every comparator degree is at most 13. Write w'(x)=d_R(x)+d_B(x).

## Minimum edge threshold

By Table 10 of Goedgebeur–Radziszowski, e(3,14;m) is at least 321,334,350,365,381,398,415,432,449,468,486 at m=66,...,76. There is no eligible graph at m≥77. For m=64,65, Table 9 and their equation (4) give 295,308 by the following small exact computation. For any e, minimize the left degree cost in (4) over rational fractions of each eligible degree, with total count m and degree sum 2e. The optimum uses at most two degrees, so enumerating supports of size one or two gives a rigorous relaxation. No feasible order/edge count can have m e below that optimum. [Primary source, equation (4) and Tables 9–10](https://arxiv.org/pdf/1210.5826)

## Joint vertex charge

Write E(q) for the Table 9 lower bound on e(3,13;q). If support includes q≥68, that degree is forbidden by R(3,13)≤68. Work with 54≤m≤76 so all other E arguments needed are in Table 9. For each admissible d∈{0,...,13}, put
```
c_m(d)=2[d²+E(m−1−d)]−md
g_m(w)=min {c_m(d)+c_m(e) : d+e=w, d,e admissible}.
```
Equation (4) in each color followed by addition gives Σ_x g_m(w'(x))≤0. The finite domain of g_m is an interval. The checker finds g_m strictly decreasing throughout it. Let s9 be its minimum positive drop over adjacent weights up through 18, and s13 the minimum over its whole domain up through 26. Thus a lost weighted incidence at a vertex capped by 18 improves the charge lower bound by at least s9. At a vertex capped by 26 use s13. Using a supporting line from the cap is sound even when the original vertex's weight is outside the domain of g, since only the residual weight needs be admissible.

For disjoint vertex-critical blocks, choose a nonadjacent deletion vertex per block as in Extenders.md, for t≤3. Each has w(a) weighted cut incidences, at least 8 inside its block, so its loss gives charge at least 8s9+(w(a)−8)s13. At least ten surviving unblocked vertices in its block have w≤w(a), giving original deficit credit at least 10(18−w(a))s9. In particular the total charge is at least
```
(m−r)g_m(18)+r g_m(26)+t(8s9+10s13).
```
Together with the smaller-color edge threshold, this leaves only the following ranges at 67≤n≤79; each entry gives the first outside count r left by these bounds, and the last possible is n−21t.
```
n      t=1    t=2   t=3
67      16     14    —
68      22     19    —
69      28     24    —
70      34      —    —
71      39      —    —
72      44      —    —
73      50      —    —
74–79    —      —    —
```
For n≥80 choose any vertex per block. Since t≤floor(n/21), m=n−t≥77, ruling out a comparator. Thus arbitrary bare edges are allowed at n≥74 and in every three-block case at order n≥67.

If the ambient bare skeleton is bipartite, the unconditional Extenders.md bound forces r≤16 at n≥67. Thus the only cases still needing consideration are n67 with (t,r)=(1,16),(2,14),(2,15),(2,16). All of these are ruled out by the side bounds from Extenders.md: for j_i=13−r_i, the side capacity q_i≤c_i+floor(j_i/F(j_i/2)) gives n≤66 if r≥14 and t≤3. Hence the entire bipartite-skeleton class satisfies β≥14 at every n≥67, with no upper truncation.

## General small sets meeting all critical cores

Let C be the union of the vertex sets of all edge-minimal noncolorable subgraphs and let A be any inclusion-minimal vertex set hitting them all, so G−A is good-colorable. For each a∈A, minimality supplies a core F_a meeting A exactly at a. Thus every deletion vertex loses at least eight nonbare neighbors in C outside A, counting incidences separately over A. This holds even when the chosen deletion set has internal edges. Every vertex in C has d_G+b_G≤18. The other vertices have weight at most 26 even if they participate in ambient triangles. With r=|V(G)\C|, the joint necessary constraint is
```
(m−r)g_m(18)+r g_m(26)+8|A|s9 ≤ 0.
```
The simpler edge constraint uses W≤18m+8r−8|A|. For instance, at n=67 the joint rule excludes r≤14,10,7,3 for deletion sizes 1,2,3,4 respectively. At n=68 it excludes r≤20,15,12,8,4,0 for sizes 1 through 6. The exact checker prints all orders through 73 and all deletion sizes leaving at least 54 vertices. The method does not bound the size of a deletion set for an arbitrary host.
