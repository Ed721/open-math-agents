# Order 67, ambient degree twelve, partial reduction

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Assume β≤13 and write the same four-anchor star charge as in [the order-68 proof](ed151-degree12-H14.md). The comparison facts at 38–40 apply unchanged.

## Ideal stars at score thirteen

Every score≥13 star has all three ambient codegrees at least four, because a low leaf with nominal residual≥39 invokes common-base switching. A score≥15 gives a residual of size ≥41. At score14 a nominal 40-residual has no actives. At least two leaves have ambient codegree four or five, because each selected leaf has weight at least two, and at most one unit exceeds the minimum all-high score (four degree deficits, a list of three, three weights two). The no-overlap, variable-singleton, and unique-path-middle argument in the order-68 proof rules out such a leaf. Thus the actual score is at most thirteen. Score thirteen forces all anchors degree twelve, J=L of size three, and all ambient codegrees four or five.

A score-thirteen leaf of codegree four has at least three exterior core vertices. It cannot have four, because common-base switching only needs four exterior core vertices and nominal residual at least 39, regardless of the leaf's codegree. Hence it has exactly three and is core degree eight with core codegree four, by ambient codegree four and the core degree floor.

A score-thirteen leaf of codegree five has exterior ambient set Y and exterior core set X with |X|≥2. Fix the other deletion pieces. These pieces do not overlap, because an overlap would leave nominal residual at least 40 when varying the singleton in X, and an omitted member with another deletion would create residual ≥41, forcing selected variables to survive. Write D for the fixed union and S=Y∩D. If S is empty, any independent pair retained instead of a singleton gives a bad 40-residual containing the pair. Hence X is an edge. If |S|=1, retain a singleton of X outside S, giving an active bad 40-residual. If |S|≥2, retaining anything outside S gives residual≥41. Thus X⊆S, and retaining an element of X gives |S|−1 overlaps, so |S|=2. In all permitted cases |X|=2. Minimum core degree eight now forces core codegree five and core degree eight, impossible because a marked degree-eight link has maximum degree four. Thus all three score-thirteen leaves have ambient and core codegree four and core degree eight.

## Link filters

Use each ambient restricted link (the graph induced on the core neighborhood). It is marked. For a degree-twelve center its baseline score cannot exceed nine. A baseline-nine witness must have size-three J=L with all three link degrees four. In a baseline-eight witness, J cannot have size ≥5, because then J minus the three leaves gives two nonadjacent active vertices in a residual of size ≥38. The comparison rules forbid that pair at each of orders 38–40. Also at baseline eight the selected three link degrees cannot all be at most three. Actual score is at least twelve. Actual score thirteen would require upgrading all three low link degrees to ambient codegrees at least four, which raises the score by at least three. Thus actual score is twelve and all three low codegrees are exact. At nominal residual38, pairwise exterior disjointness follows from fixing omissions at two leaves and invoking 39-switching at the third, just as in the order-68 proof. This retains a nonadjacent active pair in a bad 38-residual, again impossible.

A center of ambient degree at most eleven has actual score at most twelve (as score thirteen requires degree twelve). Its baseline score is at most seven, and every baseline-score-seven witness with three selected degrees at most three is forbidden by the same 38 argument. Thus every center of ambient degree at most eleven and core degree at least nine has negative surplus.

## Finite outcome for degree-twelve centers

Run `geng -qtd2 q lo:hi` for q=9..12, lo=ceil(3q/2), hi=floor(q²/4), with output streamed to the compiled [C++ filter](checks/ed151-d12-n67-filter.cpp). Pass the resulting file to [the marked and simultaneous-star checker](checks/ed151-d12-n67-audit.py). The replay is in [n67-audit.log](checks/n67-audit.log).

The score-nine ambient restricted links with an ideal triple are all ruled out by universal simultaneous edge-color extension on the center and three independent leaves. For each leaf, its degree-eight core link has codegree-four central position, so use exactly the three marked palettes listed in the order-71 simultaneous-star check. If the ambient restricted link at the center contains extra edges, allowing arbitrary additional precolors only strengthens the extension claim, and all four common-neighbor edges corresponding to each ideal leaf belong to the core by the degree argument above. The output shows 12 tested ideal triples across 11 marked link isomorphism types, with zero failing central precolorings. This eliminates score thirteen at every nonnegative-surplus center.

Among the remaining nonnegative-surplus ambient restricted links, there are 11 and 1 marked types at q=9 with 14 and 15 edges, 71 and 9 at q=10 with 15 and 16 edges, and 6 at q=11 with 17 edges. No such type has q=12. These are local necessary conditions, and the remaining types still allow positive-surplus centers.
