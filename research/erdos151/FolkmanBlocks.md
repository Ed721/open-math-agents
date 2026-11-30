# Testing the sharp-order Erdős–Rogers constructions

Write L=√(n log n) with natural logarithms. There are K₄-free graphs in which every set of C·L vertices contains an edge-Folkman graph, yet the exact Erdős 151 inequality holds for these graphs for all sufficiently large n. Here an edge-Folkman graph has no red/blue edge coloring avoiding monochromatic triangles. The assertions about every C·L vertices and the inequality can hold on the *same* graphs.

The tripartite construction in Section 2 of Morris, Sahasrabudhe and Verstraëte admits a good edge coloring. Every surviving edge belongs to a unique block, and every triangle belongs to a single block. Color one pair of parts red and the other two pairs blue in each block. Section 6 of the same paper allows **any fixed K₄-free graph Q** in place of the triangle template. By Theorem 6.1 one can choose the construction so that every set of at least C_Q·L vertices contains a copy of Q. Choosing Q edge-Folkman makes every colorable induced subgraph smaller than that threshold. The tripartite coloring argument cannot cover this version. [Construction, Observation 2.2 and Theorem 6.1](https://arxiv.org/html/2607.16118v1#S6)

## An independent-set estimate for all outcomes

Let s=|V(Q)|. With the constants actually used in the paper, every sufficiently large outcome of the construction satisfies

    α(G) ≥ (2²⁴/(s log(4s)) − o(1)) L.

In particular the coefficient is greater than 2,600 for the 786-vertex K₄-free edge-Folkman template of Lange, Radziszowski and Xu. This is more than enough for β≥H(n), since every independent set is free and H(n)≤(1+o(1))L. The conclusion applies to the indicated parameter choice; changing block sizes and intensities changes the estimate. [786-vertex template](https://arxiv.org/abs/1207.3750) · [Ramsey lower bound](https://arxiv.org/abs/2510.19718)

By the two edge removal rules every edge at a vertex v has a unique block. If two neighbors of v are adjacent, the triangle they make with v lies wholly in a block, so those two spokes have the same block. The graph on the neighbors in any one block has a proper s-coloring inherited from the blow-up of Q. The link therefore has a proper s-coloring over all its blocks.

There are at most 2m blocks, each with at most ℓ vertices, where equation (10) gives m=2⁴⁴s³√n(log n)³ᐟ² and ℓ=2⁻³⁷s⁻¹√(n/log n), with negligible integer roundings. Thus the mean degree is at most 2mℓ²/n=(2⁻²⁹s+o(1))L. At least n/2 vertices have degree at most D=(2⁻²⁸s+o(1))L. Restrict to these vertices. All neighborhood colorings restrict as well. [Parameters and deletion steps](https://arxiv.org/html/2607.16118v1#S2.SS1)

For completeness, in any N-vertex graph of maximum degree at most D whose neighborhoods are h-colorable, the uniform random independent set I has mean size at least

    (1−o(1)) N log D / (4D log(4h))

for fixed h as D tends to infinity. Condition on I outside the closed neighborhood of a vertex v. The neighbors still available when v is absent induce some h-colorable graph F on m' vertices. Write Z for its number of independent sets. One part of a coloring has at least m'/h vertices, so m'≤h log Z/log 2. For a uniform independent set of F with mean size t, Jensen's inequality at x=1/(4h) gives

    Z xᵗ ≤ Σ_{J independent in F} x^|J| ≤ (1+x)^m'.

It follows that t≥(1−1/(4 log 2))log Z/log(4h)≥log Z/(2 log(4h)). The conditional probability of choosing v is 1/(1+Z)≥1/(2Z). The conditional expected number of chosen neighbors is Zt/(1+Z)≥log Z/(4 log(4h)). Average over the exterior and a uniformly chosen v. If p=E|I|/N then the expected number of chosen neighbors is at most Dp. Jensen now gives p≥exp(−4D log(4h)p)/2. Inverting this increasing exponential inequality gives the claimed estimate. This is the local random-independent-set method. [Alon, *Independence numbers of locally sparse graphs*](https://www.cs.tau.ac.il/~nogaa/PDFS/indrams1.pdf)

Apply it with N≥n/2 and h=s. Substituting the displayed D and log D=(1/2+o(1))log n yields the stated coefficient. More generally a fixed bound h on the local chromatic numbers and mean degree at most ρL gives liminf β/L≥1/(32ρ log(4h)) by this proof. This also identifies a quantitative obstacle for a proposed disproof based on increasing the density of these Folkman blocks.
