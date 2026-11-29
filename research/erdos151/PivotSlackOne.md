# The full-neighborhood pivot slack is at least two at order 62

Assume G is K₄-free, has 62 vertices, and β(G)≤12, where a free set contains neither a G-triangle nor an ambient bare edge. Let C⊆G be a minimal edge-Folkman core and let v be active in C with ambient degree 12. Put S=N_G(v), X=V(G) minus ({v}∪S). Then S is a maximum free set of size d=12, and |X|=49. For x in X let c(x) count its neighbors in S, with each bare neighbor counted an additional time. Define integer slack

    δ = 2d + ∑_{x∈X} c(x) − 4|X|.

The result is δ≥2. In particular, writing a=d_C(v), t=e(C[N_C(v)]), ξ=∑_{u∈N_C(v)}(d_C(u)−8) and r=|{u∈N_C(v):d_G(u)<12}|, we obtain

    2t + 7a + ξ + 2r ≤ 90.

For a=9 this gives t≤13.

## Deficit accounting

A pivot for x is a neighbor s∈S such that x joins S minus s. Each cost-2 or cost-3 outsider has a pivot, by the profile classification in PivotEquality.md. Two distinct outsiders with common pivot s must be adjacent and have a common neighbor z in S minus s. Otherwise they both join S minus s, since their edge, if any, lies in a triangle with s and therefore is nonbare. K₄-freeness implies s,z are nonadjacent. Three outsiders cannot share a pivot.

A cost-2 outsider with a unique pivot is a **private neighbor** p_s whose only S-neighbor is s, through a bare edge. Every pivot of a cost-2 outsider is exclusive. In the private case, co-pivot adjacency contradicts the bare edge. In the other cost-2 case the two neighbors are adjacent, so the required common z cannot be nonadjacent to the pivot. For the same reasons, a cost-3 outsider with a unique pivot is exclusive. It has one bare and one nonbare neighbor with the bare pivot, or its three nonbare neighbors induce a path of length two with the middle pivot. In the latter case both other neighbors are adjacent to the pivot.

Split the deficit 4−c(x) of each cost-2 or cost-3 outsider equally over its pivots. A private-neighbor pivot receives 2. Every other pivot receives at most 1. This follows from exclusivity for cost 2 and unique-pivot cost 3, and from the limit of two outsiders per pivot for the remaining cost-3 outsiders, each contributing one half. Let q count anchors lacking a private neighbor, and let e=∑_{x:c(x)>4}(c(x)−4). Thus

    δ ≥ q+e.

Slack zero has already been excluded at |X|=49 by the equality lemma in PivotEquality.md. Suppose δ=1.

## Case q=0

Private neighbors p_s exist for all twelve anchors. No other outsider has a pivot anywhere, since co-pivot adjacency is impossible at a private bare spoke. All low-cost outsiders are therefore the twelve private neighbors. As δ=1, exactly one other outsider has cost 5, and the remaining 36 have cost 4.

Each cost-4 outsider z has a pair B of S-neighbors whose removal makes z admissible. For the profiles these are both bare neighbors, one bare neighbor and either endpoint of the edge between its other two neighbors, or any two-vertex cover of its four-vertex nonbare trace. In the last case the trace has no isolate, since otherwise its edges would admit a one-vertex cover. Each such pair B maps to an edge of the bare graph on the private neighbors: otherwise replace B with z and the two private neighbors, giving a 13-set. Distinct outsiders cannot use the same pair, by the duplicate-pair argument from PivotEquality.md. This applies to all possible pairs for each outsider.

Mantel's theorem gives only 36 bare edges on twelve private neighbors, so each cost-4 outsider has exactly one possible pair. Thus each has only two bare neighbors in S. The one-bare profile would supply two pairs, and the no-bare profile would supply at least two because a triangle-free graph on four vertices has at least two independent pairs.

Every edge of the core link C[N_C(v)] has a second C-triangle apart from the triangle through v. Its other common neighbor belongs to X, since one in S would make a K₄ with v. The two edges from this common neighbor into S are nonbare. The only available witness among X is therefore the single cost-5 outsider. Its at most five S-neighbors induce at most six edges by Mantel, yet t≥a≥8. This is impossible.

## Case q=1

Now e=0. Eleven ordinary private neighbors contribute deficit 22, and total deficit is 23. The remaining low-cost outsider is exactly one cost-3 vertex y at the missing anchor s. Its pivot is unique, since all other pivots are exclusive to their private neighbors. It takes exclusive use of s. Consequently no cost-4 outsider has any pivot. There are 37 cost-4 outsiders.

Use y in place of the missing private neighbor s to represent a cover pair B={s,u}, and use the ordinary private neighbor p_u for u. The pair y,p_u must be bare. Indeed a cost-4 outsider z with cover B and these two representatives may each join S minus B. The ordinary private neighbor p_u is nonadjacent to z (they share u with a bare spoke) and has no retained S-neighbors. If y has a bare edge to s, then yz is a nonedge. Otherwise the trace of y is a path of length two with center s. The edge yz, if present, is nonbare via s. Any common retained neighbor of y,z would be a leaf of this path, adjacent to s, forming a K₄ with s,y,z. Thus no triangle involving yz can arise with the retained S. There is no triangle on y,z,p_u since zp_u is a nonedge. If y p_u were a nonedge or nonbare, all three could join S minus B, a contradiction.

For pairs B with two ordinary anchors use their two ordinary private neighbors, as before. The duplicate-pair argument still works for every B because there is at least one ordinary anchor u. To see this, if z and w share a cover B, both avoid p_u. If zw is a nonedge, the two outsiders and p_u join S minus B. If zw is an edge, it is nonbare via B. Hence they must have a common retained S-neighbor x. Neither outsider can have a bare edge to any member of B, for it would form a triangle using zw. Both are therefore in the four-nonbare profile. The retained neighbor x is not isolated in the trace of z, and B covers that trace, so x is adjacent to a member of B. This makes a K₄ with x,z,w and that member of B.

Thus the 37 outsiders inject to bare edges of the graph on eleven ordinary private neighbors and y. Mantel allows at most 36 edges, a contradiction.

Both cases prove δ≥2. The upper cost bound in PivotEquality.md is ∑c(x)+2t+7a+ξ+2r≤264, while δ≥2 now gives ∑c(x)≥174. The displayed bound follows. There is no recoloring extension step in this proof. It uses the baseline pivot argument from [the pinned order-53 source](https://github.com/lefttosolve2/open-math-agents/blob/c2fe5bc623452da50386732222cbfce60d7733b9/proofs/Erdos151.erdos_151.variants.cliqueFree_four.R1.H1.R1.H1.R1.H1.R1.H1.R1.H1.R1.H4.lean#L217-L606) and the minimum degree eight of a K₄-free minimal edge-Ramsey core from [Bikov, Theorem 8.2](https://arxiv.org/pdf/1604.03716#page=19). This proves only the indicated local strengthening at order 62.
