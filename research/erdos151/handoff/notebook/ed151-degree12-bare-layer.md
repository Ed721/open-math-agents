# Degree twelve with at most three bare neighbors per vertex

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free, with ambient maximum degree at most twelve. A set is free if it contains no triangle and no ambient bare edge. This note proves the exact Erdős 151 comparison at every order when the maximum ambient bare degree is at most three. It also gives finite coverage with bare degree four.

## Two layers

For each vertex v form two labeled copies v0 and v1 and join the two copies. On every ambient edge uv join ui to vi for equal indices. On every ambient bare edge join ui to vj also for unequal indices. The resulting simple graph X has order 2n. An independent set in X projects injectively to a free set in G because the two labels give a proper bipartition, and every bare edge creates conflicts in all four combinations.

A clique in X using distinct base vertices projects to an ambient clique, hence it has size at most three. If both copies of v appear, any additional base vertex w has a bare edge vw. No two distinct additional base vertices can then appear, since their adjacency would give an ambient triangle containing a bare edge. Thus the largest possible clique of X has size four. Each copy of v has degree 1+d_G(v)+d_B(v). By the fractional relaxation of Reed's bound (see Edwards–King, Theorem 1), for maximum bare degree b,
  beta(G) >= alpha(X) >= 4n/(18+b).

The useful vertex-dependent form is beta(G) >= 4n/[6+max_v(d_G(v)+d_B(v))]. If there are no bare edges, clique number three in X improves the additive constant 6 to 5.

## Two successive independent sets

Take any maximal independent set I of G, and delete I and all its bare neighbors. The residual R has max degree at most eleven since maximality ensured that each residual vertex had at least one neighbor in I. By fractional Reed, there is an independent J in G[R] of size at least ceil(2|R|/15). The union I+J is bipartite, has no bare internal or crossing edge, and so is free. Quantitatively,
  beta(G) >= |I| + ceil(2 max(0,n−|I|−|N_B(I)|)/15).
For b<=3 take I maximum: |I|>=ceil(n/8) by fractional Reed in G. At n=67,68, the displayed bound is at least
  9 + ceil(2(n−36)/15) = 14.
To see monotonicity in |I| using the crude bound |N_B(I)|<=4|I|, increasing |I| by one decreases the ceiling term by at most one.

## Ramsey comparison at every order

Use the project’s verified comparison for all n<=66. For n=67,68 the previous argument gives 14 and the 73-vertex Kolodyazhny witness gives H(n)<=14. For n>=69 let k=ceil(4n/21), which is at least 14. It suffices to prove M(k)>=floor(21k/4), where M(k) is the largest triangle-free order with independence number at most k.

Use the explicit lower bounds M(14)>=73, M(15)>=78, and M(16)>=91. For k=17..27, Xu gluing gives M(k)>=91+M(k−16)+(k−16), and the small witness bounds M(1..11)>=[2,5,8,13,17,22,27,35,39,46,52] suffice by direct substitution. For k>=28 induct by adjoining a 14-budget witness with 14 marks on each side, adding at least 87 vertices. This exceeds ceil(21*14/4). Any witness whose independence is strictly smaller than its budget can be padded with isolated vertices to supply its marks.

For b=4 use the same bound ceil(2n/11) and the Exoo witness with M(15)>=81. This yields the comparison at n=72–73,78–81 and all n>=83. For the all-orders tail, use M(k)>=floor(11k/2) for k=16..31, from the 91-vertex budget-16 witness and Xu gluing with budgets 1..15. Then induct by adjoining the same 16-mark block, adding at least 107 vertices. The orders 67–71,74–77,82 remain open for b=4 in this argument.

## Sources

- Fractional Reed bound, Edwards–King, Theorem 1: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i4p48/pdf/
- Kolodyazhny matrix source, independently checked exhaustively earlier: http://aluarium.net/forum/wiki-article-17.html
- Explicit 78-vertex witness: https://fabiofurini.github.io/ramsey-number-lower-bounds/witness.html?m=3&n=16
- Wu–Su–Luo–Xu 91-vertex witness: https://doi.org/10.1016/j.aml.2008.04.010
- Independent-mark gluing: https://www.cs.rit.edu/~spr/PUBL/paper45.pdf
- Exoo 81-vertex matrix, independently checked exhaustively earlier: https://cs.indstate.edu/ge/RAMSEY/cay316.81.5.34
