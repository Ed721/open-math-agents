# Order 71 with at most one heavy vertex

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Assume H(71)=14, and use the reciprocal private-pivot inequalities in [Reciprocal.md](../../../residual14/Reciprocal.md). A K4-free graph on 71 vertices with at most one vertex of weight d+b>20 has a free set of size at least 14. This does not require triangle minimization or any special classification of the exceptional vertex. The no-exception case follows from the prior weight-20 bound.

Suppose β≤13, so every ambient degree is at most 13. Choose a minimal non-edge-colorable core F, and discard isolated vertices of F. Put a(v)=d_F(v), ν(v)=d(v)−b(v), ε(v)=13−d(v), t(v)=ν(v)−8 on core vertices, and K_v=2t_F(v)−3a(v), with t_F the core triangle count at v. Every core vertex has a≥8, and at least one has a≥9 by the degree-eight coloring theorem. Seymour's inequality gives Σ K_v≥0. Every core vertex of core degree eight has K_v≤0 by the marked link bound. Existing order-71 local bounds give K_v≤0 at ambient degree at most eleven, strictly if a≥9. Every core link is triangle-free and nonbipartite: otherwise its bipartition would restore the center spokes in a good coloring of F minus the center. In such a link of order a, every independent set has size at most a−3, since it misses at least three vertices of an odd cycle of length at least five.

Let u be the unique vertex with w(u)=d(u)+b(u)>20 and e=w(u)−20≤6. Every core vertex has weight at most 18, so u is outside F. Call a core center exposed when it is adjacent to u, and put e_v=e at exposed centers and zero otherwise. For each center its noncore neighbors have total 26−w at least six times their count minus e_v. The existing reciprocal inequalities give, for full (degree 13) and degree-12 centers respectively,
```
K_v ≤32−5a−2 sum_(s∈N_F(v)) ε(s)−R_v+ℓ_v+e_v,
K_v ≤52−b−5a−2 sum_(s∈N_F(v)) ε(s)−R_v+e_v,
R_v = sum_(s∈N_F(v)) t(s).
```
Here ℓ_v counts nonbare private-anchor mismatches. Each core label can supply at most one, and the number on noncore labels is at most ν(v)−a(v)=t(v)+8−a(v), since each counted spoke is nonbare.

## Take some core terms directly from their links

For the centers called discarded here, keep their K_v in Seymour's sum and use a direct nonpositive bound, bypassing their reciprocal inequality and its reserve.

1. Discard every exposed full center with t=0. It has a=8 and is in the bare neighborhood of u: all its nonbare neighbors are already in its core neighborhood. Thus these discarded full centers are independent and anticomplete to the rest of N(u). Use K_v≤0 directly.
2. Discard every degree-12 center of core degree eight, again using K_v≤0.
3. Discard every degree-12 center s of core degree nine with six discarded full core neighbors. Here the six form an independent set A in the nonbipartite triangle-free nine-link. The other three labels cannot be independent, since the whole link would then be bipartite. Nor can they span a two-edge path: each label in A can then see the middle or the endpoints, but never both the middle and an endpoint. This again partitions the link into two independent sets. The other labels therefore span exactly one edge, and an A label can meet at most two of them. The link has at most 1+12=13 edges, so K_s≤2·13−3·9=−1 directly.

## Remaining degree-12 terms

In the degree-12 inequality the negative core degree-deficit sum is at most −2a plus twice the number of full core neighbors. Cancel the +2 on each edge to a nondiscarded full center against that center's −2ε term at this degree-12 neighbor. If q is the number of discarded full core neighbors, the pre-reserve bound at a remaining degree-12 center is
```
52−b−7a+2q+e_v.
```
At an exposed center q=0 because the discarded full set lies in the bare neighborhood of u. Hence this bound is negative by a≥9 and e≤6. At an unexposed center q≤a−3 because the discarded full set is independent in the core link. If a≥10 this gives at most 46−b−5a<0. If a=9 then q≤5 because of rule 3, again giving a negative value. These bounds are strict before any reserve is used.

## Remaining full terms

At each nondiscarded full v let h be its number of nondiscarded core neighbors of ambient degree at least 12, j its number of discarded full core neighbors, l its number of discarded degree-12 core neighbors, and L its number of core neighbors of ambient degree at most 11. Thus h+j+l+L=a. Each high label contributes at most one mismatch. At a discarded degree-12 label its −2ε debit stays, so with the possible mismatch it contributes at most −1. Each low label has debit at least four and possible mismatch at most one, leaving at most −3. Noncore mismatches contribute at most t+8−a. With the above cancellations, obtain
```
K_v ≤40−5a+t+e_v−2l−4L−R_v.
```
A full source v may draw up to t(v) from the particular reserve summand at each of its h nondiscarded high core neighbors. These summands are distinct for different sources, even at the same recipient.

At an unexposed full degree-eight source the pre-reserve bound is at most t. If h>0, pay any positive contribution at one recipient. If h=0 then j≤a−3 because those neighbors are independent in the nonbipartite link, hence l+L≥3 and the bound is at most t−6<0. At a≥9 the pre-reserve bound is nonpositive since t≤5. It can tie only when a=9, t=5, l=L=0. Then h≥3 by the same independent-set argument, and one unit of the reserve gives strictness.

At an exposed full center t≥1 because all exposed full t=0 centers were discarded. Also j=0 by anticompleteness to the discarded full set. Thus the pre-reserve bound is at most t+e+40−7a+2h. If h=0 it is negative by a≥8, e≤6 and t≤5. Otherwise it is strictly below the available h t units:
```
ht−(t+e+40−7a+2h) ≥7a−41−h−e ≥6a−41−e ≥1.
```
Pay across its h available reserves to make this term strict.

All bounds are now nonpositive after the payments, and all terms of core degree at least nine are strict, including the special discarded degree-12 terms. Since some such core vertex exists, Seymour's sum is negative, a contradiction.

## Several exceptional vertices with separated core incidences

The same proof allows several vertices of weight above 20 under the following sufficient conditions on one chosen minimal core F. Call a center exposed when it sees any exceptional vertex, and let e_v be the sum of all positive weight excesses of its neighbors. Require e_v≤7 at each exposed center of ambient degree twelve or thirteen. The set D of exposed full centers with t=0 must be independent in F and have no F-edge to any other exposed core center. This suffices because it supplies all uses of independence and anticompleteness in the proof. The last reserve margin can be zero at a=8 when e_v=7, which is harmless; it remains strict whenever a≥9, and the degree-12 exposed bound is still negative. For example, it suffices that the union of the exceptional vertices' core neighborhoods be independent in F and that the local excess cap hold.

Arbitrary multiple exceptions are still open. In a general order-71 counterexample there must now be at least two exceptional vertices.

## Local numerical certificate for overlapping exposures

The same proof handles some overlapping neighborhoods without requiring that the full exposed set is independent. Keep D as the full exposed centers with t=0 and discard them, together with degree-12 core-degree-eight centers and degree-12 core-degree-nine centers having six D-neighbors. Assume D is independent in F so the latter have K≤−1 by the nine-link argument.

For a nondiscarded degree-12 center it suffices that
```
e_v + 2|N_F(v)∩D| ≤ 7a(v)+b(v)−53.
```
This is precisely strictness of its local pre-reserve bound. For an exposed nondiscarded full center (thus t≥1), a sufficient condition is e_v+|N_F(v)∩D|≤6. To check it put j=|N_F(v)∩D| and write the same bound as
```
40−5a+t+e_v−2l−4L ≤ 40−7a+t+e_v+2h+2j.
```
When h≥1 the reserve margin is at least a−j−1−e_v. Indeed with l+L≥0,
```
ht−(40−5a+t+e_v−2l−4L)
  ≥ h−1−40+5a−e_v+2l+4L
  ≥ 6a−41−j−e_v,
```
using h=a−j−l−L. This is at least one. When h=0, combine j≤a−3 (independent D in a nonbipartite link) and e_v+j≤6 to obtain
```
40−7a+t+e_v+2j ≤48−6a ≤0,
```
strict at a≥9. Ordinary full centers are handled as before. This gives a mechanical sufficient test for a chosen minimal core and multiple exceptional vertices, even when exposed centers have edges between them.

For two nonadjacent pure-bare exceptions u,w, every anchor of u and of w is ordinary (weight at most 20). The bare-mask count therefore bounds the number of active neighbors of each by 6,4,3 at their respective degrees 11,12,13. To see this, let k=d(u), and A be the total bare-trace incidences from the 70−k outsiders into the independent N(u). An empty trace allows at most 8,3,0 outsiders for k=11,12,13, respectively, by combining an independent set of such outsiders with N(u) and using the small K4-free Ramsey bounds. A singleton trace has multiplicity at most 14−k, since its outsiders are independent and can replace its one anchor. This gives A≥69,86,101 respectively. Each ordinary anchor has bare degree at most 10 and each active core anchor at most five. One unit goes to u at every anchor, so if p anchors are active, A≤9k−5p. These bounds make it possible to test the local numerical criteria from a very small number of core exposures. They do not alone force these criteria for arbitrary two exceptions.

## Exact two-exception theorem at weights (21,21) or (21,22)

The order-71 comparison also holds for two exceptional vertices with excesses p=1 and q∈{1,2}, without any hypothesis on their adjacency, pure-bare status, or how their core neighborhoods overlap. Keep the notation above with e_v the sum of the exceptional excesses seen by v. Call a full exposed core-degree-eight center with t=0 delicate. Its edges to any exceptional vertices it sees are bare. Therefore two delicate centers sharing an exceptional neighbor cannot be adjacent, and an exposed center cannot be adjacent to any delicate center sharing an exception with it.

Discard all degree-12 core-degree-eight centers. For each delicate center v, use either of these options to keep it:
* A degree-12 core neighbor of core degree at least nine with t(s)≥e_v.
* A full core neighbor with t(s)≥e_v+1.

If at least one option is available, choose one such neighbor s and earmark e_v units from its summand in R_v. Otherwise discard this delicate center and use K_v≤0. No other centers are discarded. The kept delicate center's pre-reserve expression is at most e_v (a=8, t=0), so its earmarked summand pays everything. A full source chosen by a delicate neighbor still has at least one unit left at that neighbor. No two delicate recipients use the same ordered reserve summand.

Formalize the remaining payment checks as follows. A source's exposure kind is none, first exceptional vertex, second exceptional vertex, or both. Let its own overhead be e=0,p,q,p+q respectively. The collection C of possible overheads of its delicate neighbors is respectively {p,q,p+q}, {q}, {p}, or empty. This is the bare-neighborhood anticompleteness observation.

At degree 12, remaining sources have a≥9 and t=4−b≥a−8. Any discarded full neighbor must have overhead >t, or would have been kept by this degree-12 source. If no member of C exceeds t, the discarded count is zero. Otherwise all delicate neighbors with overhead >t share one exceptional vertex. Indeed t≥1, so for the unexposed kind the only possible subsets lie among the larger exception's singleton or the double exposure, and the exposed kinds each have at most one candidate type. Thus q_v≤a−3 by the independent-set bound on the nonbipartite core link. Substitute the appropriate cap in 52−b−7a+2q_v+e, which is strictly negative for every a≥9 and t∈[a−8,4]. This step is included in the checker below.

At a full source with t≥1, reserve available at each surviving high neighbor is at least
```
v_cap = t − max({s∈C:s≤t−1} ∪ {0}).
```
Only kept delicate neighbors can have preempted its summand for their own overhead, and their own rule guarantees that their payment uses at most t−1. Any discarded full neighbor has overhead at least t, or would have been kept by this full source. If C contains no such overhead, j=0. If the source is unexposed and t=1, the discarded full neighbors lie in the union of two independent groups, so cannot exhaust the nonbipartite core link and j≤a−1. In every other case with any eligible dropped neighbors, they share one exceptional vertex, so j≤a−3. These bounds use only that p=1, q≤2 and there are two exceptional vertices.

With h=a−j−l−L as in the single-exception proof, the nonnegative demand, including an extra unit of strictness when a≥9, is
```
max(0,40−5a+t+e−2l−4L+1_{a≥9}).
```
It is at most h v_cap in all anchor types and admissible integers. The exact short enumeration [order71-two-light-check.py](order71-two-light-check.py) checks a=8..13, t=1..5 with t≥a−8, and every split into h,j,l,L consistent with these proved caps. At an unexposed full center with t=0, a=8 and no payment is needed. Kept delicate centers and discarded centers were handled above. As before all ordered reserve credits are disjoint, and some term of core degree at least nine is strict. This yields the contradiction to Seymour and the exact result.

## Neighborhood expansion for a cluster of pure exceptions

If A is any ordinary independent set of r pure vertices, the anticomplete remainder has 71−r−|N(A)| vertices. Whenever a verified Ramsey upper U for R(3,14−r) is at most 66, the earlier comparison gives a free (14−r)-set if this remainder has at least U vertices. Thus a counterexample forces
```
|N(A)| ≥ 72−r−U.
```
For r=3,4,5 this gives lower bounds 19,27,31 using U=50,41,36. In particular for any heavy pure center x of degree d∈{11,12,13}, there is at most one other heavy pure center y satisfying |N(y)\N(x)|≤floor((18−d)/2). If two existed, all three would share neighbors pairwise and therefore be independent (an edge incident to a pure center cannot have a common neighbor). The union of their neighborhoods would have at most 18 vertices, contrary to the r=3 bound. This in particular disallows triple heavy false twins, without using any assertion about the actual consecutive Ramsey gaps.
