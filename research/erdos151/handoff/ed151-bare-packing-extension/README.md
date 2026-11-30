# Extending the optimized bare-incidence packing bound

Let G be a K4-free graph with free number k. A bare edge is an edge in no triangle, and an ambient free set avoids all bare edges and all triangles. Write a for its ordinary independence number. Among maximum independent sets I, choose one maximizing the number z of outsiders with no bare I-neighbor. Let B be the sum of bare degrees in I. For each i in I, let p_i be the number of outside vertices whose only bare I-neighbor is i. The degree of every vertex is at most k because an open neighborhood is free.

## Parametric bound for free budget 13

For any n at least 67 and k at most 13, the [ordinary independence argument](../notebook/ed151-independent-alpha9.md) gives 9 <= a <= 13. We have

| Ordinary independence a | Lower bound on B minus 2(n-67) | Minimum count in I of vertices of bare degree at least six at n=67 |
|---:|---:|---:|
| 9 | 46 | 1 |
| 10 | 56 | 2 |
| 11 | 70 | 3 |
| 12 | 82 | 4 |
| 13 | 95 | 4 |

In the first two columns k can be treated as the upper bound 13, even when the actual free number is smaller. To prove the table, use the [order-67 proof](../ed151-n67-bare-packing/README.md) and its exchange inequality. With r=14-a, the nonnegative profile p has entries at most r and obeys

    sum_i p_i >= 2(n-a-z)-B.

The bound on the edge sum in the residual is the maximum of the published minimum for (4,5,z)-graphs, the elementary complement Turán bound, and the local degree bound given in the earlier note. The optimized exchange gives at most 2(a-D) outsiders with one ordinary I-neighbor, where D counts groups of size r. The exchange uses b_R(x) >= p_i for any outsider x with only one ordinary anchor i, and b_R(x) <= r-1 by independence of bare neighborhoods. Thus the lower bound on ordinary incidence in excess of z is max(0,z-2(a-D)). Both this term and the private group costs are independent of n at fixed a,z,p.

Drop the lower bound z >= n-a-B. Replacing B by B-2(n-67) gives exactly the order-67 inequalities with this relaxed residual interval. In the cases a=10 through 13 there are no numerical states below the stated thresholds. With a=9 and B-2(n-67) <=45 there are the same five pairs (z,e) as in the order-67 note. The earlier catalogue and tight packing eliminations apply word for word because their only inputs are (z,e,p) and the incidence costs.

For the last column, b(v) <= a holds because every bare neighborhood is independent. Thus if I has t exceptional vertices with bare degree at least six, B <= 5a+(a-5)t. This also quantifies the number of exceptions at any order by including the term 2(n-67).

Some direct consequences are:

- At order 67, if there is exactly one exceptional vertex w, then a=9 and every optimizing I contains w. At least 14-b(w) of its other eight anchors have bare degree five. In particular if b(w)=6, all eight nonexceptional anchors have bare degree five.
- At any order at least 68, the presence of at most two bare-degree-six vertices and no higher bare degrees suffices for a free 14-set. So does at most one exceptional vertex of bare degree at most seven.
- Maximum bare degree six suffices for a free 14-set at every order at least 72. At order 71, a hypothetical failure under this cap has a=9 and all nine optimizing anchors have bare degree six.

## Inactive vertices at ambient maximum degree 12

Assume n>=67, the free number at most 13, and ambient maximum degree at most 12. Let C be the union of all minimal edge-Ramsey core supports. Every vertex of C has at least eight nonbare neighbors and thus bare degree at most four. If an optimizing I contains t vertices outside C, then B<=4a+(a-4)t. The parametric bounds already imply t>=3 unless n=67 and a=9, and also imply t>=3 in that case unless B=46 and t=2. Equality makes both inactive anchors have bare degree nine and the other seven have bare degree four.

Thus at most two private groups have size five. The first-stage test leaves only:

| z | e | Sorted private profile |
|---:|---:|---|
| 16 | 32 or 33 | seven fours and two fives |
| 17 | 41 | one two, six fours, and two fives |
| 19 | 57 | three twos, four fours, and two fives |

In each complete catalogue, the number of vertices incident with at least min(p_i) edges with no internal triangle is too small to permit the requisite number of unique vertices. This uses the same catalogue refinement as in the cap-five theorem. Hence every optimizing I contains at least three vertices outside C. In particular, any degree-12 host of order at least 67 with all but two vertices in C has a free 14-set.

## Exact all-order comparison near the ordinary independence number

Write H(n) for the least independence number of a triangle-free graph on n vertices. If the maximum bare degree is at most five and a >= k-4, then k >= H(n).

For an assumed failure with k=13, use the earlier order-67 cap-five theorem. Smaller budgets are handled by the established comparison through H=13. For k in 14 through 19, the following are lower bounds on n in any failure. They arise by adding one to the order of the corresponding published triangle-free witness of independence at most k. [Witnesses and gluing arithmetic](../notebook/ed151-six-colors/README.md)

| k | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---:|---:|---:|---:|---:|---:|
| n at least | 74 | 82 | 92 | 95 | 106 | 111 |

For these budgets r=k+1-a lies between one and five. Use the same fiber costs and edge lower bounds, now with capacity (k-1)z minus the residual degree sum. All private profiles are excluded up to B=5a at the given minimum n. The numerical conditions are monotone in n and B, so this suffices for larger n and smaller B.

For k>=20, let a=k+1-r with 1<=r<=5. All but z of the outside vertices have a bare edge to I, so n<=6a+z. Also z<=R(4,r)-1 as every ordinary independent r-set in that residual would extend I. The five Ramsey values 1,4,9,18,25 give 6a+R(4,r)-1<=6k for each possible r. The signed witness/gluing bounds give a triangle-free graph on at least 6k vertices with independence at most k for every k>=20, completing the comparison. This argument leaves open the case a<=k-5 at these higher budgets.

## Replay

Keep this directory and the previous ed151-n67-bare-packing directory adjacent. Run python3 extension.py. The script imports the earlier catalogue and arithmetic checks without changing any of those files.
