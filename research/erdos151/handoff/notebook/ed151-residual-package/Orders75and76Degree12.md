# Orders 75 and 76 at ambient maximum degree twelve

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Every K4-free graph G of either order, with maximum degree at most twelve, has a free set of size at least H(n). Assume the graph has no good edge coloring and β(G)≤14, since the good-coloring case constructs a triangle-free comparison on the same vertex set and the order-81 triangle-free witness gives H(n)≤15. Take a minimal uncolorable core F, with core degree a, link size t and surplus 2t−3a as in the other notes. [Witness and core comparison](../../../degree11/README.md)

## Five-anchor stars

Choose independent J in the ambient restricted link G[N_F(v)] and select four leaves L⊆J. Retain the center and four leaves as anchors using the same star deletion proof as before. A residual without a free ten-set is called bad. If h is an ambient codegree with the center, take r(h)=2 for h≤4, r(h)=1 for h=5,6, otherwise zero. With ambient maximum degree twelve the nominal deletion cost is
```
45−S,   S=|J|+Σ_{u∈L}(d_u+r(d_u)−4)+Σ_{u∈{v}∪L}(12−d_G(u)),
```
where d_u is the ambient codegree vu. Thus using degrees h_u of the ambient restricted link in place of d_u and omitting the five ambient degree deficits gives a conservative lower bound S_0 on S. The expression h+r(h) is nondecreasing and strictly increasing at h=2 and h=3. All choices of the retained sets yield bad residuals, since any residual free ten-set extends by five anchors.

No nominal residual of size at least 39 is possible. If it has a low leaf, its exterior core set has at least four vertices and the 39 common-base switching proof applies. If every leaf has ambient codegree at least four then S≥12, giving ≥41 vertices at both orders. In particular when n−45+S_0=38 the actual score is exact. Two selected positions of degree at most three, a selected degree-two position, or an independent list of size at least six cannot occur at this nominal size. The first two cases use the [n67 two-variable and size-five exterior proofs](ed151-degree12-n67-two-low.md). They apply to any number of fixed deletion pieces: extra overlaps among the fixed pieces would already trigger the same 39 switching contradiction. The third case leaves two fixed nonadjacent active vertices in the residual. Two such vertices cannot occur in a bad residual of size at least 38 at ambient degree twelve.

## Census and order 76

Apply the improved numerical profiles in [the profile note](ed151-degree12-improved-profiles.md) at every center with a≥9 and nonnegative surplus, and the five-anchor filter above. Use the ambient restricted link of the center; its edge count is at least ceil(3a/2), its minimum degree at least two, and its maximum degree at most a−4 by markedness. The calculation gives no survivors at order 76, before testing exact markedness. This contradicts Seymour's inequality and the degree-eight coloring theorem.

At order 75 there are seven survivors. Three equality marks have a rank-six position with common ranks (2,2,2,2,2,3): I??CEB{No, I??CF?^~?, and I??ED?^~?. H?BEFo}, H?bFBo{ and H?bBV_{ have core degree nine and 14 edges, hence surplus one. I?AEAJwN_ has core degree ten and 15 edges, hence equality. In all four cases the ambient restricted link equals the core link. Each of the three positive types or the noncubic equality type has exactly two high positions, each of rank four or five. The common list at a rank-four position has ranks (2,3,3,3). At a rank-five position the common list has ranks (2,2,2,3,3).

## Order 75 discharge

For each rank-six equality mark, take its rank-six position's six common neighbors as J. Select the sole rank-three leaf and any three rank-two leaves. The resulting baseline score is seven for every such choice. The nominal size-37 argument in the next two paragraphs shows pairwise disjoint ambient exterior sets among all six common neighbors. In the rank-six recipient's link, each of the six common neighbors needs an exterior core witness, all distinct. Including its donor and the six common core neighbors gives recipient core degree at least thirteen, impossible. This removes these three equality marks.

At any remaining a high position take J to be its common list, which is independent by K4-freeness. At rank four choose the whole list, and at rank five choose both rank-three positions and any two rank-two positions. These baseline stars have S_0=7, giving nominal residual 37. An increased actual score would give nominal size at least 38. At actual size 38 at most one of the selected low ranks could increase by one, leaving at least three selected low leaves and a contradiction to the two-variable lemma. Hence the selected codegrees are exact and the nominal size equals 37.

The ambient exterior sets of any two selected leaves are disjoint. If they had a common vertex, omit it at both leaves and fix their deletion pieces. This gives effective nominal size at least 38 while varying the other two selected low leaves. At size 38 the two-variable lemma excludes those samples, and at a larger size use the 39 common-base lemma at either variable leaf. Every pair in J occurs in one of these allowed four-sets, giving pairwise disjoint ambient exteriors for the whole common list.

At a high recipient a, write h for the rank four or five of the donor position, Y for its common neighbors, and Z for the exterior positions in the core link at a. Every y∈Y needs a witness in Z, because its core edge to a lies in a second core triangle beyond the one through the donor. Every such witness is outside the donor's closed ambient neighborhood, or a K4 forms. No exterior vertex can be shared by two Y, by disjointness above. Hence a(a)≥1+2h. A rank-four recipient of core degree nine has at most 4+4+4=12 link edges. In core degree ten it cannot be the sole equality mark, which has no rank-four position. Every rank-five recipient has core degree at least eleven, where all centers have negative surplus. Thus every recipient is negative.

Send a half-unit from each high position at every positive or equality donor. For a negative receiver the total charge is at most (t−a)/2 since each charging position has rank at least four and all positions have rank at least two. This is strictly less than its deficit 3a−2t if 5t<7a. In the band a=9..12, the only exceptions among negative values are a=9,t=13, a=10,t=14, a=11,t=16 and a=12,t=17. The degree-nine exception cannot be a receiver as just shown.

At a=10,t=14 the recipient has h=4 and |Z|=5. At most five edges join Y to Z, and at least four do. Every Y has link degree at most three, since it has at least one Z witness and at most two. The graph on Z is triangle-free with five or six edges. It has at most two vertices of degree at least three. Otherwise three such vertices contribute at least nine incidences out of at most twelve in Z. At most three incidences can meet the other two vertices, so the three high vertices would contribute at least six incidences within their own triple, giving a triangle. Therefore there are at most two high candidates in Z, and the donor position is the only other high candidate. The capacity is at most 3/2, below deficit two.

At a=11,t=16 and a=12,t=17 enumerate ambient restricted links up to Mantel's bound using the same five-anchor filter. Only five degree-eleven 16-edge links and one degree-twelve 17-edge link remain, with no denser ambient possibilities at either degree. Thus the core and ambient links coincide for these receiver candidates. None has a position of rank four or five for which the Y-exterior witness sets in the link are disjoint. Consequently these cases cannot receive any charge.

A positive center sends exactly its surplus, and an equality donor would send one unit with no surplus. Every receiving center has strict reserve, so any such donor implies negative total surplus, contradicting Seymour. Without the listed donors every center of core degree at least nine has negative surplus, so Seymour would force a core of maximum degree eight. The degree-eight coloring theorem excludes it.

## Replay

Run `bash checks/replay-h15.sh` in the package. GENG can be set to the desired nauty binary. The receiver enumeration uses full closed edge intervals, and the arithmetic recurrence uses the already proved H14 cases and only the stated unconditional lower bounds. The H14 comparison at orders 68–73 is not used as a numeric fourteen-set seed.
