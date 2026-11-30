# An order-67 counterexample needs at least two high-bare vertices

Let G be K4-free on 67 vertices. Its ambient free sets avoid triangles and bare edges. Suppose beta(G)≤13. Call a vertex high if it has at least six bare neighbors. The bare-packing result in the sibling directory gives a high vertex, ordinary independence at least nine, and lower bounds on the sum B of the bare degrees of any maximum ordinary independent set of size a.

The result below proves that exactly one high vertex is impossible. It yields the numeric free-set bound 14 in that class, independently of the actual value of H(67).

## Concentrated bare incidences

Fix independent anchors I of size a. Let R be the outsiders without a bare neighbor in I, z=|R|, and p the number of outsiders with precisely one bare neighbor in I. For each outsider x put m_x=|N_b(x)∩I|, and put E=sum_x max(0,m_x−2). Exact incidence counting gives

    p = 2(67−a−z) − B + E,
    z ≥ 67−a−(B−E).

The second inequality follows since the covered outsiders have total effective multiplicity B−E, each at least one. If some outsider has multiplicity m≥2, then this last bound improves by one because its effective multiplicity is two, not one. Equivalently the old packing estimates admit replacing B everywhere by B−E. This replacement also holds in the cap-five exchange argument, since all its case checks only use B as the lower bound parameter for p and z.

For a=9 with B≤45 and an exterior multiplicity m≥2, one has z≥12+m and p≥2(58−z)+m−2−45. Evaluate the cited private-group cost tables with these strengthened bounds. The available degree budget is 13z minus the residual internal degree sum, or 12z minus that sum when the nine-set is maximal ordinary. It follows that m≥7 is impossible for any low-bare independent nine-set, and m≥5 is impossible for a low-bare maximum ordinary nine-set. The attached check.py replays both finite tests. In particular no vertex in G can have nine low bare neighbors, as those nine neighbors themselves form an ordinary independent set.

Suppose v is the unique high vertex. Then its bare degree b is at most eight. The known maximum-anchor lower bounds exclude a≥11 with just one high vertex, and exclude a=10 since the available sum is at most 8+9·5=53<54. Hence alpha(G)=9.

## Eliminate ordinary maximum nine-sets avoiding v

Suppose such a nine-set exists, and choose it maximizing z among ordinary maximum nine-sets avoiding v. Its anchor bare degree sum is at most 45 and at least 44 by the prior packing proof. For each residual vertex x≠v with exactly one ordinary anchor neighbor j, swap j out for x. This preserves the optimization domain. As before, the gain in residual order is precisely p_j−b_R(x), where p_j counts private bare neighbors of j and b_R(x) counts ambient bare neighbors of x in R. Hence x requires b_R(x)≥p_j. Each private ordinary fiber has at most two elements, because it is a clique in a triangle-free link. Also b_R(x)≤4 because its bare neighbors are ordinarily independent in R, whose ordinary independence number is at most four.

As a result, every cap-five exchange bound on the number of unique residual vertices remains valid with allowance one for the exceptional vertex v. In particular a profile with D private groups of size five has at most 2(9−D)+1 unique residual vertices. The catalogue bound on possible ambient bare degrees in R likewise has allowance one. The script leaves exactly two cases, both at B=45 and z=16, with 32 or 34 residual edges. In both cases the private profile is (2,2,5,5,5,5,5,5,5).

The seven saturated groups need 112 edges from R combined. At residual edge count 32, the unique catalogue graph has no possible ambient bare edge in R, so at least 15 residual vertices have multiple ordinary anchor neighbors. The total budget from R to all private groups is at most 12·16−2·32−15=113. At edge count 34, at least 11 residual vertices have multiple anchor neighbors by the saturated-group bound, and the corresponding budget is again 113. Therefore there is at most one edge between R and the two size-two groups combined. At least one size-two group is anticomplete to R. The residual has an ordinary independent four-set, since an ordinary independence cap of three on 16 vertices would require at least 35 edges by complement Turán. That four-set, the anticomplete size-two private group, and the eight retained anchors form a free fourteen-set. This contradiction shows that every maximum ordinary nine-set contains v.

## Delete v and use the forced degree loss

The graph K=G−v has order 66 and ordinary independence exactly eight. For any maximum ordinary independent eight-set J in K, every outsider has a neighbor in J and at most 16 outsiders have exactly one, by the same private-clique argument. Thus the sum of degrees in K on J is at least 2·58−16=100. Since all ambient degrees are at most 13, the total degree deficit on J in K is at most 4. Every neighbor of v loses at least one degree against the bound 13, so no independent eight-set of K can contain at least five neighbors of v.

Let C be the independent set of b bare neighbors of v. If b=8, C itself violates that rule. If b=7, all 59 vertices of K outside C have an ordinary neighbor in C, as otherwise that vertex and C form a forbidden eight-set. Each uniquely contacted group (the vertices having one prescribed neighbor in C and no other) has ordinary independence at most one. Indeed two independent members would join six vertices of C in a forbidden eight-set. The group is contained in a triangle-free link, so it has at most two vertices. However there are at most 7·12=84 incidences between C and the outside, forcing at least 2·59−84=34 unique outsiders, more than the 14 permitted. If b=6, the vertices with no neighbor in C form a clique, since two nonadjacent ones would join C in a forbidden eight-set. There are at most three, leaving at least 57 of the 60 outside vertices covered. A uniquely contacted group has ordinary independence at most two, since three independent members would join C minus their common anchor in a forbidden eight-set. Its ambient link is triangle-free, so it has at most five vertices by R(3,3)=6. Yet at most 6·12 incidences force at least 2·57−72=42 unique outsiders, more than the 30 permitted.

Thus every no-free-14 graph of order 67 has at least two high-bare vertices.

## Two further deductions

If there are h high vertices, every vertex has at most eight low bare neighbors and every high vertex has bare degree at most h+7. This implies alpha≤10 when h≤2 by the maximum-anchor bare-degree table. If alpha=9 and h≤2, there cannot even be eight low bare neighbors of a vertex. All the 59−h other low vertices must have an ordinary neighbor in those eight anchors, or they make a maximum low nine-set with large bare multiplicity. The sum of degrees from the eight anchors to these vertices is at most 96, so at least 22−2h have a unique neighbor. Each unique group is an ordinary clique in a triangle-free link and has size at most two, contradicting the 16 available slots. For h=3 the same inequality forces equality and makes each of the eight low anchors lose exactly one degree to the high vertices.

If exactly two high vertices are adjacent and alpha=10, each maximum 10-set must include exactly one high anchor of bare degree nine by the bound B≥54. Take one such anchor v. Its nine bare neighbors C include the other high vertex and eight low vertices. If C extends to an independent ten-set, its B is at most 54 because it uses just one high, while its effective B−E is at most 47 from v's multiplicity nine. This contradicts the bound 54 on effective B. Otherwise C is an ordinary maximal nine-set with B≤49 and effective B−E≤42, and z≥58−(B−E)+1≥17. The basic packing calculation with the maximality credit permits effective B≤42 only at z=16. Contradiction in either case.

The two-high cases outside these deductions remain open.
