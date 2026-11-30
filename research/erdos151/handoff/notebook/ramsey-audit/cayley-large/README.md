# Odd-order abelian Cayley comparison, without a generator bound

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G=Cay(A,S), where A is finite abelian, S=−S omits zero, and G is K₄-free. Write n=|A|, d=|S|, b for the number of bare directions, and ℓ for the number of edges of the link on S. Write β(G) for the largest set inducing no triangle and containing no bare edge, and H(n) for the minimum independence number at order n over triangle-free graphs.

## Quantitative bounds

1. **Degree.** The open neighborhood S is free, so β≥d. All its edges are in triangles through zero.
2. **Alteration.** There are nb/2 bare edges and nℓ/3 triangles. Sample vertices independently with probability p and delete a vertex from each sampled bare edge and sampled triangle. It follows that
   `β ≥ n max_{0≤p≤1} (p − bp²/2 − ℓp³/3)`.
   Bare directions are exactly the isolated vertices of the link, so ℓ≤(d−b)²/4 by Mantel's theorem. For b=0 and ℓ≥1, choose p=1/√ℓ to obtain β≥2n/(3√ℓ).
3. **Translate packing.** For any nonempty free set F, choose translation centers pairwise distinct and with no difference in `(F−F)∪(F−F+S)`. The corresponding translates are pairwise disjoint and anticomplete, so their union is free. The Cayley graph of forbidden differences has degree at most the size of this set minus one. Taking a greedy independent set of centers with F=S gives
   `β≥nd/|2S∪3S|`.
   In particular bounded additive tripling and doubling suffice asymptotically, without an assumption on the edge-colorability of the host.
4. **Two translates of an independent set.** For an independent set I of size a, the union of I and a translate is triangle-free. Over a uniform translation, the expected overlap is a²/n and the expected number of crossing bare pairs, counting multiplicity, is ba²/n. Removing one endpoint of each bare pair gives β≥2a−(b+1)a²/n. When b=0, using a=α(G)≥n/(d+1) gives β≥max(d,2n/(d+1)−n/(d+1)²)≥√(2n)−1.
5. **Low degree.** Molloy's K₄-free maximum-degree list bound gives an independent set of size at least n divided by ⌈800d ln ln d/ln d⌉ for sufficiently large d. Combined with the elementary independent set bound at small d, this is enough for β≥H(n) at all sufficiently large n whenever d≤(1/4000)√(n ln n)/ln ln n. The input Ramsey lower bound below gives H(n)≤(√(3/2)+o(1))√(n ln n). To check the numerical sufficient constant, for d≥n^0.49 the logarithm in the numerator is at least .49 ln n and the doubly nested logarithm in the denominator is at most ln ln n. For d<n^0.49 the greedy independent set bound already suffices. This estimate does not use the abelian group structure. [Molloy, The list chromatic number of graphs with small clique number](https://arxiv.org/abs/1701.09133).

By the primary lower bound R(3,k)≥(1/3+o(1))k²/ln k, the upper estimate H(n)≤(√(3/2)+o(1))√(n ln n) used above is valid. Thus for fixed ε>0 the degree test closes d≥(√(3/2)+ε)√(n ln n), and for b=0 the alteration test closes ℓ≤(8/27−ε)n/ln n, at all sufficiently large orders. These are exact β≥H(n) consequences within the displayed ranges, not just comparisons up to an asymptotic constant. [Campos, Jenssen, Michelen and Sahasrabudhe, A new lower bound for the Ramsey numbers R(3,k)](https://arxiv.org/abs/2505.13371).

## Elementary abelian 3

All edges belong to their affine line triangles, so b=0. Distinct directions a,b are independent in their 2-plane. The four inverse classes of the plane are represented by a,b,a+b,a−b. Both last classes cannot occur alongside the first two, since then the plane would be a clique. If three classes occur, the induced graph of each coset of the plane is K₃,₃,₃, with parts determined by the missing direction. Noncollinear triangles occur only within such planes, since their edge differences span an affine 2-plane.

Consequently the hypergraph on present directions, whose triples are the three directions of such planes, is linear: a pair of directions determines its plane and at most one triple. If it has h triples, then ℓ=d/2+6h. There is one reversal edge per direction in the link, and each noncollinear triple contributes the remaining six cross-direction edges of the K₃,₃ link in its plane. No cross-direction edge is counted twice. The alteration test therefore applies directly to the number of relation planes.

### An all-order exact class with arbitrarily many generators

Suppose relation triples can be ordered so each shares at most one direction with the union of its predecessors. An acyclic incidence graph is sufficient. Any such host admits good edge coloring. An isolated direction has edge-disjoint affine line triangles and is colored arbitrarily subject to bichromaticity. For each relation plane, work independently in every coset. Its graph is K₃,₃,₃. If one direction is already colored, its three parallel line triangles partition the coset and each meets all three parts. Assign a common rank within each line, with different ranks for different lines. Preserve the preassigned line colors, orient part pairs cyclically, and color each remaining edge by whether rank increases along its oriented part pair. In a triangle with two equal ranks the two off-rank edges have opposite colors. With three distinct ranks the three comparisons along the cyclic orientation cannot agree. A triangle with all ranks equal was already colored well. If no direction is preassigned, use any one to choose ranks and precolor its line triangles. This colors every line and noncollinear triangle, so the exact inequality follows.

Two arbitrary preassigned directions do not give the same extension theorem. For one K₃,₃,₃, `two.py` checks that only 19,212 of 46,656 individual bichromatic assignments to the six preassigned line triangles extend. The checker `plane.py` independently verifies all 216 assignments extend for one direction, agreeing with the direct proof above.

## Why universal edge coloring fails

Lu's K₄-free Folkman graph of order 9697 is a circulant of odd prime order. This excludes every proof via universal good edge coloring in odd abelian Cayley graphs. Its degree 1212 gives a large free set, so it is not a counterexample to β≥H(n). [Lu, Explicit Construction of Small Folkman Graphs](https://people.math.sc.edu/lu/papers/f234.pdf).

There is also a direct obstruction in elementary abelian 3. For any K₄-free Q on q vertices, take A=F₃^q and S={e_i−e_j: ij∈E(Q) in either orientation}. The basis vertices induce Q in this Cayley graph. In the link at zero, two oriented roots can be adjacent only when they share their first index, share their second index, or reverse each other. The common-index cases require the remaining index pair to be an edge of Q. This follows by subtracting the roots and checking how many nonzero coordinates remain. A reversal pair has no common link neighbor. Three pairwise adjacent nonreversal roots must share their first index throughout or their second index throughout. The three other indices then form a triangle in Q and with the common index give a K₄, contradiction. Thus the Cayley graph is K₄-free. The same proof works over every odd modulus ≥5, where reversal pairs are nonadjacent.

Choosing a K₄-free edge-Folkman Q shows ordinary edge coloring fails even for elementary abelian 3. This construction has only polynomial degree in q and exponential order, so it falls in the low-degree regime with large free sets. It does not address the central degree range around √(n ln n), when the relation planes need not admit the ordered extension and the additive sumset may be large.

The general odd-order inequality and the full elementary abelian 3 case remain open in these notes.
