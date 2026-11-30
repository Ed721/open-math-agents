# Weighted root-link covers for free-set occupancy

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Use L=sqrt(n log n), and let B be the graph of the ambient bare edges of a K4-free graph. At each root v choose an arbitrary set C_v within its open neighborhood. It can cover all or only some edges of the triangle link L_v=G[N(v)]. Write U for the set of triples (v,{u,w}) with uw in L_v and both endpoints outside C_v. These triples are rooted, so one ambient triangle may contribute to U up to three times.

**Theorem.** Suppose along a graph sequence that the mean bare degree is at most rho L, the mean of |C_v| is o(n/L), and |U|/n is at most L n^(gamma+o(1)) for a fixed 0<=gamma<1/2. Then liminf beta/L >= (1/2-gamma)/rho. In the special case C_v covers all of L_v for each v, gamma=0 is available independently of the number of ambient triangles. In particular beta>=H(n) eventually if rho<1/2 in this special case.

**Proof.** For u define r_u=#{v:u in C_v}, and t_u as the number of triples (v,{u,w}) in U with u an endpoint. Then sum r_u=sum |C_v| and sum t_u=2|U|. Delete vertices with r_u>sqrt((n/L) avg(r)) (omit this step if avg(r)=0), or with t_u>log(n) max(1,avg(t)). The two discarded sets have o(n) vertices by Markov. Both loads can only decrease on restriction. Maintain the original bare and triangle constraints, restrict C_v to retained vertices, and then apply the mean-bare-degree greedy trimming in Occupancy.md. The remaining S has order m=Omega(n), max bare degree at most (1+epsilon)(1+o(1)) rho L m/n, and both load bounds.

Under hard-core fugacity lambda, let theta=lambda/(1+lambda), p_u=P(u in I), ubar=sum p_u/m, and q be the mean probability of no triangle blocker at a root. A blocker at a root either has an occupied member of C_v or is an uncovered rooted pair. For the latter, joint probability is at most theta(p_u+p_w)/2, since conditioning on all other vertex memberships gives individual occupation probability either 0 or theta. Summing gives
  1-q <= (1/m) sum_u p_u (r_u + theta t_u/2).
If beta=O(L) along the subsequence, ubar=O(L/n). With lambda=n^(-gamma-o(1))/polylog(n), choose the subpolynomial factor to guarantee theta max t_u ubar=o(1). Also max r_u ubar=o(1), so q=1-o(1). The conditional bare-neighborhood occupancy inequality from Occupancy.md gives the asserted leading constant. For beta/L unbounded there is nothing to check.

There is a weighted form. Instead of charging a selected cover vertex u a unit at root v, use min(1,theta deg_{L_v}(u)). Given u present, the chance that some link-neighbor w is also present is at most that weight, by the union bound and conditional pair estimate. This permits choosing C_v as a minimum-weight vertex cover (or an arbitrary partial cover) depending on lambda, then trimming by the mean weighted r-load. In the full-cover case it suffices directly that
  (1/n) sum_v sum_{u in C_v} min(1,theta deg_{L_v}(u)) = o(n/L)
with lambda=n^(-eta+o(1)) for eta in [0,1/2), lambda=o(1); the resulting constant is (1/2-eta)/rho. Restricted link degrees only decrease.

**Example of a distinction from inexpensive pair promotion.** Take disjoint blocks, each comprising an independent apex part size s joined completely to a balanced blow-up of C5 with five parts of size D. This is K4-free. Heavy vertices have link K_(s,2D), so use a cover of size s. Apex vertices have a cover of size at most 5D, so the average cover is at most 2s. If D is a constant multiple of L and s is roughly D/log² n, this is o(n/L), although the triangle count per vertex is of order sD=n^(1-o(1)). In each block any promotion set meeting each ambient triangle at most once chooses an independent set of each apex's spokes. The blow-up of C5 has independence number 2D, so such spokes hit at most 4D² of the 5D² triangles at one apex. Each heavy-heavy promoted edge can hit at most s other triangles. Consequently shrinking total triangles by an order of magnitude requires at least a constant times nL promoted pairs across the blocks. The cover estimate has no corresponding promotion cost.

**Relation to Erdős 802.** The primary OpenAI preprint, Theorem 1.1 and Proposition 6.1, gives alpha >= c_r n log(d)/d with c_r=1/(16D_r), D_r=3+(3/2) B_r and B_r the weighted triangle constant. Directly using alpha<=beta and d<=beta yields only the leading coefficient sqrt(c_4/2) in the near-critical degree scale. Even an asymptotically optimal generic triangle-free constant for this inequality would yield the coefficient 1/sqrt(2) by this direct substitution. The main improvement here instead comes from analyzing failure of a triangle blocker in a particular hard-core neighborhoods distribution, incorporating concentration on link-vertex covers.

Primary sources:
- https://github.com/openai/math/blob/main/preprints/A-Logarithmic-Independence-Bound-for-Clique-Free-Graphs-September-25-2026/paper.pdf
- https://arxiv.org/abs/1606.01043
- https://arxiv.org/abs/2510.19718
