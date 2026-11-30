# Recovering and checking the R(3,14) ≥ 67 witness

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

The primary source is [Aluarium's 31 March 2016 article](http://aluarium.net/forum/wiki-article-17.html) under the account Галл. The survey attributes the result to M. Kolodyazhny. The ordinary HTTP source serves the graph; the HTTPS endpoint has a self-signed certificate. The Internet Archive snapshots dated 2022-01-21, 2024-12-31 and 2025-02-20 give exactly the same matrix. The modern independent sources are the [Radziszowski survey, revision 18](https://www.cs.rit.edu/~spr/ElJC/sur.pdf) and the [Leaps in Bounds attribution](https://leapsinbounds.org/constants/ramsey-3-14/). Leaps in Bounds had not yet attached this verified witness when checked.

Under the heading R(3,14), extract the next 66 lines of 66 binary characters from the author page, one row per line, with 1 denoting red adjacency. The checked artifact is `kolodyazhny66.matrix`, SHA-256 `4822346058be0da9b49a645d8ebb53986b998cb545647aa673bff080d9139980`. It forms a simple undirected triangle-free graph on 66 vertices with 420 edges and degree multiset 11 twice, 12 fourteen times, and 13 fifty times. C++ verification found 1,470,018 search branches in a complete monotone independent-fourteen search, none succeeding. The explicit 0-based independent thirteen-set is {0,1,2,7,9,11,13,15,19,27,30,47,62}. Thus R(3,14)≥67. Induced subgraphs rule out H(n)=14 for every n≤66.

Reproduce on Linux via `g++ -O3 -std=c++20 check66.cpp -o check66 && ./check66 < kolodyazhny66.matrix`. The checker validates size, diagonal, symmetry and 0/1 syntax before excluding triangles and independent fourteen-sets. It uses unsigned 128-bit masks and takes each vertex in increasing order; the branch on a chosen vertex drops its neighbors and reduces target size by one. The run on the original test machine via the original runner is `r314-check.log`.

## Lean feasibility

`Ramsey66Native.lean` imports Lean's bundled Std only. It typechecks the semantic soundness of a finite list search for every ordered sublist and proves no independent fourteen in the explicit instance. This ran in 8.3 seconds on Lean 4.19.0. The reflection check uses native_decide and depends on Lean.ofReduceBool. Direct kernel List evaluation did not complete within 100 seconds, the one-shot BitVec/bv_decide attempt did not complete within 80 seconds, and a Nat-bitset rewrite did not reduce to a Boolean in the kernel. Neither failure affects the native semantic theorem or the separate C++ check. This is not yet a kernel-only graph certificate.

## Searches for an improvement

- Fixed-host 66→67 extension gave UNSAT. Each possible attachment must be independent and meet all 69,092 independent thirteen-sets. Old vertices of degree 13 cannot be in an attachment, leaving only 16 possible endpoints.
- Delete each possible old vertex and add two new ones over the fixed 65-vertex host. Each new neighborhood must hit all old independent thirteen-sets. The pair must have disjoint neighborhoods if adjacent, or hit all old independent twelve-sets by its union if not. The graph’s old residual degree bounds impose the stated further capacity restrictions. CaDiCaL returned UNSAT in all 66 cases.
- Delete one old edge and add a vertex. The only three edge deletions preserving alpha≤13 all failed the independent attachment search.
- Replace two old vertices with three new ones. Tested the 48 pairs exposing the most available old endpoints, with all three triangle-free patterns on the new vertices (0, 1 or 2 edges, up to labeling). All 144 formulas were UNSAT. This is a bounded subset of all 2,145 old pairs.
- An exact triangle-free circulant scan at each order 67–76 found no witness among 74,083 maximal/capped distance sets modulo the multiplier units. Triangle-freeness is checked on the cyclic neighbor set at 0. A putative witness must have degree at most 13, so maximalization within the allowed distances loses no successful graph. For alpha, cyclic translation reduces the search to independent sets through 0. The run is `r314-circulant.log`.
- Direct vertex deletion to at least 67 vertices from Kolodyazhny's original (3,15;73) and Fabio Furini's (3,15;72) circulant was UNSAT. The SAT loop adds clauses for up to 800 independent fourteen-sets at each failed candidate. For Furini's (3,16;78) circulant the exact search reached its solver cap, so there is no negative result for that seed. Data for the two Furini circulants comes from the [witness data](https://fabiofurini.github.io/ramsey-number-lower-bounds/assets/witness-data.js?v=6a4ed0960648), using the complement of the supplied red distances. The original order-73 graph uses the matrix under the R(3,15) heading of the Aluarium article; its SHA-256 is `457f9d54d8a949b3172af080da0b80eface1c510ae22a87344ee9476ed6abd33`.

The SAT search logs store solver results rather than standalone UNSAT certificates for these exploratory extensions. No graph on 67 or more vertices was found in the completed searches.

## Independent UNSAT certificate

`witnessSAT.py` builds a separate DIMACS encoding. Boolean variables mark selected vertices, edge clauses forbid selected adjacent endpoints, and an exact sequential threshold counter enforces at least 14 selections. The counter is initialized false on the empty prefix for every positive threshold. Its recurrence is `s(i,j) <-> s(i−1,j) or (select(i) and s(i−1,j−1))`, with threshold zero constantly true. CaDiCaL generated a textual DRAT proof in 3.8 seconds, and drat-trim accepted it in 7.0 seconds with 0 RAT steps. Keep the 53 MB LRAT conversion separate from the tiny portable matrix and exact brancher.

The three proof artifacts are on the original test machine under `/tmp/ramsey-audit-ed/witnessSAT.{cnf,drat,lrat}` and have SHA-256 digests in that order:

    457662b4917c9bb172a363c8b9e39a0ed911110a7e54598c0503558708ba5361
    3e55a72959144873a0971e32209516481abbc8232c2b6c53efb3ac5681e377cf
    7e3da7fced64b24169b265f8f04174079b9eb31f81caca1cccbaebb9913c93e5

The converted LRAT was independently accepted by the original lrat-check implementation in 1.1 seconds. Lean's Std LRAT checker also accepted all 195,428 actions in 3.4 seconds via `ReplaySAT.lean`, after densely renumbering the clause additions with `compactLRAT.py` (Lean's checker treats additions as appends). Its checker-soundness theorem has only standard axioms. The instance verdict here is an IO replay; it is not a definitional-reduction proof of the instance.

In the bounded delete-and-add repair over the 73-vertex seed, the formula permitted deletion of up to six vertices and arbitrary additional edges among the remaining vertices, subject to triangle-freeness and final maximum degree 13. A lazy loop rejected eight candidate models with 6,400 independent-fourteen cuts before a solver call timed out. This attempt produced no witness and gives no exclusion for that repair space.
