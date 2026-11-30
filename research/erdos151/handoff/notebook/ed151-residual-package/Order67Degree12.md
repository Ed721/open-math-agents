# Order 67 at ambient maximum degree twelve

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Every 67-vertex K4-free graph of maximum degree at most twelve has a free set of size at least H(67). Here a free set avoids all ambient triangles and ambient bare edges, and a bare edge lies in no ambient triangle.

The triangle-free witness at order 73 with independence number at most fourteen gives H(67)≤14. If the host has a good edge coloring then one color together with all bare edges is a triangle-free comparison. Otherwise choose an edge-minimal core F having no good edge coloring. We show that β≤13 is impossible in this branch. All active vertices have core degree at least eight. At a vertex u write a(u)=d_F(u), t(u)=e(F[N_F(u)]), and K(u)=2t(u)−3a(u). Seymour requires ΣK(u)≥0. A link vertex's rank refers to its degree in the core link, equivalently its core codegree with the center. In the ambient restricted link G[N_F(u)], the degree can be larger. Such ambient links remain marked because every bad precoloring of the core link extends to the extra ambient edges. [Lower witness and coloring comparison](../../../degree11/README.md)

## Positive and equality types

The [basic](ed151-degree12-n67.md) and [two-variable](ed151-degree12-n67-two-low.md) order-67 notes give the score bounds, ideal-star exclusion, two-variable exclusion at nominal order 38, and usable link census. In particular, every positive center is ambient degree twelve and core degree nine. Its ambient restricted link equals its core link and is one of
```
H?BEFo}     H?q`qjo     H?opuJo
```
Each has surplus one. The first has two rank-five positions and no rank four. The latter two have exactly one rank-four position, with every other position rank three.

Equality centers have core degree eight or ten. The degree-eight types are the cubic GCrb`o and the noncubic G?rF`w. The degree-ten types are the four cubic types together with I??CEB{No and I?AEAJwN_. The latter two have ranks in {2,3,6} and {2,3,5} respectively. In each degree-ten equality type the core and ambient restricted links coincide.

## Which common neighbors are forced to have degree eight

For a rank-four donor v and its high recipient a, let Y be their four common core neighbors, all rank three at v. The four neighbors Y are independent. At v take J=Y and any triple in Y, giving baseline score seven and actual score at least eleven. Actual score twelve would leave at least two low leaves, since the selected ambient ranks start at three and two upgrades to four would cost two. That possibility is excluded by the two-variable argument. Actual score thirteen requires |J|=3 and is also impossible. Hence the ambient codegrees at these four spokes are exactly three and all these stars leave nominal residual 37.

In the core link at a, consider two positions y,z∈Y with a shared neighbor x other than v and outside Y. Such x is outside the ambient closed neighborhood of v, since otherwise a,v,x,y form a K4. For either other leaf w∈Y minus {y,z}, choose the triple y,z,w and omit x from the retained pairs at both y and z. For each of these omissions there is a pair since its exterior core set has at least four vertices. Their fixed deletion overlap raises the effective nominal size for w to at least 38. The size-39 switch excludes effective size ≥39. At size 38, the one-variable lemma forces the exterior core set at w to have exactly four vertices. The core rank of vw and its ambient codegree both equal three, hence a(w)=1+3+4=8.

Thus for any candidate rank-four position of the recipient's core link, form a graph on Y by joining pairs with a shared exterior witness in that link. Every y avoided by an edge in this graph is forced to have core degree eight. The checker uses this test on the **core** link with the candidate donor position distinguished.

## Simultaneous extension across a rank-four edge

Delete the two centers v,a and all common Y vertices known to have core degree eight, then take a good coloring of the remaining core edges. The omitted common vertices and their two central spokes will be handled in the central calculation. The pair v,a has exactly four common core neighbors. The exclusive core neighbor sets are disjoint. The common Y is independent, so triangles with a deleted common y never use another deleted common vertex. This separability makes the following palette check exact as a sufficient extension condition.

At a deleted y, take any marked degree-eight core link with its two central positions adjacent and having the appropriate ranks. For each arbitrary coloring of the link edges away from the two central positions, enumerate the colorings of y's spokes to the remaining six positions. The edges from v and a to their exclusive shared positions, and va, supply the only common color inputs. The two spokes vy and ay are local to y, so existentially eliminate them after checking every triangle using y. This gives a palette of allowable central values. Over all link types and precolors, retaining only inclusion-minimal palettes suffices. Include arbitrary permutations of the common positions.

At the centers, enumerate their remaining rim precolors, all spoke assignments to the exclusive positions and the undeleted common positions, and the shared color on va. A triangle through one center and no deleted common vertex uses a precolored rim edge, unless the triangle also contains the other center. In the latter case, explicitly check va and the two spokes to the undeleted common vertex. The palette intersection with all these permissible central assignments is nonempty for every tested tuple, where reported universal. Independent arbitrary precolors in these checks include the restrictions of every actual good coloring of the remaining graph.

Every rank-four position at either positive rank-four type, and at the degree-eight marks G?bF`w and G?rF`w, has all four common positions forced core degree eight by the overlap rule. The universal extension check excludes each of these recipients of a positive rank-four donor. No other nonnegative type has rank four. The only possible degree-eight recipient left is G?`F`w, which has ten edges and ranks two and four only.

Rank-five positive donors use the two-disjoint-exterior constraint from the two-variable note. Direct two-endpoint spoke extension excludes each nonnegative rank-five recipient. Thus all recipients of positive donors are negative.

## Joint discharge and strictness

Send one unit to the high recipient of a rank-four donor. Send half a unit to each of the two high recipients of a rank-five donor. Every unit is received at a distinct link position for its sender. For a negative center of degree a and t link edges the sum of possible charges is at most n4+n5/2≤t−a, where n4,n5 count rank-four and rank-five positions, since all positions have rank at least two. This is strictly below the deficit 3a−2t if t<4a/3. Degree eight has ample capacity in G?`F`w, and no other possible incoming role.

The remaining tight or overfull numerical cases for a=9,10,11,12 are t in {12,13}, {14}, {15,16}, {16,17}, respectively. For completeness the receiver check takes every filtered ambient link, and every labeled core sublink in the relevant edge range. It discards unmarked core sublinks by exact spoke extension and uses the integer condition 2n4+n5≥2(3a−2t) as a preliminary filter.

First exclude rank-four positions by the simultaneous extension test when all four common positions are forced degree eight. Only six labeled receiver records can still exceed their deficit using the remaining rank-four roles and all their rank-five roles. For five records, partial simultaneous extension deleting three forced common vertices rules out the remaining rank-four roles. For I??ED`LN_, the two rank-four roles force each other to have degree eight by the common-neighbor rule. They cannot both be degree-nine rank-four donors. Its single rank-five role and at most one rank-four role cost at most 3/2, within its deficit two. This gives a common bank for both kinds of charge.

If any rank-four donor exists, a strict deficit remains somewhere. To see this, assume all negative receivers exactly exhaust their deficits. At every remaining potentially tight rank-four role there is a forced degree-eight common neighbor y whose rank at the receiver is two, except possibly position 9 of I?ABF@[e_. If that exception occurs at a saturated receiver, its only possible charges are from both rank-four positions 8 and 9. Position 8 does have such a y. In the core link at y the receiver's position has rank two and is adjacent to the donor's position of rank three. Neither degree-eight equality type permits this. Moreover y has no incoming charges: a rank-five donor cannot charge a degree-eight center, and the only degree-eight rank-four receiver G?`F`w has no rank-three positions. Thus y's negative deficit is untouched. This contradicts saturation.

If there is only rank-five donation, the numerical check leaves only four labeled degree-nine 13-edge core links that could saturate a deficit with rank-five charges alone. All such rank-five roles are excluded by the same two-endpoint test using the two disjoint rank-three exterior sets. Again every donation forces a strict deficit. Consequently Seymour's inequality rules out every positive center.

## All-equality case

All centers now have equality. A rank-six edge would join two centers of type I??CEB{No, since other equality links do not have rank six. Two-endpoint spoke extension is universal for each of the four pairs of rank-six positions across this link and all 720 common-neighbor bijections, so this type cannot occur.

Let W be the centers of the remaining rank-five equality type I?AEAJwN_. The three ordinary rank-two positions in its link are each adjacent to both rank-five positions. At v∈W let vx be one such rank-two spoke and let a,b be the two rank-five neighbors of v. Both a,b belong to W. In the core link at x, the rank-two position v is adjacent to a,b. The link at x cannot be cubic. It cannot be the noncubic degree-eight equality link, since then xa and xb have rank four, while a,b have no rank four. Hence x∈W. If v is an ordinary rank-two position at x, then xa also has rank five. In the link at a, its two rank-five positions v and x are adjacent, impossible. Therefore v is the unique special rank-two position at x, whose neighbors both have rank three. Sending arcs along the three ordinary rank-two spokes of each center in W yields three outgoing arcs per vertex and at most one incoming arc per vertex. Thus W is empty.

Only cubic equality marks and the noncubic degree-eight equality mark G?rF`w remain. If uv has rank four, pick a rank-two neighbor x of the position v in the link at u. In the link at x, the rank-two position u has both neighbors of rank four, so xv has rank four. Thus in the link at v, the positions u and x are adjacent and both rank four, impossible in G?rF`w. Every edge of F therefore has codegree at most three. The triangle-hypergraph coloring consequence of Choi–Kwon–Park gives a good edge coloring, a contradiction. [Book-three coloring proof](../../../BookThree.md)

## Replay

Run `bash checks/replay-order67.sh` using nauty geng, C++20 and Python 3. Set GENG to the nauty binary if necessary. The retained baseline and ideal-shell censuses use full closed edge intervals; the strict capacity check also includes all potential larger ambient links containing a smaller eligible core sublink.
