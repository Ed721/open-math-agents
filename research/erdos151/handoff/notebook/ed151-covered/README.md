# Maximum-independent-set coverage and bare independence

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Here a free set contains no bare edge and no triangle. A bare edge is an edge in no triangle. The claim that `alpha(G) = beta(G)` and maximum-independent-set coverage imply `alpha(B) = alpha(G)` is false even for connected K4-free graphs.

## Ten vertices

On labels 0 through 9, use edges 04,06,07,09,15,17,26,28,37,38,39,48,59,69. The only triangle is 069. In the bare graph there is exactly one independent 5-set, {0,1,6,8,9}, and there is no independent 6-set. Consequently every free set has size at most four. The ordinary independent sets {0,1,2,3}, {1,2,4,9}, {5,6,7,8} attain four and cover all vertices.

For a direct proof of uniqueness, let S = {0,1,6,8,9}. For the outsiders 2,3,4,5,7 the corresponding bare neighbor pairs in S are 68,89,08,19,01. Treat these pairs as edges of an auxiliary graph on S. They form the cycle 8–9–1–0–8 with a pendant edge 68. As 37 is bare, a bare-independent outsider set cannot select both pairs 89 and 01. Thus every nonempty bare-independent outsider set Y selects a nonempty forest in the auxiliary graph. The forest spans at least |Y|+1 vertices of S, all excluded from an independent set extending Y. Such a set has size at most four. The accompanying verify.py also checks the claims directly.

The n10.log census found 14 connected witnesses among 2,774,240 connected K4-free ten-vertex graphs with a triangle. Earlier independent enumeration reported zero examples through nine vertices. The least witness is connected since equality and maximum-independent-set coverage pass to components by additivity, and strict inequality for the bare graph passes to at least one component.

## Twelve vertices and an infinite connected regular family

Take C12 and add triangles on {2,6,10} and {3,7,11}. No new triangle uses two cycle edges since each chord joins vertices at cycle distance four. No triangle uses one cycle edge since the two chord components are vertex-disjoint and each has vertices congruent modulo four. Hence the only triangles are the two stated ones and the bare graph is C12. It has exactly two independent 6-sets, the alternating shores, since six positive cyclic gaps each at least two sum to twelve. Each shore contains a triangle. The ordinary independent set {0,2,4,7,9} and its translates by four and eight are 5-sets covering all vertices. Thus alpha = beta = 5 and alpha(B) = 6.

For even t at least four, arrange t copies on an outer cycle. Across each consecutive pair join corresponding copies of each of the six pure vertices P = {0,1,4,5,8,9}. The added edges are matchings across adjacent blocks and the outer cycle is triangle-free, so every triangle remains in one block. The graph is connected and 4-regular. The bare graph has alpha = 6t by alternating the two C12 shores across consecutive blocks. The free number is at most 5t by restriction to blocks. The following ordinary independent 5-sets occur in pairs whose intersections with P are complementary.

- {0,2,4,7,9} and {1,3,5,8,10}
- {0,2,5,7,9} and {1,4,6,8,11}
- {0,3,5,8,10} and {1,4,6,9,11}

The six displayed sets cover the block. To cover any prescribed vertex, choose a pair containing it and alternate the two choices around the outer cycle, with the appropriate phase at that block. This is an ordinary independent 5t-set. Hence alpha = beta = 5t, all vertices are covered, and the bare graph has alpha = 6t.

If alpha = beta and all vertices are covered, every nonisolated vertex has a bare neighbor. A vertex without a bare neighbor can be added to any ordinary independent set omitting it. Thus it belongs to every maximum ordinary independent set, which would leave any neighbor uncovered. The examples above satisfy this constraint and also have pure-bare vertices.
