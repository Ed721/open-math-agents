# Private-neighbor augmentation of two independent sets

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free of maximum degree at most d, and let I be a maximum independent set of size A. Put R=G−(I∪N_B(I)), with ambient bare neighbors N_B(I), and m=|R|. Each vertex of R lost at least one I-neighbor, since I is maximal. Thus Δ(R)≤d−1. Let J be maximum independent in R with size a, and let p count vertices of R−J with exactly one neighbor in J. All vertices private to a specified j∈J form a clique, since replacing j by any two nonadjacent private vertices would enlarge J. The clique has size at most two because G is K4-free. The same statement applies to I in G.

Write D=d−1, h for the number of vertices of degree D in J, and s=(d+3)a−2m. Counting the J-to-complement edges gives
  (D+4)a−2m >= sum_{j in J}(D−deg_R(j)) + 2a−p >= a−h+2a−p.
In particular, some max J has at least a−s vertices of degree D with two private neighbors.

For each such j, its two private neighbors are adjacent, so their two edges to j are nonbare. The vertex j has exactly one I-neighbor i since d is the ambient maximum and j lost at least one I-neighbor. The two private neighbors cannot both see i or K4 occurs. Choose one of them that does not see i. This chosen vertex individually extends I∪J to a free set: it has no bare I-edge by definition of R, has only the one already nonbare J-edge, and any triangle with I∪J would need j and i since both I and J are independent. Choose at most one such eligible vertex from each private pair. The resulting candidate graph has degree at most d−2, each candidate having at least one I-neighbor and one J-neighbor outside it. Taking an independent set of candidates therefore gives
  beta(G) >= A+a + ceil(2 max(0,a−s)/(d+2))
by the fractional relaxation of Reed's bound. This augmentation permits several added vertices and applies equally when bare edges exist.

There is also a separate unconditional refinement of the bound on a. Choose J among maximum independent sets minimizing total degree in R. Let H be the number of vertices of degree D in R. Any private neighbor of a degree-D vertex j of J is degree D too, by exchanging it for j. Therefore p<=min(2a,H+2a−3h), and the same count gives s>=max(0,a−floor(H/3)). A vertex of degree D in R has exactly one I-neighbor, so H≤2A.

## Numerical comparison

To rule out beta=k when n>M(k), use d=min(k,ambient degree bound), since every ambient open neighborhood is free. Reed gives A>=ceil(2n/(d+4)), and if bare maximum degree is b then m>=max(0,n−(b+1)A). The two private-neighbor inequalities above exclude integer values of A,a for a<=k−A. The independent two-layer bound also excludes if 4n>k(d+b+6), with d+5 replacing d+b+6 when b=0. For each k the tests grow only stronger as n increases.

The finite checker /tmp/ed151-sequential-private-check.py evaluates the published Ramsey lower-bound table at n=M_lower(k)+1 for k=13..22. The resulting all-order subclasses (b,d) are (0,20), (1,18), (2,17), (3,12), (4,10), (5,9), using the general base through n=66. For all these classes the two-layer bound is at least 4n/25, which settles k>=23. For that tail the checker verifies M(k)>=floor(25k/4) for k=23..45 by primary witnesses or Xu gluing, and adjoining a budget-23 witness with 23 marks adds at least 173 vertices, enough to induct simultaneously on higher k.

For arbitrary ambient degrees the method excludes k=13..21 and k=23 for b=0; k=13..18 and k=20 for b<=1; and k=13..17 for b<=2. The bare-free k=21 extension uses only the 130-vertex Wu–Su–Luo–Xu witness. At n=131,d=21, the weak sequential estimate leaves just A=11,a=10,m=120 and s=0; either refinement rules this out, and larger orders only help. The AlphaEvolve Table 1 claims R(3,22)>=132, but its public original witness directory has no matrix for this cell.

## Primary witness and theorem sources

- Reed relaxation as stated by Edwards–King, Theorem 1: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i4p48/pdf/
- Wu–Su–Luo–Xu 2010, Theorem 1, published 130- and 136-vertex construction parameters: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1n25/pdf . Reconstructed, symmetry- and triangle-checked matrices are in /tmp/ed151-ramsey-primary/{wu130,wu136}.matrix; their independence bounds are from the published theorem.
- Wu–Su–Luo–Xu 2009, M(16)>=91, M(18)>=105, M(20)>=121: https://doi.org/10.1016/j.aml.2008.04.010
- Exoo 81- and 110-vertex matrices: https://cs.indstate.edu/ge/RAMSEY/
- AlphaEvolve Table 1: https://arxiv.org/html/2603.09172v2 ; original public improved witness set: https://github.com/google-research/google-research/tree/master/ramsey_number_bounds/improved_bounds
- Coniglio et al., Table 7: https://arxiv.org/html/2608.18769v1#S7.T7
- Xu gluing: https://www.cs.rit.edu/~spr/PUBL/paper45.pdf
