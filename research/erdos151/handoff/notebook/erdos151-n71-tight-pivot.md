# Exact pivot slack at a full degree-ten, 16-triangle center

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Use the order-71 setup and uniform pivot slack δ≥4 of erdos151-h14-order71-discharge.md. This note strengthens the neighbor-excess conclusion at a full degree-ten center with 16 core link edges from ξ≤4 to ξ≤2. The proof is local and uses only the pivot counting and exchange lemmas. It does not close all remaining surplus types.

The raw pivot budget is δ+ξ≤8. If ξ=4, δ=4 and every upper term is exact. If ξ=3, either δ=4 with one unit of upper slack, or δ=5 with exact upper terms. In all three cases the full ambient neighborhood consists of the ten-vertex core link and three isolates. An extra ambient link edge touching an isolate costs at least three units in the upper cost comparison. An extra edge between core anchors costs two. Also all anchor degrees are thirteen, since each degree deficit costs at least two. Each isolate has all its twelve exterior spokes bare. This is immediate at exact upper slack; at slack one, one nonbare exterior spoke would lie in a triangle with another nonbare exterior spoke, since the isolate's only neighbor within the center's closed neighborhood is the center itself.

Every isolate s and core anchor t therefore have an exterior vertex seeing both by bare spokes. Indeed the open neighborhood of s is an independent set of size 13 because all its edges are bare. The center lies in that set and has a nonbare edge to t. A vertex t could join the neighborhood freely unless it has a bare edge to one of the other vertices there. Each such cross pair consequently has a witness of cost at least four, and if it has a cost-four witness it is a two-bare vertex with no other anchor neighbors.

If e=0, every one of the 30 cross pairs has a two-bare witness, one distinct outsider per pair. If e=1, at most one pair lacks such a witness: a cost-five high outsider may have at most two bare spokes, covering at most one cross pair. If e=3 and all three highs have cost five, at most three pairs lack a cost-four witness.

## Counting a set of cross rows

Choose k core anchor labels with distinct representatives that can individually replace their own anchors, among ordinary private neighbors, unique cost-three representatives, dual cost-two representatives, and multi cost-three representatives assigned to one pivot. Choose some ℓ isolate representatives. If an isolate is ordinary, it may be used with any of those core representatives. If a chosen isolate representative is a unique cost-three one, only ordinary core representatives are used.

Whenever a chosen isolate–core pair has a two-bare witness, the two representatives are joined by an ambient bare edge. Otherwise after removing the pair of anchors, both representatives and the witness could join. Each representative individually joins, the witness misses both via the corresponding bare spokes, and one of the two reps is ordinary and sees no retained anchor. Thus a nonbare or absent edge between the two reps leaves the three additions free.

If a chosen isolate-representative row is complete on the k selected core labels, these core representatives are pairwise nonadjacent (both are bare neighbors of the same isolate representative). For each isolate row — even those without an isolate representative — and any two of its two-bare witnesses on the k labels, there is an off-diagonal bare adjacency from one witness to the other's core representative. Otherwise the two witnesses and two core representatives could join after removing the three anchor labels. The witnesses see only their two bare anchors, are nonadjacent via the shared bare isolate, and avoid their respective matched core representatives. The representatives individually join, are mutually nonadjacent, and no remaining mixed triangle is possible. These demanded edges are distinct for distinct row-pairs because the witness label and the off-diagonal representative identify the input pair.

Without any missing witness, the three rows demand 3·binom(k,2) edges, versus a core representative capacity of k(12−ℓ). Here each representative has at least one anchor edge and ℓ forced bare edges, before any demands. If one pair lacks a two-bare witness, and at least one selected representative row remains complete, the demands go down by at most k−1 and capacity goes up by at most 1. In particular the following choices contradict both complete rows and one missing label when ℓ≥2:

    (k,ℓ) = (8,3), (9,2), (9,3), (10,2), (10,3).

With no missing label the additional pairs (8,2), (9,1) and (10,1) also contradict. These bounds count only demanded edges incident to chosen core representatives.

## Slack four

Write q_I for missing ordinary private neighbors among the three isolates and q_T=q−q_I for missing ones among the ten core anchors. Recall δ=2q−L+e, L≤q.

For q=0 and q=1 saturated, the ordinary grid arguments of erdos151-h14-order71-discharge.md apply with one extra high outsider: cost-four counts at least 40 and 41 respectively versus 42 supports. For q=1 unsaturated, at least 43 outsiders have cost four, so at least 31 avoid the missing anchor. If E≤36 denotes the physical bare edges on 12 reps, there are at least g≥62−E ordinary grid edges. At E=36, this implies g≥26 and off-diagonal demand at least 2·26²/12−26>86 versus capacity 144−72=72. Smaller E gives g≥27, already impossible by the absolute grid bound.

For q=2 saturated, two unique representatives give at least 42 cost-four outsiders against 43 supports, while a dual representative gives at least 43 against 48. In the dual case the resulting collapsed grid has at least 37 labels after excluding the exceptional pair. If L=1 the unique representative leaves one unrepresented anchor and the one-missing argument still works. If L=1 uses a shared multi-cost-three representative, discard at most two pivot exceptions and count qualified covers; at least 42 cost-four outsiders remain against 48 supports, leaving at least 35 grid labels after excluding the exceptional pair. The collapsed grid quadratic from erdos151-h14-order71-discharge.md applies to totals at least 33, with real minimum over k at nrows=33 already exceeding 163, above the cap 143. For q=3 saturated and e=1, all unique representatives give at least 43 cost-four outsiders against 45 supports, while a dual and single give at least 44 against 49, thus at least 36 collapsed-grid labels after the three exceptions.

All other slack-four cases have e=0 and hence all 30 cross labels. Choose reps as follows.

- q=2, L=0: use the 10−q_T ordinary core reps and the 3−q_I ordinary isolate reps. With q_T+q_I=2, each choice contradicts the row bound.
- q=3, L=2 and q_I=0: the three isolates are ordinary. Beyond the seven ordinary core reps the total low deficit two supplies at least one physical core rep on a missing core label. Use k≥8. A dual supplies one, two unique or multi reps supply at least one as well.
- q=3, L=2 and q_I=1 or 2: use ordinary core and isolate reps, giving respectively (8,2) and (9,1).
- q=3, L=2 and q_I=3: the missing labels are isolates, so the two deficit units come from two unique cost-three reps there. Use (10,2).
- q=4 necessarily saturated. If q_I=0 choose at least eight physical core reps and all three ordinary isolates. The loss from dual collapse is at most two; the only many-to-many saturation option is a 4-cycle on missing core anchors, for which assigning its edge-users cyclically gives a distinct representative at every label. If q_I=1, there are at least nine physical core reps and two ordinary isolates. If q_I=2, there are at least nine physical core reps and one ordinary isolate. If q_I=3, all three isolate reps are unique cost-three, so use the nine ordinary core reps.

This eliminates all slack-four cases whenever the three isolates have all bare spokes.

## Slack five, exact upper budget

The upper equality and bare-isolate conclusions were already established for ξ=3 and δ=5. The ordinary/collapsed arguments handle q≤2 except q=1 unsaturated and q=2,L=0. Specifically q=0 has at least 39 cost-four outsiders on 42 supports. For q=1 saturated there are at least 40 on 42 supports. For q=2 saturated two singles or dual give at least 41 on 43 supports or 42 on 48 respectively. For q=2,L=1 a unique leaves one unrepresented anchor and ≥43 cost-four outsiders, giving the same one-missing contradiction as slack four. A shared multi leaves ≥41 qualified cost-four outsiders after two pivot exceptions, giving ≥33 collapsed-grid labels against 48 support slots and the one exceptional label.

For q=1 unsaturated, e=3,L=0, and at least 42 cost-four outsiders. If the unrepresented anchor is in the core link, it has at most ten exterior neighbors (its minimum link degree is two), so ≥32 cost-four outsiders avoid it and the ordinary grid is impossible. If it is an isolate w, the same dense ordinary grid calculation as at slack four forbids ≥31 cost-four outsiders avoiding w. Therefore there are exactly 42 cost-four outsiders, and all 12 exterior neighbors of w are cost four. All three high outsiders have cost five and none meets w. The w row is therefore complete, and at most three cross labels can be missing on the other two represented ordinary rows.

Choose the represented row missing the fewest labels. If it misses zero, use all ten ordinary core reps. They are pairwise nonadjacent. The demands from that row, the w row, and the other represented row, if it misses r≤3 labels, total ≥90+binom(10−r,2), versus capacity 120−10−(10−r)=100+r. This is impossible (at r=3 the bound is 111>103). If the better represented row misses one, use its nine linked core reps and both complete rows among them (the better row and w). The other represented row now misses at most two labels, say r≤2, giving demand ≥72+binom(9−r,2) versus capacity 108−9−(9−r)=90+r. Even at r=2 this is 93>92. The better row cannot miss two or more since at most three labels were missing in total.

For q=2,L=0, e=1, so at most one missing cross label. As in slack four choose ordinary reps. For q_I=0 and q_I=1, the pairs (8,3) and (9,2) handle one missing label. For q_I=2 the single ordinary isolate row has ten core reps. Either that row is complete and the one-label deficit elsewhere still contradicts, or it misses one pair and one drops that core label, giving three complete rows on (9,1), impossible.

The remaining cases q≥3 use the following choices; a cell (k,ℓ) denotes the preceding representative row bound. When e=1 at least two selected isolate rows are represented, so the single missing label cannot spoil them both. The cells with q_I=0 or1 may use nonordinary core reps only against ordinary isolate reps, as required.

| Case | q_I=0 | q_I=1 | q_I=2 | q_I=3 |
|---|---|---|---|---|
| q=3, e=0, L=1 | (8,3) | (8,2) | (9,1) | (10,1) |
| q=3, e=1, L=2 | (8,3) | (8,3) if the missing isolate is represented; (9,2) otherwise | (9,2) | (10,2) |
| q=4, e=0, L=3 | (8,3) | (8,2) | (8,2) | (9,2) |
| q=4, e=1, saturated | (8,3) | (9,2) | (8,3) | (9,3) |
| q=5, e=0, saturated | (8,3) | (8,2) | (9,1) | (8,3) |

To justify the choices, an isolate lacking a private neighbor can receive low deficit only through a unique cost-three representative. For q=3,L=1, if all missing are core, at least one physical core rep supplements the seven ordinary ones; if all missing are isolates, the one unique isolate supplements none. For q=3,L=2, if all missing are core, again one physical rep suffices. With q_I=1 either use the represented isolate with eight ordinary core reps, or both deficit units fall on core labels and give at least one additional core rep. With q_I=2 at least one of the two deficit units falls on an isolate; with q_I=3 both do. This gives the cells as displayed.

For q=4,L=3 and q_I=0, at least two physical core reps on distinct labels supplement the six private ones. If there is a dual, the third deficit unit gives a separate rep since dual pivots are exclusive. Otherwise three distinct cost-three outsiders each have a pivot, with no two using the same exclusive pivot and with multi-pivot outsiders allowing at least two labels. With q_I=1, at least two units of low deficit lie on core labels, giving one supplementary rep. With q_I=2 or3 there are respectively at least one or two unique isolate reps, which can be used against the ordinary core reps. For saturated profiles at most floor(q_T/2) labels are lost to dual collapse. All multi-cost-three cycles can assign users injectively to labels by orienting the cycle. Whenever there are nonordinary isolate reps in the saturated rows of the table, the selected core reps are all ordinary.

The remaining q=3 saturated alternative e=2 has ordinary grid size far above the cap, or at least 34 collapsed labels after exceptions. No q≥6 is possible. Thus exact upper-budget slack five is also excluded.

Consequently every full core-degree-ten center with 16 link edges has ξ≤2. In particular this eliminates two-χ3 high-five t16 types after the pair solver forces both recipients degree ten. For mixed h5 roles of graphs I?ABCfw^? and I?AEBbwN_, the lower degree bounds of the χ4 and χ3 roles already give ξ≥3, so these are also impossible. A separate mixed palette computation was run under the assumption ξ≤3 only; it gave universal extension in both cases as additional confirmation.
