# Pairwise matching capacity of an independent pivot

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free with largest free set of size k and let z be a pure-bare vertex of degree k. Its neighborhood S is independent, and B=V(G)\(S∪{z}) is anticomplete to z, so every ambient-free set inside B has size at most k−1. For each x∈B let M_x be its nonempty bare-neighbor mask in S. Put a_x=|M_x| and let ν_x be its ambient nonbare degree. Masks of adjacent vertices are disjoint. The argument below applies to any Q⊆B.

For each anchor i∈S let X_i={x∈Q:i∈M_x}. These are independent. For a pair {i,j}, every triangle is excluded from X_i∪X_j since it is the union of two independent sets. The graph of its ambient bare edges is bipartite, between X_i\X_j and X_j\X_i; the overlap consists of isolated vertices. Its independence number is at most k−1. By König's matching theorem any maximum matching has size at least |X_i∪X_j|−(k−1).

Let B_0 be the graph of ambient bare edges on Q and d_0(x) its degree. Set
```
g(a)=binom(k,2)−binom(k−a,2),
U_x=union of M_y over y∈N_{B_0}(x).
```
Each x lies in exactly g(a_x) pair unions. Across chosen maximum matchings for all anchor pairs, x can be matched at most a_x|U_x| times: a matched pair consists of one label in M_x and one label in its paired bare neighbor's mask, and there is at most one match containing x for each such anchor pair. Hence
```
sum_x [g(a_x)−a_x|U_x|/2] ≤ (k−1)binom(k,2).
```
In fact replace the left side's pair-union lower demands by their positive parts, since each matching has nonnegative size independently. For a single pair {i,j} a stronger local demand is available simply by counting eligible endpoints on each side:
```
|X_i∪X_j|−(k−1) ≤ min(
  #{x∈X_i\X_j : j∈U_x},
  #{x∈X_j\X_i : i∈U_x}).
```
The same inequalities may be averaged with any nonnegative weights on anchor pairs. For fixed i an additional Hall-type expansion holds: for any ordinary independent I⊆Q\X_i,
```
|N_{bare}(I)∩X_i| ≥ |I|−(k−1−|X_i|).
```
Remove these bare neighbors from X_i and add I; their union is free as a union of two independent sets without bare conflicts. In particular when |X_i|=k−1 it must bare-dominate every outsider, and every ordinary independent such I admits distinct matching representatives in X_i.

## Weighted slack identity

Every ambient neighborhood is free, so ambient d_G(x)≤k. The pivot z is anticomplete to Q and at least a_x of x's bare neighbors lie outside Q in S. Thus d_0(x)≤k−a_x−ν_x. Expanding the preceding global bound gives the exact necessary inequality
```
sum_x [g(a_x)−(k−a_x−ν_x)a_x^2/2]
 + (1/2) sum_{xy∈E(B_0)} (a_x−a_y)^2
 + (1/2) sum_x a_x [sum_{y∈N_B0(x)} a_y−|U_x|]
 + (1/2) sum_x (k−a_x−ν_x−d_0(x)) a_x^2
 ≤ (k−1)binom(k,2).
```
Here the three corrections measure unequal mask sizes across bare edges, overlap of bare-neighbor masks, and unused bare degree budget. The identity uses sum_{xy} a_x a_y = (1/2)sum_x d_0(x)a_x² − (1/2)sum_{xy}(a_x−a_y)². Every correction is nonnegative. The bound uses no good-colorability assumption for B.

## Exact order-67 consequences

At n=67 and k=13, B has 53 vertices and the right side is 936. The uncorrected contribution of a vertex is
```
7a+3 + (a−1)(a−2)(a−3)/2 + (ν−8)a²/2.
```
Thus:
* If every residual vertex has ambient nonbare degree at least eight, the total number of bare anchor incidences is at most 111 in a putative failure. A total of 112 guarantees a free 14-set, regardless of the residual triangle components. Any size-four mask or above gives an additional positive charge, as does every degree above eight and each of the three slack terms. One can apply the same inequality to the active subset only, regardless of the number of other residual vertices.
* If all masks have size exactly two, then the uncorrected left side is 53+2 sum_x ν_x, so sum_x ν_x≤441, without any lower bound on the individual nonbare degrees. In the all-active case only 17 units of nonbare degree above eight are possible. There must also be at least 71 ambient bare edges within B: the sum of pairwise demands is 53·23−936=283, and each bare edge has exactly four eligible anchor pairs.
* In that same all-double-mask case, build a multigraph on S with one edge per mask. A pair has multiplicity at most two, by independent-set exchange. At a given anchor the incident masks form an independent set and must use at least as many distinct labels as edges, so at most one doubled edge can meet that anchor. Also no doubled edge can lie in a label triangle, because the three two-sets and the duplicate would give an independent four-set using only three anchors. The resulting simple mask graph has at least 47 edges on thirteen vertices and therefore contains a triangle. These are constraints on the remaining low-surplus regime.

The matching bound can be combined with the exact density/bootstrapping method from [the pivot notes](README.md). In particular if there are no singleton masks, all B vertices are active, and each nongood triangle–edge component of B has maximum component degree at most nine, then the H=14 comparison holds even if there are two nongood components. Their smallest critical supports are disjoint (a shared support vertex would require sixteen ambient neighbors) and each has order at least 21. With two components, let a count those seeded by one root and b those seeded by an edge as in [the bootstrap proof](../ed151-bootstrap/README.md), so a+b=2 and t=a+2b. Surviving vertices now have weighted cap 14 inside B, or 13 for at least 19b vertices of the second type. The cut contributes 8a+14b incidences within the chosen critical supports. If g_m is the joint deficiency function from Table 8 and s14 the minimum unit drop through 14, the lower charge is
```
(m−19b)g_m(14)+19b·g_m(13)+s14(8a+14b), m=53−t.
```
Its values for (a,b)=(2,0),(1,1),(0,2) are respectively 414,322,192, all positive. This uses the no-singleton condition, and one-component exclusions are already in the pivot notes. [Primary edge-density input](https://arxiv.org/pdf/1210.5826)

For three selected anchors, a vertex hitting two of them cannot lie in a triangle in their union: the remaining two triangle vertices require disjoint nonempty masks on the selected labels and there is at most one available label. Thus only one-hit classes can take part in a triangle there. This may help a three-class extension, but simply keeping the multi-hit vertices and two one-hit classes gives precisely a pair union and no improvement.
