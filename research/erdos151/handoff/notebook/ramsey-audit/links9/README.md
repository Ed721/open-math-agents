# A maximum-degree-nine edge-coloring result from compatible marked links

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

**Claim.** Let G be K4-free with maximum degree at most nine. If every edge joining two degree-nine vertices is contained in at most one triangle of G, then G admits a red/blue edge coloring with no monochromatic triangle. In particular, this result includes the case when the degree-nine vertices are independent. Retaining the red and ambient bare edges then proves the exact Erdős 151 inequality for G.

Assume an edge-minimal counterexample F contained in G, discarding isolated vertices. Each F degree is eight or nine by Bikov's extension result, and every F-edge is in at least two F-triangles by deleting and restoring that edge. Consequently, degree-nine vertices of F are independent under the ambient hypothesis. The link at each vertex of F is triangle-free and has minimum degree at least two. Each link is marked, meaning that some coloring of its edges cannot extend to the spokes, or the coloring of F minus its center would extend. See [Bikov, Theorem 8.2](https://arxiv.org/pdf/1604.03716#page=19).

## Pair constraints

For every oriented edge uv in F, the position u in L_v and v in L_u have the same link degree d. Their d link neighbors are both copies of C=N_F(u)∩N_F(v), which is independent by K4-freeness. Try every bijection between the two copies. A common vertex c has degree at least deg_{L_v}(c)+deg_{L_u}(c): those two lists of neighboring vertices are disjoint because any overlap would give a K4 on u,v,c and the overlapping neighbor. This sum must be at most nine.

There is another necessary condition. Delete u and v and allow arbitrary precolors on the edges of L_u minus v and L_v minus u. The sets of edges are disjoint since C is independent. For each precolor compute the set of restrictions to C of spoke colorings consistent with it. The pair extends for that pair of precolors exactly when some projected pair can be assigned a color on uv. With red bits encoded as 1, that is possible if the projected pair is disjoint (uv red) or its union is all of C (uv blue). If every pair of precolors extends, the gluing cannot occur in F, since a good coloring of F minus u,v would then extend. It is sufficient to look at inclusion-minimal projection sets. Empty projections are included. When one projection has a uniform assignment on C and the other is nonempty, a joint extension always exists.

Requiring every position of a link to have an opposite gluing, and iteratively deleting types with no opposite gluing, is valid because no gluing that occurs in F can be deleted while the full set of actual gluings remains. With independent degree-nine vertices, delete all 9–9 gluings up front. For further necessary consistency, at every common vertex c in a gluing, its own link must support the other two oriented edges of the triangle uvc in the correct ordered positions. In the link of c, the position of u supplied by the u–c gluing must match the position of u supplied by the v–c gluing, and similarly for v. The program matches ordered triples (link type of c, position of u in L_c, position of v in L_c). Distinct common vertices can be tested individually. This uses a necessary condition and does not assert simultaneous realizability of any survivors.

## Output and final check

Nauty 2.8.8 `geng -qtd2` produces 83 triangle-free isolated-free/minimum-degree-two graphs at order eight and 438 at order nine. The marked-link test leaves seven and 61, respectively. Their order-nine edge counts 10 through 16 are 1, 3, 19, 19, 14, 4 and 1. The unrestricted two-root filter leaves all seven order-eight types and 53 order-nine types. Its triangle consistency fixed point leaves the same types.

Under independent degree-nine vertices, the pair condition alone leaves at most one order-nine type with at least 14 edges, ``H?q`qjo`` (the internal grave accent is a graph6 character). The triangle consistency fixed point leaves six order-eight types and just that one order-nine type. It has 14 edges and, with the supplied graph6 labeling, its positions (4,5,8) are independent.

Delete a center with this link together with its three neighbors at those positions. A good coloring of the rest exists by minimality. To see whether it extends, classify all allowed old colors on central link edges among the six undeleted positions. The set of center spoke assignments compatible with an old coloring is a set of 512 bit patterns. At each deleted leaf, use every allowable leaf type and shared-neighbor bijection from the fixed point. For any old coloring of its link without the center, compute its possible projections to common neighbors with the center. A full center assignment is feasible for the leaf if at its color of the center–leaf edge the leaf projection can avoid a monochromatic triangle at every common neighbor. This gives another family of subsets of the same 512 center assignments. The finite check verifies that an intersection from all four families is always nonempty. It suffices to consider inclusion-minimal family members, and the calculation may treat old colorings at different leaves as unrelated since that includes every actual joint precolor. As the leaves are independent, their remaining spokes can then be restored separately. Hence this link is also impossible.

Finally Seymour's triangle-hypergraph result gives `sum_v(2e(L_v)−3d_F(v)) ≥ 0` for an edge-minimal obstruction. Every contribution at degree eight is nonpositive and every possible contribution at degree nine after the final check is negative. Thus there are no degree-nine vertices in F. The established maximum-degree-eight theorem excludes F. [Seymour, On the two-colouring of hypergraphs](https://doi.org/10.1093/qmath/25.1.303)

## Reproduce

Run these from a directory containing the scripts and nauty 2.8.8 geng on the path.

    for n in 8 9; do geng -qtd2 "$n" > "links$n.g6"; done
    python3 catalog.py
    python3 pairs.py
    python3 triangles.py
    python3 triangles_independent9.py
    python3 multi_general.py
    python3 audit_star.py

The catalogue and all heavy calculations ran on the original test machine through the original runner. `links89-audit-star.log` comes from a second direct enumeration of projected spoke sets for the final extension, independent of the first script's Boolean partition/minimal-family representation.

## Degree-nine vertices inducing a matching

The same finite tests can allow edges between degree-nine vertices while requiring each to have at most one degree-nine neighbor. For a triangle across two degree-nine roots the common root must be degree eight, and for any other pair involving a degree-nine root at most one common neighbor can be forced to degree nine. After pair/triangle consistency and simultaneous-star extension in cases with the single degree-nine neighbor position fixed, two positive 14-edge link types remain: `H?opuJo` and ``H?q`qjo``. This leaves both the matching case and unrestricted maximum degree nine open. I found no published general maximum-degree-nine theorem in the initial literature check.

The direct replay reported 16 distinct central families and 45, 45, 109 distinct families from the three selected leaves before removing redundant supersets. It checked 710 minimal feasible intersections at the last stage. No empty intersection occurred.
