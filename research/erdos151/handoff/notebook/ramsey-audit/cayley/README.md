# Six-pair abelian Cayley graphs

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

**Result.** Let A be a finite abelian group of order coprime to 6. Let S⊆A−{0} be the union of at most six inverse pairs, and suppose its Cayley graph is K₄-free. Then the edges admit a red–blue coloring with no monochromatic triangle. A symmetric coloring constant on generator classes exists exactly when S contains no full doubling cycle of length five. Such a cycle is supported on a cyclic subgroup of order 31. The result uses a finite integer-lattice replay.

For Erdős 151, retain the red edges and all ambient bare edges. This gives a spanning triangle-free graph, and every independent set therein is free in the original host.

## Integer relation search

Choose one representative a_i of each inverse pair. A map from Z^m sending its basis vectors to these representatives has a kernel L. A zero relation a−b−c=0 with a,b,c signed representatives corresponds to a link edge at 0. It is a triangle relation whose associated inverse classes may be colored together only if they do not all receive the same color. There are no singleton row relations in the admissible host: a relation supported on one coordinate would force a_i=0 or 3a_i=0. For distinct link vertices, the list of all other signed relation rows, up to overall sign, captures every possible triangle. Link triangles at 0 are exactly K₄s containing 0, and translation takes any K₄ to one containing 0.

Maintain a subgroup B of relations that are known to hold in a host. Start at the zero group. A node is discarded if B implies a_i=0, a_i=±a_j, or a link triangle. Otherwise choose any candidate two-coloring of the inverse pairs respecting all known triangle relations. For every still-unknown additive relation monochromatic under this coloring, explore the child obtained by adjoining that row. If a host already realizes B, either the chosen coloring works there or the host realizes at least one child. A node where no such child can be needed is certified. A node with no surviving coloring must be handled separately. The search checks that all nondiscarded nodes of this kind have an odd cycle in the graph of two-class relations.

All operations are over the integers. Store the row Hermite basis of B, saturated at 2 and 3. A finite abelian group of order coprime to 6 has injective multiplication by 2 and 3. Therefore if a nonzero linear combination of basis rows is divisible by either prime p, dividing this combination by p produces a relation that also holds. Each such strict saturation step has index p between the old and new lattices. A row basis has no such additional divisions exactly when its images mod p are linearly independent. Saturating at 3 after 2 preserves 2-saturation: for any relation 2x in the enlarged lattice, some 3-power multiple of 2x is in the old lattice, so the corresponding 3-power multiple of x is also there. Canonical row Hermite form allows exact memoization. Appending a nonmember row always strictly enlarges the relation subgroup. Strict enlargements terminate, since a rank increase is finite and a same-rank increase strictly decreases the index in the saturation. The source checks arithmetic intermediates to guard against integer overflow.

Every two-class relation has the form a_j=±2a_i or the reverse. Since doubling permutes inverse classes in odd order, the graph of such relations consists of paths and cycles. A three-cycle would force the order of its elements to divide 2³−1=7 or 2³+1=9. In a group coprime to 6 only 7 is possible, and the six signed generators make a clique on the subgroup of order 7. With at most six inverse pairs the only remaining odd cycle has length five. Its order divides 2⁵−1=31 or 2⁵+1=33. Order 11 from the latter case makes a clique there, so only 31 remains. Conversely the triangles (0,a,2a) around this cycle enforce five alternating class colors, which is impossible.

## Ordinary coloring in the order-31 cases

Normalize the cycle on Z₃₁ to the inverse pairs with representatives (1,2,4,8,16). Multiplication by powers of 2 and sign change is transitive on the ten signed steps. In the link at 0, the neighbors of 1 are 2,16,−1, no two joined. Thus this graph is K₄-free and every triangle is an arithmetic progression with step a_i, since these three possibilities normalize to (0,1,2), (0,16,1), and (−1,0,1).

Orient each edge of class i in direction +a_i and give {x,x+a_i} the color equal to the parity of the representative of x/a_i in {0,…,30}. The two short edges of a progression have opposite parity except when x/a_i=30. In that case both have even parity and the long edge starts at x/(2a_i)=15, odd. This explicitly colors the five-pair example without monochromatic triangles.

If there is a sixth class outside this cyclic subgroup, no triangle can use it. Indeed one such occurrence in a relation would put the generator inside the subgroup, and two same-sign occurrences would put twice the generator inside, also impossible in the odd quotient. Two opposite signs would leave a zero generator, and three occurrences would require 3-torsion or a zero generator. Color the cyclic cosets as above and the extra edges arbitrarily.

If the sixth class is inside the cyclic subgroup, the unused classes have two orbits under powers of 2, represented by 3 and 5. The 3-class produces a K₄ on {0,1,2,3}. For the 5-class, use the shifted parity

  color({x,x+a_i}) = ((x/a_i − s_i mod 31) mod 2) XOR b_i,

with s=(0,1,1,0,2) and b=(0,1,0,1,1). For {x,x+5} as x ranges from 0 to 30, use `1000101000001010000010100000111`. The independent checker verifies every edge, all triangles, and absence of K₄ in both order-31 cases.

## The large-prime transfer from F₁₀₀₉

For an alternative check, all nontrivial relation rows in the field proof have Euclidean norm at most √5, and the degenerate-label queries e_i and e_i±e_j are shorter. Thus every minor of a stack of original relation rows and one query has absolute value at most (√5)^6=125. It follows that its rank and every queried row-span membership over F₁₀₀₉ agree with those over Q. If a query belongs to the rational span of the branch rows, a nonzero rank minor D obtained from those rows gives D times that query in their integer span. In a group whose prime divisors all exceed 125, multiplication by D is injective. All implications used by the finite-field search transfer. The reverse implication from group kernel membership is unnecessary, because the search branches on any monochromatic relation not yet forced.

## Replay

```sh
g++ -std=c++20 -O3 -Wall -Wextra lattice.cpp -o lattice
for m in 1 2 3 4 5 6; do ./lattice "$m"; done
python3 verify31.py
```

The integer search has no external dependencies and carries out no generator-isomorphism quotient. The exceptional counts are lattice states under the stated search procedure, not counts of isomorphism types.

| Inverse pairs | States visited | Odd-doubling terminal states |
|---:|---:|---:|
| 1 | 1 | 0 |
| 2 | 1 | 0 |
| 3 | 30 | 0 |
| 4 | 237 | 0 |
| 5 | 25,315 | 384 |
| 6 | 1,159,383 | 25,344 |

The direct palette checker verifies 155 bichromatic triangles in the five-pair graph and 217 in the six-pair graph. Build and verification ran on the original test machine.

## Ordinary coloring when every triangle is an arithmetic progression

There is no generator-count bound if every triangle uses only two inverse classes. Such triangles have the form {x,x+a,x+2a}. Give paths and even cycles of the doubling graph alternating class colors. For odd cycles, choose representatives a_i=2^i a_0 until the last step, where doubling returns ±a_0. All these elements generate the same cyclic subgroup of odd order N. Work within each coset, using any common origin for its coordinates.

Color the directed edge from x to x+a_i by the parity of (x/a_i−s_i) mod N, XOR a fixed phase b_i. The two short edges only agree when x/a_i=s_i−1. At that defect, let q_i be the parity of the shifted coordinate of the long edge in its prescribed direction. The phase requirement is then b_{i+1} XOR b_i = 1 XOR q_i. A reversal at the final doubling step uses the other endpoint as the start of the long edge. With all shifts zero the long coordinate at every defect, including a reversed final step, is (N−1)/2. If N≡3 mod 4 no shifts or phases are needed. If N≡1 mod 4, set s_1=1 and all other shifts zero. This changes the incoming defect long coordinate from (N−1)/2 to (N−1)/2−1. The outgoing defect for class 1 starts at coordinate zero and has long coordinate zero, so its parity stays even. All other defects retain even parity. Thus XOR q_i = 1, making the phase equations consistent around an odd cycle. An odd doubling component in a group of order coprime to 6 has at least three classes, so class 1 is not the final step.
