# Reciprocal private pivots at order 71

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Assume G is K4-free of order 71 with β(G)≤13, where a free set avoids ambient triangles and ambient bare edges. Write d(v) for ambient degree, b(v) for bare degree, ν(v)=d(v)−b(v) for nonbare degree, and ε(v)=13−d(v). Every open neighborhood is free, so ε≥0. Let F be a minimal triangle-Ramsey core, a(v)=d_F(v), and let t_F(v) count its triangles at v. On its support W, the minimum core degree is eight. Every marked degree-eight link has at most twelve edges, and an all-degree-eight core is colorable. Seymour's count says that Σ_{v∈W} K_v≥0, where K_v=2t_F(v)−3a(v).

## Exact reciprocal bookkeeping

For a center v of degree thirteen, put S=N_G(v) and let c be the weighted outside cost, counting each spoke into S once and each bare spoke an extra time. The standard pivot profiles give cost at least 4·57−13−p_v=215−p_v, where p_v is the number of private pivots. A private pivot is a label s∈S with an outsider x satisfying N(v)∩N(x)={s} and xs bare. Such an outsider exists at most once for any label s, by the ordinary pivot interchange. A private gives deficit two, and each label without one gives deficit at most one.

If vs is nonbare then x cannot have degree thirteen: otherwise v joins N(x), because its only neighbor in N(x) is s and vs is nonbare. Let ℓ_v count the private pivots at such nonbare labels (they each have a distinct outsider x of positive ε), so p_v≤b(v)+ℓ_v. As the exact crossing count is Σ_{u∈S}(d(u)+b(u))−d(v)−b(v)−2t_G(v), this gives
    2t_F(v)+Σ_{u∈S}(ν(u)+2ε(u)) ≤110+ℓ_v.

Degree twelve uses the one-slack pivot profile bound from the H=15 notes. Around S of size twelve it allows group loss at most 48 and untouched-compatible loss at most eight. Its lower crossing cost is 4·58−48−8=176. Consequently at degree twelve
    2t_F(v)+Σ_{u∈S}(ν(u)+2ε(u)) ≤124−b(v).

A mismatch counted by ℓ_v at a nonbare anchor s corresponds to v→s labeled by a nonfull clone x with xs bare and N(v)∩N(x)={s}. For fixed (s,x), all such v are in N(s), and hence free. They are anticomplete to N(x) minus {s}, by their unique common-neighbor condition, and disjoint from that set (private clones lie outside N[v]). The open neighborhood of x minus s is itself free. Their union is therefore free, giving at most 14−d(x)=ε(x)+1≤2ε(x) such v. This bound needs no regularity and uses simultaneous addition, not a pairwise estimate.

Consider all mismatch arcs whose s is a core neighbor of ambient degree twelve or thirteen. Charge each to s using its neighbor x and the term 2ε(x) in the crossing inequality at s. Since xs is bare, x is not a core neighbor of s. The preceding multiplicity bound makes all these charges simultaneously payable. If instead s is a core neighbor of ambient degree at most eleven, pay the mismatch directly from 2ε(s) at its source v; there is at most one per label. All remaining mismatches at a source v involve noncore labels of v and there are at most 13−a(v) of them.

## Consequence for graphs with few low nonbare-degree spokes

Put g(u)=max(0,8−ν(u)), and let W_j consist of active core vertices of ambient degree j. For degree-thirteen active v the reciprocal formula, using ν≥8−g, bounds its surplus by
    K_v ≤ 6−3a(v) + Σ_{u∈N(v)}g(u) + ℓ_v
          −2Σ_{u∈N_F(v)}ε(u) −2Σ_{u∈N(v)\N_F(v)}ε(u).
For degree-twelve active v the same formula has constant 28−b(v) and no ℓ_v term. Retain the contributions from core neighbors of degree twelve in the first bound, and from all nonfull core neighbors in the second. Pay all chargeable mismatches using the preceding paragraph. Thus, before summing, the effective bound at full v is
    19−4a(v)−2·(# ambient-degree-twelve core neighbors)+Σ_N g,
where 13−a(v) is the worst possible unpaid mismatch count. For a degree-twelve active v, with k_F ambient-degree-thirteen core neighbors, the corresponding bound is
    28−b(v)−5a(v)+2k_F+Σ_N g.
The estimates include all multiplicities of cloning incidences. Remaining noncore degree terms are nonpositive and may be dropped.

Summing over W_12∪W_13 cancels the ±2 charges along core edges between the two ambient degree classes. Therefore
    Σ_{W_12∪W_13} K_v
     ≤ Σ_{W_12∪W_13} Σ_{u∈N(v)}g(u) −13|W_13|−12|W_12|
       −Σ_{W_12} b(v) −4Σ_{W_13}(a(v)−8)−5Σ_{W_12}(a(v)−8).
Every g>0 vertex is outside the core support. This quantifies the low-nonbare-degree obstruction independent of how many ambient degree levels occur.

For active vertices of ambient degree at most eleven there is a strict local bound if a(v)≥9. The order-71 charge-32 rigidity gives star score at most eight at every nonfull center (a score-nine star requires all anchors full). With center deficit at least two, the ambient restricted-link baseline score is therefore at most six. A direct local replay checks/ed151-n71-low-score.cpp exhausts triangle-free links of minimum degree two with at least ceil(3a/2) edges, using explicit geng intervals 9 14:20, 10 15:25 and 11 17:30. None passes the baseline test, out of 156, 2251 and 25290 respectively. Thus K_v≤0 at all these lower-ambient-degree vertices, strictly when a≥9.

It follows in particular that order 71 has the exact comparison for any G in which each ambient-degree-twelve or -thirteen active vertex sees total weighted loss Σ_N g≤12. It is enough to impose this at all degree-twelve and -thirteen vertices of G, independent of the chosen minimal core. Under that assumption the displayed sum is nonpositive, and strictly negative if any active vertex has core degree at least nine. Such a vertex must exist by the degree-eight coloring theorem. The condition allows arbitrary ambient degrees below twelve, and allows up to two low-nonbare-degree neighbors of nonbare degree at least two, or one pure-bare neighbor plus one of nonbare degree at least four, at each relevant center. In particular even a single low-nonbare-degree vertex globally is allowed.

The complement of this condition remains open. A counterexample must have multiple inactive low-nonbare-degree vertices and enough attachment to active degree-twelve or -thirteen centers to cover the negative surplus in the displayed bound.

## Uniform upper bound seven on ambient bare degree

The same method proves the exact order-71 claim for every graph with b(u)≤7 at every vertex, with no ambient regularity or minimum degree assumption.

For a noncore neighbor u of a relevant center, ν(u)+2ε(u)=13−b(u)+ε(u)≥6+ε(u). For a core neighbor, use the exact expression 8+2ε(u)+(ν(u)−8), with nonnegative last term. Define the core-neighbor reserve R_v=Σ_{u∈N_F(v)}(ν(u)−8). The two unadjusted bounds at full and degree-twelve centers respectively are
    K_v ≤32−5a(v)−2Σ_core ε−Σ_noncore ε−R_v+ℓ_v,
    K_v ≤52−b(v)−5a(v)−2Σ_core ε−Σ_noncore ε−R_v.

Pay half of each full-source mismatch on a high core anchor s from the noncore ε(x) credit at recipient s. There are at most ε(x)+1≤2ε(x) arcs per pair (s,x), so at least half is paid simultaneously. For each mismatch at a low-ambient-degree core label s, pay it fully from 2ε(s) at its source (this does not use any of the cross-degree 12 versus 13 credits). If s is a noncore label, it stays unpaid; there are at most 13−a(v) of these. Reserving the cross-degree charges as above, summing yields local contributions no larger than
    full v: 32−5a(v) + ℓ_nc(v) + ℓ_core,high(v)/2 − R_v,
    degree twelve: 52−b(v)−7a(v)−R_v,
where ℓ_nc(v) counts noncore-label mismatches and ℓ_core,high(v) counts those on core labels of ambient degree twelve or thirteen. Here the opposing ±2 terms for degree classes 12 and 13 have already been canceled globally. Low centers have the earlier strict nonpositive bound.

The degree-twelve contribution is strictly negative. At a full center of core degree at least nine the first displayed contribution is at most 45−5.5a(v)<0, before use of R_v. At a full core-degree-eight center it is at most one, and can be positive only when all five noncore labels are mismatches. In that event all five are nonbare, so ν(v)=13. Positivity also requires at least one high core neighbor; otherwise the term ℓ_core,high/2 vanishes. Pick any such neighbor s. The term ν(v)−8=5 is included in R_s. Use one of those five units to pay this source's possible positive contribution. Distinct sources correspond to distinct summands in R_s, so all these payments fit. This makes the total surplus nonpositive and strictly negative if any active vertex has core degree at least nine. Colorability of an all-degree-eight core then gives the contradiction.

Thus an order-71 counterexample must contain at least one vertex of ambient bare degree eight or greater, as well as meeting the weighted low-nonbare occupancy bound above.

## Stronger condition on the noncore anchor weight

The bare-degree-seven argument can be strengthened and simplified. It suffices to assume
    Σ_{u∈N(v) minus N_F(v)} (d(u)+b(u)) ≤20(d(v)−a(v))
at each active center of ambient degree twelve or thirteen. In particular it suffices that d(u)+b(u)≤20 everywhere, allowing d=12,b=8 and d=11,b=9.

On noncore neighbors the total ν+2ε equals the total 26−d−b, and is therefore at least six per label in aggregate. On core neighbors use 8+2ε+(ν−8) as above. Using the same reserve R_v, the exact starting bounds are now
    full: K_v≤32−5a−2Σ_core ε−R_v+ℓ_v,
    degree twelve: K_v≤52−b−5a−2Σ_core ε−R_v.
Pay mismatch pivots at core labels of ambient degree at most eleven locally from 2ε (at most one per label), but do not send charges for any other clone. Then use and cancel the ±2 payments along the core edges between the two high ambient degree classes. The local upper terms in the final sum are
    full: 32−5a+ℓ_nc+ℓ_core,high−R_v,
    degree twelve: 52−b−7a−R_v.

For full a≥10 this is strictly negative, since ℓ_nc+ℓ_core,high≤13. At a=9 it is nonpositive, with equality in the bound before reserve only when all thirteen neighbors give mismatch pivots. Then all thirteen spokes are nonbare, so ν(v)=13. There is a high core neighbor s, and R_s contains ν(v)−8=5. Use one unit of that summand to make the contribution strictly negative. For full a=8 the upper bound before reserve is at most ℓ_nc, since ℓ_core,high≤8. A positive value requires ℓ_nc>0 and a high core neighbor s (otherwise the bound is at most −8+5<0). At s the reserve includes ν(v)−8≥ℓ_nc, because every noncore mismatch label gives a distinct nonbare ambient spoke. Use that term to pay the possible positive contribution. All these payments use different reserve summands for different sources, even when they choose the same s.

Degree-twelve terms are strictly negative, and the low-ambient-degree link bound is strict for any core degree at least nine. This proves the condition by Seymour and the coloring of maximal degree eight. Hence every order-71 counterexample contains a vertex with d+b≥21, and some high active center has a noncore neighborhood whose mean degree-plus-bare degree exceeds twenty.

# Extension down to order 70 at noncore mean at most 19

At n=70 assume H(n)=14 and the same setup, with noncore anchor weight mean d+b at most 19 at every high active center. The exact crossing constants are four greater than at n=71. Use ν+2ε at least seven on the noncore labels in aggregate. The final full and degree-twelve terms (after local payment for private mismatches at low core labels and ±2 cross-degree cancellation) become
    full: 23−4a+ℓ_nc+ℓ_core,high−R_v,
    degree twelve: 44−b−6a−R_v.
Thus degree twelve is negative, full a≥10 is negative, and full a9 can tie only if all thirteen labels yield nonbare mismatches, allowing reserve payment at a high core neighbor as above. At full a8 possible positive contribution is at most ℓ_nc−1. Such a source has a high core neighbor (without such a neighbor there is no positive contribution), whose reserve contains ν(v)−8≥ℓ_nc, enough to pay it.

The remaining low-degree centers can be handled without analyzing their high codegree positions. A score-eleven or larger star at ambient degree at most eleven has charge at most thirty. If its charge is less than thirty it leaves a size-at-least-41 residual, impossible. At charge thirty, the bad nominal size-40 argument disallows a low-codegree leaf. For leaves of codegree at least four each contribution to the charge is at most six. Hence center deficit at least two forces equality: center deficit exactly two, J contains exactly the three leaves, and all leaves are full and of ideal codegree four or five. Then the order-72 nominal size-40 switch proof applies verbatim, with its one-survivor path and adjacent-option cases. Thus score≥11 at a low center is impossible. A score-ten star leaves nominal size39 and so cannot have a low-codegree leaf by one-variable switching. Without one, three selected weights at least two plus |J|≥3 plus center defect≥2 force score at least eleven. Hence all low centers have score≤9.

The core-link baseline is at most seven for d=11 and at most six for d≤10. checks/ed151-n70-low-score.cpp on the same three explicit intervals gives at score seven only t=14 at a=9, t=15 at a=10, and none with a=11,t≥17, even before marking. Any low ambient-degree center of a≥9 and nonnegative surplus has baseline score exactly seven, because score six forbids its local size. Its center degree is eleven, and its baseline-score-seven triple in the ambient restricted link must select all full neighbors (adding the center defect two gives nine, already the actual score cap). Route its possible positive surplus (at most one) and one additional unit of strictness to one selected full core neighbor s. The core degree-deficit summand 2ε(v)=4 at s pays this: the only other use is possible payment of one unit for a local private mismatch. These summands were unused in the other inequalities. Thus such sources are compensated strictly. This closes order 70 under the noncore weight condition, in particular under the ambient bound d+b≤19.

# The H=14 rung whenever the ambient bare degree is at most four

Suppose b≤4 on the whole K4-free graph. A bad order-38 residual R (one without an ambient free ten-set) is impossible. Every vertex in it has two ambient bare neighbors there by the rooted size-38 theorem, so R's ambient nonbare graph B has maximum degree at most seven (G[R] has maximum degree nine). For any ambient nonadjacent pair x,y color their nonbare stars blue together. Protect these roots and their nonbare neighborhoods. Let X,Y be the exclusive neighborhoods and Z the common neighborhood. Color X–Y cross edges blue, all other protected neighbor edges red, and root spokes blue. A red triangle among protected neighbors would lie in one root neighborhood, which is triangle-free. Blue cross edges alone are bipartite, and triangles through a root have a red opposite edge. Reinsert all unprotected vertices by the universal seven-neighbor extension. In the red comparison delete the two roots and their union of bare neighborhoods, of size at most eight. At least 28 vertices remain, so an independent eight-set joins the roots by R(3,8)=28, a contradiction. Since a larger bad residual contains a bad 38-subset, the same threshold applies at all larger sizes.

At any ambient order n≥67 on this rung we may therefore use actual star score≤11, since a nominal residual of size n−41+score at least 38 would extend. The following computations use the weakest n=67 pivot bounds, so require no passage to an induced graph (which could increase bare degrees).

At a full center the reciprocal crossing formula gives constant 126+ℓ_v at n=67; at degree twelve the constant is 140−b(v). On noncore neighbors (
u+2ε≥9+ε) by b≤4. On core neighbors use 8+2ε+(ν−8). Thus
    full: K_v≤9−2a+ℓ_v−2Σ_core ε−Σ_noncore ε−R_v,
    degree twelve: K_v≤32−b−2a−2Σ_core ε−Σ_noncore ε−R_v.
Pay half of each high-core mismatch with its recipient's noncore deficit ε(x) on the clone label x, using group size ≤ε(x)+1≤2ε(x). Pay each low-core mismatch locally from 2ε, leaving at least three at that label, and reserve the ±2 cancellation on core edges between ambient degree 12 and 13. The resulting full and degree-twelve local bounds in the total sum are
    full: 9−2a+ℓ_nc+ℓ_core,high/2−R_v,
    degree twelve: 32−b−4a−R_v.
The latter is nonpositive and strict when a≥9. The full bound is strict for a≥9 (it is at most 22−2.5a). For full a8 any possible positive is at most ℓ_nc−3, so there is at least one noncore mismatch and a high core neighbor s (otherwise the unreserved bound is at most −7+5<0). The summand ν(v)−8≥ℓ_nc in R_s pays it, as in the earlier arguments.

For a low-ambient-degree center of core degree a≥9 and surplus K≥0, take a maximum-score witness in its ambient restricted link. The score j is at most nine by its ambient defect of at least two and the actual cap of eleven. By the score-six census it is at least seven. The exact small local censuses of checks/ed151-n71-low-score.cpp and its score-7, -8 and -9 variants give maximal K at most one, four and seven for j=7,8,9 respectively. These maxima follow directly from the edge counts (for j=7, maximum edge counts 14,15 and no a=11; j=8, 15,17,18; j=9, 16,18,20) on links of sizes 9,10,11 and minimum degree two, before marking. The witness's three selected vertices include at least j−6 full neighbors: center deficit at least two plus baseline j leaves at most 9−j additional ambient deficit within the actual cap. Each chosen full neighbor has at least three remaining units of degree-deficit credit 2ε(v) to pay the source, after at most one local private mismatch use. This credit was not used in the high inequalities except for that local mismatch. Hence we can pay the low source's entire K and one further unit of strictness (required at most 2,5,8 versus available 3,6,9). Different sources use different core-label credits at recipients, and these are distinct from R_v sums and noncore ε credits.

Consequently the total surplus is nonpositive with strict inequality as soon as a core degree exceeds eight. Since an all-degree-eight core is colorable, Seymour gives the desired contradiction. This proves the entire H=14 rung under ambient maximum bare degree at most four.
