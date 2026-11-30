# Applying pivot reserves at orders 67–71

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Suppose G is K4-free with β≤13 and has a pure-bare degree-13 pivot z. Let S=N(z) and B=G−N[z]; its order is n−14. Every ambient-free set inside B can take z as an unconditional reserve, so its size is at most 12. The anchor-mask rules are as in [the pivot proof](../ed151-pivot-mask/README.md). Call a vertex of B active here if its ambient nonbare degree is at least eight. Every vertex has degree at most 13. Its weighted ambient-bare degree sum within B is at most 26−2|M_x|−ν_G(x), and there are at most 13 singleton masks.

## Exact bootstrap and density slices

Suppose every noncolorable triangle-edge component of B has maximum degree at most nine within that component. Choose a minimal noncolorable support F_i in each. Their supports are vertex-disjoint because overlap would require at least 16 incident edges, and each has at least 21 vertices. Thus at these orders there are at most two such components. Let a count type-A components, with some F_i vertex of component degree at most eight, and b count the others, type B, on whose supports the component degree is nine. As in [the bootstrap argument](../ed151-bootstrap/README.md), seed type A with one root in its support and type B with the endpoints of a support edge. This leaves a good coloring of the surviving B; untouched colorable ingredients and vertices overlapping elsewhere in the triangle-edge decomposition are allowed. A type-A root loses at least eight nonbare incidences to survivors in its support, and a type-B pair loses at least fourteen there. All of these incidences land at survivors with ambient nonbare degree at least eight.

Use the [Table 8 joint comparator charge](../ed151-pivot-mask/README.md) on order m=n−14−a−2b, with budget 12. If r survivors are off-active, at least 19b of the others have ambient nonbare degree at least nine. The three groups of survivors have weighted degree caps as follows.
```
                                  nonsingleton    singleton
ambient nonbare degree ≥8              14            16
bonus ambient nonbare degree ≥9        13            15
off-active                             22            24
```
Allocate at most 13 singleton penalties to these groups in the worst possible way, and add the charge of the 8a+14b lost nonbare incidences at the minimum unit slope through weight 16. In the one type-B case when all survivors are active, the two remaining component incidences of its unique seed pair also land at the active slope. A positive charge forces a free 13-set in B, which appends z to give size 14. The tables give the maximum off-active count excluded by this calculation (dash means no case).
```
order  (0,0)  (1,0)  (0,1)  (2,0)  (1,1)  (0,2)
 67       4      1      0      —      —      —
 68       9      5      4      2      1      1
 69      13     10      9      6      6      5
 70      18     14     14     11     10     10
 71      23     19     17     15     15     14
```

At order 71 with **exactly two noncolorable components of maximum degree nine**, every case is settled, regardless of the ambient nonbare degrees of other vertices. Off-active r is at most 57−42=15. It remains to close only (a,b,r)=(0,2,15). Both supports then have 21 vertices, every active survivor lies in one of the two supports, and all 38 such survivors have component degree nine. Pick a uniform random F_i-edge in each support for the roots. Each selected endpoint has inclusion probability at most 9/(4·21)=3/28. Each support vertex has at most one edge of its own component leaving its support. There are at most 42 such edges between the supports. Thus the expected number of those edges with both endpoints selected is at most 42(3/28)^2<1. Fix roots avoiding all of them. Each pair now loses all 16 of its other component incidences to surviving vertices, giving four additional cut units beyond the earlier 28.

At these parameters the pessimistic baseline including cut 28 is −122. A type-B singleton penalty in the joint charge is 90, versus 50 for an off-active singleton. If none of the off-active vertices is a singleton, even their weight cap is 22, whose minimum unit slope is 31. The four extra cut units give +124. If at least one off-active vertex is a singleton, the baseline improves by at least 40, while the general slope through cap 24 is 25, so the four extra units give +100. Both lead to positive charge. The exact arithmetic is checked in check.py. [Primary edge count and deficiency recurrence](https://arxiv.org/pdf/1210.5826)

## Direct matching conclusions without colorability

The [pair-capacity inequality](../ed151-pivot-mask/pair-capacity.md) gives, when all vertices of B are active and A=Σ_x |M_x|,
```
7A + 3|B| ≤ 936,
```
including only its simplest nonnegative losses. This rules out **no singleton masks at orders 70 and 71**, since A≥2|B|. At order 69 no singleton masks forces every mask size two, and the capacity is at most 4 floor(55·3/2)=328 from at most three residual bare edges at each vertex. The pairwise matching demand is 55·23−936=329, also impossible. Thus these orders are settled under the all-active, no-singleton assumptions, without needing a good coloring of B.

At order 71 an all-active candidate must have at least six singleton masks. The basic inequality forces at least five. If exactly five, slack leaves all other masks of size exactly two. The bare graph on the five singleton representatives is triangle-free and has at most six edges. Across all pair matchings, each bare edge contributes capacity 1, 2, or 4 according as its endpoint masks have sizes (1,1), (1,2), or (2,2). Thus their total capacity is at most six plus twice the sum of all double-mask residual bare degrees, at most 6+2·3·52=318. But the required matching sum is at least 5·12+52·23−936=320.

## Several pure anchor reserves and a near-max condition

If some of the 13 anchors are themselves pure bare, they can be used as alternative reserves instead of z. For T obtained by a good coloring of an induced subgraph U⊆B (retaining all ambient bare edges), let b(S) count the chosen pure anchors having a neighbor in the exterior independent set S of T. If there are r chosen pure anchors in all, then
```
β(G) ≥ max_{S independent in T} (|S|+max(1,r−b(S))).
```
The first branch inserts z, the second the independent pure anchors that are unblocked. In particular with α(T)=12 only a single maximum independent set avoiding two pure anchor neighborhoods is needed. For any chosen pure anchor subset A of size a, one can instead delete their bare-neighbor union from B, leaving an anticomplete exterior B_A. Its free budget is now at most k=13−a. If after t inclusion-minimal deletions this exterior has a good coloring on m survivors, and r of those have nonbare degree less than eight within the original B_A, their total weighted degree in the two comparison colors is at most (2k−8)m+8r−8t. The 8t cut follows from choosing a private edge-critical support for each deletion vertex. This yields an alternative finite test with the edge bound 4 e(3,k+1;m). Example thresholds at t=0 with local spanning activity are m=47,40,32,27 for a=2,3,4,5 respectively; actual slack improves these in particular instances. This is a test on alternative maximal independent sets and a chosen pure subset, not an automatic way to find either.

An unrestricted pure-pivot host can have a smaller active support or contain a triangle component of degree at least ten. These conclusions therefore do not settle all cases at orders 67–71.
