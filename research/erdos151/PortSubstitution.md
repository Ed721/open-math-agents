# Pasting two triangle-free graphs along independent sets

Take two triangle-free graphs Q and P. In each choose an independent set of m marked vertices, with a bijection between the marked sets. The vertices outside the marks form sets X and Y, respectively. Build a graph F on X and Y. Keep the original edges inside each side. Join x in X to y in Y if x and y see corresponding marks.

An independent set of F of size t gives two independent sets, one in Q and one in P, with total size t+m. Give Q every mark that has a neighbor among the selected vertices in Y. None of these marks sees a selected vertex in X, by the cross-edge rule. Give P all remaining marks. This shows

    α(F) + m ≤ α(Q) + α(P).

For each pair of marks i,j allow i=j. A two-step connection goes from i to j through one exterior vertex. A three-step connection uses an edge between two exterior vertices. A mixed triangle of F exists exactly when a two-step connection in one graph matches a three-step connection in the other. Indeed one exterior vertex on one side meets the two ends of an exterior edge on the other via the corresponding marks. This gives a directly checkable condition on the bijection.

If the connections are compatible, F is triangle-free, so for any n≤|X|+|Y|,

    H(n) + m ≤ α(Q) + α(P).

If the marks of P form a maximum independent set, the right-hand budget for H(n) becomes α(Q). For an ambient graph G of order n, it suffices that an independent set in Q can always be converted to a free set of at least its size in G. For example, take any triangle-free induced set W of G and let Q on W consist of the ambient bare edges. Independent sets of Q are then free in G. One can also start with a good edge coloring on W, using a color and the ambient bare edges whenever the resulting graph meets all the required cliques.

[Kernel-checked cardinal and clique-transversal theorems](PortSubstitution.lean). Compile Separator.lean first and place its output directory on LEAN_PATH for the pinned Lean checker. The three printed results use only propext, Classical.choice and Quot.sound.

## Distant marks

If the m marks in Q are pairwise at distance at least four, they have neither type of connection for distinct marks. For equal marks a three-step connection would be a triangle, impossible on either side. Accordingly any triangle-free P with a maximum independent set of size m can be used.

Write M(m)=R(3,m+1)−1 and take P extremal of this order. Its independence number is m, since otherwise adjoining an isolate increases its order at the same budget. The resulting graph has |Q|+M(m)−2m vertices and independence number at most α(Q). For example, eight distant marks give 19 additional vertices via M(8)=35. A graph with a triangle transversal D satisfies the exact conjecture whenever its ambient bare graph on the complement contains such a packing with M(m)−2m≥|D|. The arithmetic condition can be applied on several disjoint groups if all original marks are independent and neighborhoods of different groups are treated as in the construction. More precisely, perform every replacement on the original exterior, with no edges between new groups. Common outside neighbors are harmless across groups, and simultaneous routing to the disjoint independent marks proves the bound.

## Doubling an exterior

Take P=Q and use the identity on a maximum independent set of Q. The same construction gives a graph on 2(|Q|−α(Q)) vertices with independence number at most α(Q). It is triangle-free if no two chosen marks lie at distance two along a five-cycle. A collision gives the closed five-step walk in Q formed by stitching its two constituent paths. Since Q has no triangle, this walk must be a five-cycle. Conversely a pair of marks at distance two along such a cycle gives a collision. The self-pasting comparison is also kernel-checked.

Here is a further written consequence. Suppose Q has no closed odd walk of length at most 2^(j+1)+1, for j≥1. Perform the doubling j times, choosing a maximum independent set anew at each step. Each intra-layer edge projects back to an original edge; each cross edge projects to a walk of length two through its mark. An odd closed walk of length t in the new graph crosses between the two layers an even number of times, at most t−1. It projects to an odd closed walk of length at most 2t−1 in the preceding graph. Starting from t=3 and iterating the bound gives 2^(j+1)+1. Consequently all the necessary intermediate graphs and the final one are triangle-free.

Writing w=|Q| and a=α(Q), the resulting graph has independence number at most a and order at least 2^j(w−2a)+2a. For an ambient triangle-free induced set W whose bare graph Q has this odd-walk restriction, the original comparison therefore follows when

    2^j (|W|−2k) + 2k ≥ n,  where k=H(n)−1 and H(n)≥1.

To see this, assume the host has no free set of size H(n). Then a≤k because each Q-independent set is ambient free. The order bound gives a triangle-free graph on at least n vertices with independence number below H(n), a contradiction. This iteration and the distant-mark specialization are deductions from the construction. Their graph-distance and arithmetic details are given here in prose.

## One more vertex from a path of compatible marks

On independent marks, join two labels when there is no exterior three-step walk between them. Suppose a path of distinct marks in this graph has endpoints with no common exterior neighbor. Matching the path's m marks to alternate marks of the cycle on 2m+1 vertices increases the order of the original graph by one at the same independence budget. In the cycle, a two-step walk between distinct marks joins consecutive marks. A three-step walk between marks requires the two endpoints of the path. The only edge between unmarked cycle vertices is the edge linking the two ends. These are exactly the incompatibilities excluded by the hypotheses. The cycle has independence m. [Kernel-checked path theorem](OddCyclePorts.lean)

Consequently, in any triangle-free graph of maximum possible order for its independence number, every connected component of the graph on these marks has a common-neighbor witness for each pair of distinct labels in it. In particular every such extremal graph on at least two vertices has diameter at most three, since any pair at distance greater than three would itself be an augmenting path with two marks. Several disjoint paths in a single independent set of marks can be used at once with a disjoint union of odd cycles, giving one new vertex per path. Distinct components of the auxiliary graph have no cross paths, and their independence numbers add.
