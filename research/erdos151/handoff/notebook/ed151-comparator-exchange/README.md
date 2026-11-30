# Triangle-free synthesis from defective comparators

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Here a free set in a K4-free graph G contains neither an ambient bare edge nor a triangle. A bare edge is an edge lying in no ambient triangle.

## Critical edges give one defective pair

If G is edge-minimal triangle-Ramsey, delete any edge ab and color the remaining edges with no monochromatic triangle. Take the blue class and all ambient bare edges as a triangle-free comparison T. Every uncovered ambient triangle contains the pair {a,b}. Consequently, removing a from T gives a comparator whose independent sets are ambient free, and every independent set of T can be made ambient free by deleting at most one vertex.

This observation also holds for any subgraph on a vertex block with the corresponding critical-edge property, provided its triangles and original bare edges are treated with the same ambient convention.

## Many defective pairs can share a single correction

Suppose T is a triangle-free spanning subgraph of G containing all ambient bare edges. Let D be a bipartite graph of designated pairs on disjoint terminal vertex sets A,B such that every ambient triangle uncovered by T contains a pair in D. Assume A∪B is T-independent and every non-D pair ab with a∈A,b∈B has no common T-neighbor. Complete the terminal bipartite graph *outside* D, namely add every such pair ab not in D. The result is still triangle-free. A triangle could not use exactly one new edge by the common-neighbor condition. With two new edges its other edge would be among the initially independent terminals, and three new edges cannot form a triangle.

In any independent set I of the completed graph, the selected parts I_A,I_B induce a complete rectangle in D: otherwise one of the added edges would forbid their coexistence. When both parts are nonempty, deleting either selected side hits all uncovered triangles. Thus the required correction size is min(|I_A|,|I_B|), at most the largest t for which D contains K_(t,t). If D is C4-free, this size is at most one.

If G has t isolated correction vertices, join them all to A, preserving triangle-freeness. Every independent set requiring any repair omits all correction vertices, so delete the smaller terminal side and fill its slots with the correction vertices. This gives a free set of the same size in G. More generally, an anticomplete triangle-free correction block Q with an independent set M for which alpha(Q−M)≤alpha(Q)−t supplies these slots in the independence bound: join A to all of M. When a correction is needed the comparison independent set loses at least t within Q and can replace that part by a maximum independent set of Q when routing into G.

Moreover an actual isolated vertex is unnecessary in the one-slot case if every vertex of B has degree at most one in D. A correction vertex z may have ambient neighbors as long as N_G(z)⊆A. If an independent set needs repair, its selected A side has exactly one vertex, since each selected B terminal has at most one D-neighbor. Remove that sole A terminal and use z. This preserves freedom because no ambient neighbor of z remains.

### Gluing arbitrary critical components

For any number of anticomplete edge-Ramsey-critical blocks G_i, choose a critical edge a_i b_i in each. Their comparators have one defective pair each. Let D consist of these disjoint pairs and complete the first-to-second terminal graph outside D by adding a_i b_j for i≠j. Triangle-freeness holds as above. At most one block can now contribute a nonfree independent set. A single isolated vertex repairs every block simultaneously. One may replace the isolate by a vertex joined bare only to any collection of the a_i, since no other a_j survives repair. The proof allows any additional anticomplete good-colorable block.

More generally the terminal theorem applies even when different critical triangle components share vertices away from the chosen terminals, provided its specified independence and distance conditions hold in T. This avoids a separate correction for each component and does not require a vertex transversal of all its ambient triangles.

Without a correction vertex or block, the same construction incurs a total independence overhead of at most one, rather than one per defective component. It still gives exact comparison if at least two disjoint blocks satisfy alpha(T_i−{a_i,b_i})≤beta(G_i)−1. Indeed the unique possible defective block excludes both terminals of every other block, so one of the two budget-dropping blocks pays the extra unit.

## A triangle-free extension at distance three

Let Q be triangle-free with a leaf p, neighbor u, and a vertex q at distance at least three from p. Delete all old edges between u and N_Q(q), add uq, and add a vertex z adjacent to p and N_Q(q). The new edge uq has no common neighbor after deletion. The neighborhood of z is independent, since N_Q(q) was independent and p has no edges to it. Thus the extended graph is triangle-free.

An independent set not containing z can repair any deleted-edge conflict by replacing its selected u with p, which has no remaining selected neighbor in the old graph. An independent set containing z avoids p and N_Q(q). If q is absent, replace z by q. If q is present, the new uq edge excludes u, so replace z by p. Hence the extension adds one vertex without increasing alpha, even at distance three, where the former distant-marks construction need not work. For example it sends P4 to a triangle-free graph of the same independence budget on five vertices.

There is a capacitated version. Let P,W be disjoint independent false-twin modules in Q, each at distance at least three from the other, with respective original neighborhoods U,V and |P|≥|U|. Delete all U–V edges, add complete U–W, and add r independent vertices adjacent exactly to P∪V, for r≤min(|P|, |P|−|U|+|W|). The graph is triangle-free by the same neighborhood checks. If no new vertex is selected, replace any selected U causing a deleted-edge conflict by an equal number of P vertices. If new vertices are selected, P and V are absent. When W is represented, U is absent and all new selections can be represented in P. When W is not represented, first place up to |W| new selections there in the original graph. Any additional new selections can go in P after also shifting selected U there, by the capacity inequality. This proves the claimed order gain.

## One-defect terminal tests

Suppose T is a triangle-free comparator holding all bare edges, with exactly one uncovered ambient triangle abc. Any missing pair of that triangle with no common T-neighbor could simply be added, proving exact comparison. Thus a hard case has pairwise blue distance two. The witness sets for the three pairs are disjoint, since a common witness for two pairs would be a K4 with abc.

If any blue witness x for a,b has T-degree two, delete a. The valid residual comparator now has x a leaf at b and c at distance at least three from x. The latter follows because c−x is an ambient nonedge by K4-freeness and b−c is absent from T. The extension above restores the original order, proving exact comparison. A false-twin witness group can analogously provide a large enough reserve.

### A limit of static terminal compression

When all three pairs have common T-neighbors, a triangle-free replacement cannot alter only the three triangle vertices and their neighborhoods while preserving the admissible extension count of every fixed outside independent set. More precisely, the admissible extension count in the original problem for an outside T-independent set S is at most two and at most the number of abc labels whose T-neighborhood is disjoint from S. Requiring this *conservative comparator profile* pointwise already fails.

Indeed the replacement on the three terminals must have an edge, because the empty outside set permits at most two terminals. For each pair choose one blue common witness. Those three witnesses are pairwise T-nonadjacent, since any two share a T-neighbor in abc and T is triangle-free. With one witness outside, exactly one original terminal is available. With two witnesses of distinct types, no original terminal is available.

If the new terminal graph is an edge ij plus an isolate k, each witness must block k, because it cannot block both i,j without creating a triangle. Any two witness types must jointly block both i,j, so each must block a different endpoint of ij. This is impossible for three types. If the new terminal graph is P3, each witness must block at least one path endpoint, hence cannot block the middle. Thus even two witnesses leave the middle available, again impossible. This barrier only addresses fixed-outside comparator-profile domination. A valid construction could reroute some of the exterior vertices or use properties of maximum sets instead of the whole profile.

## An exact criterion for a one-pair edge switch

Let ab be a defective pair, and write C=N_T(a)∩N_T(b), A0=N_T(a)−C, B0=N_T(b)−C. Let R=T−{a,b}, and k=beta(G). Add ab, retaining all other T edges except that for each c∈C one of its two edges to a,b is deleted. This is triangle-free. It has alpha≤k exactly when C can be split into disjoint sets C_A,C_B such that every independent k-set of R−A0 intersects C_A, and every independent k-set of R−B0 intersects C_B. The two conditions are exactly the size constraints for independent sets containing a or b in the switched comparator. Sets containing neither already have size at most k. Thus one may test two rooted hypergraph trace families on the independent common neighborhood instead of requiring a global good coloring. Disjoint transversals are a sufficient exact criterion even if a switch still leaves triangles uncovered in G.

The general edge-critical case imposes no established universal bound on these rooted trace families, and a triangle-minimal counterexample need not have an isolated correction vertex or a degree-two blue witness. These reductions do not settle the unrestricted comparison.

At a least-order counterexample with beta(G)=k and n=M(k)+1, a comparison with a single defective pair forces both color comparators with either endpoint deleted to be order-M(k) Ramsey-extremal graphs with independence number k. The upper bound follows from pointwise freedom after deletion, and the lower bound from the strict increase of the M sequence. All such residuals therefore lack an independent transversal of their maximum independent sets and admit neither the distant-marks nor the distance-three extension above. Also each residual has minimum degree at least M(k)−M(k−1)−1, by deleting the closed neighborhood of any vertex. In particular for every x outside the defective pair, the sum of its degrees in the two comparison colors, which is at most d_G(x)+b_G(x), is at least 2(M(k)−M(k−1)−1). For a color incident to at least one defective endpoint at x, deleting that endpoint adds one to the required original comparison degree in that color.
