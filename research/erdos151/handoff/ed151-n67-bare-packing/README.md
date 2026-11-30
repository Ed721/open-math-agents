# Bare-incidence packing from a maximum independent set at order 67

Let G be K4-free on 67 vertices and suppose its ambient free number is at most 13. A free set contains neither a triangle nor an edge lying in no triangle in G. Such edges are called bare. Every neighborhood is free, so every degree is at most 13. The [ordinary independence bound](../notebook/ed151-independent-alpha9.md) gives alpha(G) >= 9. For any maximum ordinary independent set I, write a = |I| and B for the sum of its bare degrees.

| a | Lower bound on B | Minimum number of members of I of bare degree at least six |
|---:|---:|---:|
| 9 | 44 | 0 |
| 10 | 54 | 1 |
| 11 | 69 | 2 |
| 12 | 82 | 3 |
| 13 | 95 | 4 |

In particular bare degree at most four globally implies an ambient free set of size 14 at order 67. With minimum degree eight in a minimal edge-Ramsey core, any vertex of bare degree at least six lies outside every such core. If a maximum independent nine-set lies wholly in the union of core supports, it contains at least eight vertices of bare degree five. Those vertices have ambient degree 13 and have degree eight in every minimal core that contains them.

For an arbitrary independent set, the same method gives lower bounds 41,51,67,81,95 for sizes 9 through 13. Thus even without maximality, the subgraph induced by vertices of bare degree at most four has ordinary independence number at most eight. The union of minimal Ramsey core supports has ordinary independence number at most nine, and every independent nine-set in that union has at least five bare-degree-five vertices.

## Packing inequality

Put r = 14-a. Let R consist of vertices outside I with no bare neighbor in I, and let z=|R|. For each i in I let P_i consist of vertices whose only bare neighbor in I is i, with p_i = |P_i|. Each P_i is independent because a bare neighbor set is independent. Moreover (I minus i) union P_i is free, so p_i <= r. Counting bare incidences at I gives

    sum_i p_i >= 2(67-a-z)-B,   z >= 67-a-B.

The ordinary independence number of G[R] is at most r-1, since each ordinary independent set in R joins I freely. Hence z <= R(4,r)-1. More generally, after discarding all vertices of R with an ordinary neighbor in P_i, an independent set of r+1-p_i residual vertices would join (I minus i) union P_i freely. Therefore for p_i >= 1,

    e_G(R,P_i) >= max(0,z-R(4,r+1-p_i)+1).

For p_i=0 use cost zero. The only Ramsey numbers used are R(4,j)=1,4,9,18,25 for j=1,2,3,4,5. [Formal proof of R(4,5)=25](https://drops.dagstuhl.de/storage/00lipics/lipics-vol309-itp2024/LIPIcs.ITP.2024.16/LIPIcs.ITP.2024.16.pdf)

By maximality of I, every x in R has an ordinary neighbor in I. Those edges are distinct from all edges to private groups. Thus

    sum_i e_G(R,P_i) <= 12z-2e(G[R]).

For an arbitrary independent I the right side can instead be bounded by 13z-2e(G[R]), by omitting the ordinary-neighbor credit. The weaker results above use exactly this substitution.

A lower bound on the residual edge sum is the maximum of three quantities. The first is twice the minimum number of edges in a (4,5,z)-Ramsey graph, since r<=5. The second follows from the residual minimum degree max(0,z-R(4,r-1)) for r>=2, by considering the nonneighbors of any vertex. The third is the complement Turán bound for independence at most r-1, increased by one edge if its equality graph contains a clique of size at least four. For r=1 the residual is empty. At orders at most nine the table used for the first quantity can be replaced by the complement Turán bound for independence at most four. At orders 10 through 24 use McKay's published complete extremal counts. [Ramsey catalogues and scope](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html)

For fixed a,z and prescribed sum p, the minimum total packing cost is a one-dimensional dynamic program over the a group sizes p_i in [0,r]. It is nondecreasing in the sum p by coordinatewise monotonicity. Evaluating at max(0,2(67-a-z)-B) therefore suffices. The first feasible B values from these necessary inequalities are 42,54,69,82,95.

## Eliminating equality B=42 for a=9

The only numerical state at B=42 is z=16, with required packing cost 128 equal to its available capacity. Thus G[R] has exactly 32 edges, and every x in R has exactly one ordinary neighbor in I. The unique (4,5;16,32) graph in the catalogue is 4-regular, and every edge lies in a triangle inside R. Hence R contains no host bare edge.

Each fiber of the ordinary I-neighbor map is a clique. Two nonadjacent vertices in one fiber would replace their common neighbor in I and enlarge I. The fiber lies in a triangle-free neighborhood, so it has at most two vertices. Consequently the residual edges forming triangles with an anchor in I are a matching of size at most eight. There are at most 16 residual triangles by 4-regularity. A 5-set in R unfit to join I therefore contains one of the at most eight matching edges or one of the at most 16 triangles. These cover at most

    8 * C(14,3) + 16 * C(13,2) = 4160 < C(16,5) = 4368

sets, a contradiction. This proves B>=43. The active-vertex counts in the table use B <= 5a+8t, where t counts vertices of bare degree at least six.

## Eliminating B=43 for a=9

At B=43, evaluation of the same packing inequalities leaves only (z,e) equal to (16,32), (16,33), (17,41), or (17,42). The minimum costs at z=16 and 17 are respectively 125 and 119. Thus the total ordinary incidence count from R to I is at most z+3 in the two smaller edge cases and z+1 in the two larger edge cases, by the original degree-sum inequality. The improved cap subtracts one for every extra ordinary I incidence above z. Delete the at most three or one vertices having more than one ordinary neighbor in I. Each remaining fiber still forms a clique of size at most two by the earlier argument. The resulting forbidden anchor-triangle edges again form a matching.

The verifier tight43.py uses every corresponding catalogue graph and every deletion set of the stated maximum size. It forbids every edge of R having no common neighbor in R, even if an outside witness renders the edge nonbare in the host. Other residual edges can still occur as anchor conflicts, and the verifier allows an arbitrary matching on them. For each deletion, list every five-set avoiding the forbidden edges and internal triangles. A matching that hits all listed sets can be sought by choosing an unhit five-set and branching on each of its edges disjoint from the matching already chosen. Failure of every branch certifies that every matching leaves some listed five-set. The result was

| z | e | Maximum deletions | Catalogue graphs | Deletion cases | Obstructing matchings found |
|---:|---:|---:|---:|---:|---:|
| 16 | 32 | 3 | 1 | 560 | 0 |
| 16 | 33 | 1 | 2 | 32 | 0 |
| 17 | 41 | 3 | 5 | 3400 | 0 |
| 17 | 42 | 1 | 226 | 3842 | 0 |

A deletion set smaller than the tested maximum can be enlarged artificially. The resulting valid five-set also works before the extra deletions. This proves B>=44 in the nine-set case.

## Reproduction

Place McKay's [extremal order-4 through order-23 archive](https://users.cecs.anu.edu.au/~bdm/data/r45extreme.tar.gz) and [order-24 catalogue](https://users.cecs.anu.edu.au/~bdm/data/r45_24.g6) adjacent to verify.py and run it with Python 3.10 or newer. Its checks include the complete catalogue's size and minimum edge count at 24, and the uniqueness, regularity, and nonbareness checks used at order 16.

- r45extreme.tar.gz SHA-256 9cfac9dbd1c209cfa342e5d5424df2a7a3fbb008ca00bf0a992e5bbe72f925b6
- r45_24.g6 SHA-256 83ca4028f206b2fa4315ef219b8c2c57c7835209673dd8183d8fb4353bd4fdd0

## Maximum bare degree five at orders 68 and above

The same inequalities hold with 67 replaced by the actual order n. For fixed a and B, feasible states can only disappear with increasing n. The independent-set lower bound alpha >= 9 holds throughout these orders. If the maximum bare degree is five, the arbitrary independent-ten bound already excludes alpha >= 10. For a=9, B <= 45. At n=68, B=44 has exactly the order-67 B=42 state, and B=45 has exactly the order-67 B=43 states, with identical residual degrees and ordinary-I excess limits. Those cases were excluded above. The verifier also checks that n=69 has no feasible numerical state with B <= 45, so all larger orders follow directly by monotonicity of the inequalities. Thus every K4-free graph on at least 68 vertices with ambient maximum bare degree five has a free 14-set.

## Maximum bare degree five at order 67

In a graph at order 67 with no free 14-set, every maximum ordinary independent set has size at least nine. If the ambient maximum bare degree is five, the arbitrary independent-ten bound above excludes size ten. We may therefore take a maximum ordinary independent set I of size nine. Choose I to maximize z among all such sets. The earlier arguments give 44 <= B <= 45 under the bare cap. In fact the following argument excludes B <= 45 for this choice of I even without the cap.

### Exchange inequality

Call x in R unique if its only ordinary neighbor in I is j. Replacing j by x leaves I independent and of size nine. The new residual contains j, because xj is nonbare and the old anchors were independent. It gains the entire P_j, because a vertex of P_j adjacent to x would make a triangle containing its bare edge to j. It loses x, and the old residual vertices having a bare edge to x. All other old residual vertices stay, and no other outsider enters, since it retains a bare neighbor among the unchanged anchors. Thus the exchange changes z by exactly p_j minus the number of ambient bare neighbors of x inside R. Maximality of z implies

    b_R(x) >= p_j.

Every ambient bare neighborhood is independent. Thus b_R(x) <= 4 since alpha(G[R]) <= 4. No unique vertex can point to a saturated group p_j=5. Each other j has at most two unique vertices in its fiber, as shown above. Writing D for the number of groups of size five, at most 2(9-D) vertices are unique. Their complement uses at least one extra ordinary I-incidence per vertex, beyond the single incidence per vertex allowed for in the previous packing bound. Consequently the sum of the private-group costs, plus max(0,z-2(9-D)), is at most 12z-2e(G[R]).

### Exhaustion

Evaluating this last condition together with the previous packing bounds gives no possibility at B=44. The entire list at B=45 is as follows. The notation p = (2,2,5 seven times), for example, specifies a sorted vector with nine entries.

| z | e | Number of private group size profiles |
|---:|---:|---:|
| 16 | 32 | 3 |
| 16 | 33 | 1 |
| 16 | 34 | 1 |
| 17 | 41 | 2 |
| 19 | 57 | 1 |

For the first, second, fourth, and fifth rows, enumerate every published graph at the indicated order and size. An ambient bare edge in R must have no internal triangle in R. Therefore a residual vertex is eligible to be unique only if its count of incident edges with no internal triangle is at least the smallest p_j. Use the number of eligible vertices to strengthen the bound on the number of unique vertices. All rows except (16,32) and (16,34) fail. Each of these two has only the private profile (2,2,5,5,5,5,5,5,5).

For (16,32) the catalogue graph has no possible bare edge in R. Hence all 16 vertices are multi-anchor, giving extra incidence at least 16. For (16,34) the exchange inequality and the seven saturated groups give extra incidence at least 12. In both cases this leaves at most 112 edges from R to all private groups combined. The seven saturated groups need at least 16 edges apiece from R, exhausting that budget. There is no edge at all from R to either size-two private group.

Since a graph of order 16 with independence number at most three has at least 35 edges by complement Turán, R has an ordinary independent four-set. Use that set, the two members of either size-two private group P_j, and I minus j. The resulting set of 14 is free. This contradiction establishes the order-67 claim.

Run cap5.py with the same McKay archive adjacent to it to verify the numerical profiles, the complete catalogue rows, and the final degree and independence equalities. The previous bounds B>=44 are replayed by verify.py and tight43.py.
