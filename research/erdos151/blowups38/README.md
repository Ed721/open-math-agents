# Every independent blowup of a template with at most 38 vertices

Replace each vertex of a K₄-free graph on at most 38 labels by an independent set of any positive size. The resulting graph satisfies the exact Erdős 151 comparison. A fixed triangle-free envelope of extra bare pairs also allows arbitrary subsets of those pairs between the fibers, as described in [the base argument](Base.md).

Consider a least-order failure in this hereditary family. Write k for its free number, F for a minimal subgraph of the template whose triangles admit no good edge coloring, f for its order, and E for the labels outside F. The [base argument](Base.md) bounds the fiber weights and the total weight of F. The additional constraints below exclude the last four template orders. Write W and W_E for the total core and exterior weights, respectively.

For a core vertex v let a_v be its ordinary degree in F, d_v the sum of fiber weights over its F-neighbors, and w_v its fiber weight. Each a_v is at least eight. Some a_v exceeds eight by the degree-eight coloring theorem. Parity of the ordinary degree sum and positivity of the weights give

    Σ d_v = Σ w_v a_v ≥ 8W + 2,       Σ(d_v − a_v) ≥ 8(W − f).

The degree-eight result was independently replayed on the problem pin. [Proof provenance](../README.md)

## Covering the exterior

For every budget j, let U(j) upper-bound the total weight of any exterior subhistogram with induced free number at most j. Enumerate subhistograms, compare their guaranteed free numbers from the base proof, and cap the surviving weights by an available upper bound on M(j) = R(3,j+1)−1. The last bound uses least-order minimality. Put C(t) = W_E − U(k−t).

The weighted neighborhood of any core label v is free. Its F-neighbors have weight d_v and can be joined with any free set in the exterior anticomplete to those neighbors. Therefore at least C(d_v) exterior weight touches that neighborhood. Each u in the neighborhood can touch at most k−d_u exterior weight. Summing first over v, then with multiplier w_v, yields

    Σ C(d_v) ≤ Σ a_v(k−d_v),          Σ w_v C(d_v) ≤ Σ d_v(k−d_v).

For a common bound d_v ≤ D the first inequality gives Σ[d_v(k−d_v)−C(d_v)] ≥ 8(k−D)(W−f). The single label v can likewise be joined with the exterior anticomplete to it, so d_v ≤ k−C(w_v). For each tested nonpositive integer slope, the verifier maximizes the relevant potential minus slope times d_v over the allowed integer degrees to obtain a valid affine upper bound. Negative slopes use Σ d_v ≥ 8W+2. For the weighted inequality each fiber weight uses its own intercept.

For an exterior weight threshold b, let B be the free-number lower bound on the corresponding exterior labels. Every core label with d_v ≥ k−b+1 is anticomplete to those labels. Together these high-degree labels have total weight at most M(k−B) by least-order minimality. Fill this capacity with the lightest core labels to upper-bound their number. Summing these upper bounds over integer degree thresholds bounds Σ d_v. All tests use necessary conditions.

## The finite cases

From this directory, run the following commands with Python and MiniSat available.

```sh
python3 verify.py 38 --show-survivors > profiles38.log
python3 final37.py
python3 final38.py profiles38.log
```

The profile calculation excludes every template up to order 36. The uniform tail inequalities for k ≥ 512 are also asserted. At order 37 it leaves four exterior histograms at k=14. At order 38 there are 71 profiles and 57 distinct exterior-and-budget pairs. Each exterior has fewer than 21 labels. The Folkman lower bound therefore gives a good coloring there. Taking one color together with all bare edges gives a spanning triangle-free subgraph of the exterior whose weighted independence is at most k.

The SAT formulas ask for any triangle-free graph with those label weights and weighted independence at most the indicated budget. Triangle clauses exclude three simultaneous edges. Every minimal overweight set must contain an edge. The symmetry constraints choose a lexicographically maximal edge vector under equal-weight label permutations. The optional additional neighborhood clauses follow because each neighborhood is independent. MiniSat excludes all four order-37 histograms and 56 of the 57 order-38 pairs.

In the last case the exterior has five labels of weight four and eight of weight three, and the core has five labels of weight two and twenty of weight one. The exterior comparator has ordinary independence at most four. Its maximum degree is at most four, and each antineighborhood has at most eight vertices by R(3,4)=9. Hence it is 4-regular. For exterior x, let h_x be the number of its weight-four comparator neighbors. Its weighted comparator neighborhood is 12+h_x, so its ambient weighted core degree is at most 2−h_x. Summing with fiber weights, the total weighted core–exterior edge count is at most 2·44−3·20=28.

If s_u is the exterior weighted degree of core label u, the weighted covering inequality before relaxing the capacities reads Σ w_v C(d_v) ≤ Σ d_u s_u ≤ 14 Σ w_u s_u ≤ 392. Since d_v ≥ 8 and R(3,7)=23, the left side is at least 30·(44−22)=660. This excludes the remaining case.

## An order-67 constraint without a template bound

For a 67-vertex graph of free number 13, an anticomplete exterior to the core neighborhood of v has free number at most 13−d_v ≤ 5. The known small-budget comparison bounds its size by M(13−d_v). Setting all weights to one in the covering inequality gives

    67 − f ≤ (1/f) Σ [ M(13−d_v) + d_v(13−d_v) ].

For degrees 8 through 13 the summands are 57, 49, 38, 27, 14 and 0. If every core vertex has degree at least 11, the core needs at least 40 vertices. Minimum degree 12 forces at least 53.
