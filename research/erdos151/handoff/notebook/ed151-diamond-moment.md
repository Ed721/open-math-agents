# Diamond moments and a high-codegree obstacle

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

For a K4-free graph G, put c_{uv}=|N(u)∩N(v)| for all unordered vertex pairs, and define
  Q = sum_{uv∈E} binom(c_{uv},2) = sum_{xy∉E} e(G[N(x)∩N(y)]).
The identity counts diamonds by their unique central edge or missing edge. Uniqueness holds because K4 is forbidden. Each common-neighborhood graph is triangle-free. If S=sum_{xy∉E} c_{xy}, define mu_eff=(sum_{xy∉E} c_{xy}²)/S, with value zero when S=0. Then Q≤mu_eff S/4≤mu_eff n Δ²/8 by Mantel and by counting all wedges. The smaller substitute 4Q/S is also valid.

Let T count triangles and m=e(G). Cauchy–Schwarz on the edge codegrees gives (3T)²≤m(2Q+3T), and solving gives
  T≤m/3 + sqrt(2mQ)/3 ≤ nΔ/6 + n Δ^(3/2) sqrt(mu_eff)/(6 sqrt(2)).
Here μ_eff is at most the maximum nonedge codegree but can be much smaller, and the observable 4Q/S can be zero even for large common neighborhoods.

## Exact asymptotic comparison under the moment condition

Suppose there are no ambient bare edges. Sample vertices with probability p and remove one member of every surviving triangle. This gives beta≥np−Tp³. For T≥n/3 use p=sqrt(n/(3T)) to obtain beta≥2n^(3/2)/(3 sqrt(3T)); if T<n/3 take p=1.

Write L=sqrt(n log n). In any hypothetical counterexample beta<H(n)≤(1+o(1))L, so Δ≤(1+o(1))L. For every fixed ε>0, the condition
  mu_eff ≤ (128/81−ε) sqrt(n)/(log n)^(7/2)
implies T≤(4/27−Ω(ε))n²/log n and hence beta≥(1+Ω(ε))L, a contradiction. Thus this is an exact eventual case. In the range mu_eff≤n^γ for fixed γ<1/2, the same argument in the critical degree regime gives a polynomially larger free set, of order n^(5/8−γ/4) up to logarithms. For mu_eff=O(log n), it gives Ω(n^(5/8)/(log n)^(5/8)).

One may check the moment condition on a retained set of size (1−o(1))n, since no new bare constraints should be introduced: it suffices that the original graph was ambient bare-free, and any triangle-free set in the restriction is then free in the original. With nonzero bare edge count, sampling yields np−e_Bp²−Tp³ instead. This gives the same strict comparison constants if the mean bare degree is o(n/L) at the displayed moment threshold.

## Spectral formulation and obstruction

For a d-regular graph let λ be the largest absolute adjacency eigenvalue after excluding the leading d. Since sum_{x,y} c_{xy}²=tr A⁴≤d⁴+λ²nd, Cauchy–Schwarz bounds T by O(sqrt(n d^5)+n d λ). At d≤O(L), a sufficient spectral condition is λ=o(sqrt(n)/(log n)^(3/2)), which implies T=o(n²/log n). A high λ at the complementary polylogarithmic scale does not itself imply a sparse cut; ordinary Cheeger bounds provide such information only much closer to the leading eigenvalue.

Morris–Sahasrabudhe–Verstraëte's Section 2 tripartite-block construction is deterministically good-edge-colorable. Their first deletion assigns each surviving edge to a unique block, and their second deletion puts each surviving triangle inside a block. Color one pair of parts red and the other two pairs blue in each block. This proves the exact comparison for those graphs, including with any surviving ambient bare edges. The same paper's Theorem 6.1 permits arbitrary K4-free templates, however, and an edge-Folkman template gives examples in which any induced good-edge-colorable graph has only O(L) vertices. Thus low diamond moment is a meaningful sufficient condition, while general high concentration cannot be discharged merely by claiming that most vertices lie in tripartite or good-colorable pieces.

Primary sources:
- Morris–Sahasrabudhe–Verstraëte, §§2 and 6: https://arxiv.org/html/2607.16118v1
- Hefty–Horn–King–Pfender: https://arxiv.org/abs/2510.19718

## A complementary dense-link case

The exact comparison also holds at every order if every nontrivial connected neighborhood component has minimum degree strictly greater than two fifths of its own order. This is a lower edge-codegree condition inside each local component, and is compatible with arbitrarily large nonedge codegrees and diamond moments.

Indeed, a triangle-free component with shortest odd cycle of length ℓ≥5 has at most two neighbors on that cycle from any vertex. A cycle vertex has no chord by shortestness. Three or more neighbors from an outside vertex partition the odd cycle into cyclic gaps of size at least two; some odd gap then has size at most ℓ−4 and with the outside vertex gives a shorter odd cycle. So the sum of degrees on this cycle is at most twice the component order, forcing minimum degree at most 2/5 of that order. Thus the hypothesis makes every neighborhood bipartite. Vertex deletion preserves bipartite neighborhoods, and any good edge coloring extends across one deleted vertex by coloring its spokes according to a bipartition of its link. This supplies a good coloring and hence the exact triangle-free comparator. The strict threshold is the triangle-free case of Andrásfai–Erdős–Sós: https://doi.org/10.1016/0012-365X(74)90133-2 .
