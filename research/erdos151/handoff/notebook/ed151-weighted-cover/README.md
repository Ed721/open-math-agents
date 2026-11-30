# Weighted blowups of templates on at most 38 labels

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Every independent blowup (G) of a (K_4)-free template (Q) on at most 38 labels has an ambient-free set of size at least (H(|G|)). Equivalently it has a triangle-free comparator of the same order and with independence number at most its free number. The proof uses only the integer profiles in the verifier, the inputs in [Base.md](Base.md), and the fact that a (K_4)-free graph of maximum degree eight has a red-blue edge coloring without monochromatic triangles.

Use the least-failure setup in [Base.md](Base.md). Let (k=eta(G)), (F) be an inclusion-minimal noncolorable core in the template with (fge21) labels, and (E=V(Q)\setminus V(F)). Each core label of weight (w_v) has ordinary core degree (a_v) and weighted core degree (d_v=sum_{uin N_F(v)}w_u). Write (W) and (W_E) for the weights of the core and its exterior. Then
[
sum_v d_v=sum_v w_v a_vge8W+2,qquad
sum_v(d_v-a_v)=sum_v(w_v-1)a_vge8(W-f).
]
Indeed (a_vge8), at least one (a_vge9) by the degree-eight coloring theorem, and the ordinary degree sum is even. The sum of nonnegative ordinary degree excesses is therefore at least two, and the weighted excess is at least as large.

## Exterior covering inequality

Let (U_E(j)) upper bound the total weight of any exterior subset whose induced blowup has free number at most (j). The verifier enumerates subhistograms of (E), keeps those whose exterior lower bound from [Base.md](Base.md) is at most (j), and takes their maximum total weight capped by (R(3,j+1)-1) where a usable Ramsey upper bound is available. The Ramsey cap follows by minimality of the original blowup. An induced free set is ambient free, which is the direction needed for all extensions below. Set (C(t)=W_E-U_E(k-t)).

A core label (v) and the exterior labels anticomplete to it give (d_vle k-C(w_v)), since its ambient weighted open neighborhood has weight at most (k). More strongly the entire core neighborhood (N_F(v)) is free in the ambient template. The exterior anticomplete to it has free number at most (k-d_v). Hence
[
C(d_v)lesum_{uin N_F(v)}(k-d_u).
]
Double counting first without weights and then after multiplying the inequality for row (v) by (w_v) gives
[
sum_v C(d_v)lesum_v a_v(k-d_v),qquad
sum_v w_v C(d_v)lesum_v d_v(k-d_v).
]
If a common upper bound (d_vle D_0) is known from the exterior threshold tests, the first inequality implies
[
sum_vigl(d_v(k-d_v)-C(d_v)igr)ge8(k-D_0)(W-f).
]
These tests do not assume any exterior incidence pattern beyond the histogram.

To upper-bound these sums, for every tested integer slope (sle0) the verifier takes the largest intercept of the relevant potential over each allowed integer (d_v). For the second inequality it does this separately by core fiber weight and uses (d_vlemin(D_0,k-C(w_v))). A common slope combines the intercepts with (s(8W+2)). Any bound below the displayed required lower bound excludes the profile. The method needs no assertion that an optimal slope is integral or included in the search.

## Nested high-degree capacities

For a weight threshold (b) in the exterior, let (B_b) be the available free-number lower bound in the exterior deck with weights at least (b). All core labels with (d_vge k-b+1) are anticomplete to that deck. Their induced blowup has free number at most (k-B_b) and so by minimality weight at most (R(3,k-B_b+1)-1) when a usable Ramsey upper bound is available. At each integer degree threshold the applicable weight capacity bounds the number of high labels by filling it with the lightest core labels. Summing these cardinality caps over all degree thresholds gives another upper bound on (sum d_v). Each count also respects the individual necessary bound (d_vle k-C(w_v)). The checker further retains the original one-deck test based on core-neighborhood averaging.

## Replay

Run `python3 verify.py` from this directory. The checker runs the new tests for (q=35,36) and asserts zero survivors. All smaller orders are covered by the base theorem. The cutoff check covers every (kge512) by the seed-23 lower and upper bounds in [Base.md](Base.md). Optionally run `python3 verify.py 37` for the next order. It leaves four cases at (k=14) and none at any other budget. No graph generation or external packages are required for this verifier.

## Final four profiles at order 37

Run `python3 verify.py 37` and then `python3 final37.py` with MiniSat available on PATH. The first command asserts the identities of all four remaining profiles. The second rules them all out by their exterior alone. Since each exterior has fewer than 21 labels, it has a good red-blue triangle coloring and therefore a triangle-free comparator at the same fiber weights. If the host free number were at most 14, its exterior comparator would have weighted independence at most 14.

For the indicated exterior histogram, the final test uses a Boolean variable for each possible comparator edge. On each triple a clause forbids all three edges. On each inclusion-minimal subset of total weight above 14 a clause requires some edge, giving weighted independence at most 14. Any overweight larger independent set would contain one of the tested subsets. Within the equally weighted labels other than the first vertex, the first vertex's neighbors may be listed first, so the optional ordering constraints preserve satisfiability. All four formulas are unsatisfiable.

## Order 38

Run `python3 verify.py 38 --show-survivors > profiles38.log`, followed by `python3 final37.py` and `python3 final38.py profiles38.log`. The order-38 scan leaves one profile at budget 13 and 70 at budget 14, with 57 distinct budget and exterior-histogram pairs. The SAT test excludes 56 pairs. For speed, it chooses a lexicographically largest comparator edge vector among permutations respecting weights. In particular no adjacent transposition within a weight class can improve it. The additional neighborhood clauses are redundant since every neighborhood of a triangle-free comparator is independent. They forbid a vertex from seeing any overweight set in full.

The sole remaining exterior has five labels of weight four and eight of weight three. The core has five labels of weight two and twenty of weight one. The budget is 14. A triangle-free exterior comparator (H) of weighted independence at most 14 has ordinary independence at most four. Every neighborhood in (H) is independent, so its maximum degree is at most four. The antineighborhood of any vertex has independence at most three, so (R(3,4)=9) bounds that antineighborhood by eight vertices. Since (H) has 13 vertices, it is 4-regular.

Let (h_x) count weight-four neighbors of exterior label (x) in (H). Its weighted comparator neighborhood is (12+h_x). This is contained in its ambient exterior neighborhood. Therefore its ambient weighted core degree is at most (2-h_x), by the ambient weighted open-neighborhood bound 14. Regularity gives (sum_x h_x=20). Since (w_xge3), the total weighted core–exterior crossing is at most
[
sum_{xin E}w_x(2-h_x)le 2cdot44-3cdot20=28.
]
Write (s_u) for a core label's actual exterior weighted degree. The weighted neighborhood covering inequality before replacing (s_u) by its upper bound gives
[
sum_v w_v C(d_v)lesum_u d_u s_ule14sum_u w_u s_ule392.
]
But every (d_vge8), (R(3,7)=23), and the core has weight 30, so the left side is at least (30(44-22)=660). This excludes the last profile.

## Unweighted consequence without a bounded template

The neighborhood covering inequality applies to an arbitrary (K_4)-free graph of order (n) with free number (k), whenever the comparison is known on the exterior anticomplete residuals at their budgets (k-d_v). Taking all weights one gives
[
n-fle rac1fsum_{vin F}igl(M(k-d_v)+d_v(k-d_v)igr).
]
Indeed the anticomplete exterior to (N_F(v)) has total order at most (M(k-d_v)). Substitute this bound in the covering inequality and sum.

For the order-67 budget-13 problem all needed residual budgets are at most five, so this is unconditional. For core degrees (8,9,10,11,12,13) the summands are respectively (57,49,38,27,14,0). Consequently a core of minimum degree 11 requires at least 40 vertices, and minimum degree 12 requires at least 53. More generally the full degree distribution must satisfy the displayed bound. No assumptions on ambient exterior edges enter this consequence.
