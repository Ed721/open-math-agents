# Occupancy conditioned outside a closed star

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free. A free set contains no ambient bare edge and no ambient triangle. Keep those ambient constraints when restricting to S⊆V(G). Draw I among the free subsets of S with probability proportional to λ raised to its cardinality, with λ>0. Write θ=λ/(1+λ), and let Z_J(λ) be the hard-core partition function of an ordinary graph J.

## Exact conditional partition function

Fix v∈S and reveal I outside the closed ordinary neighborhood of v in S. Call an open neighbor viable if it does not complete an ambient bare edge or an ambient triangle with the revealed selection alone. Write b for the number of viable bare neighbors of v and U for the viable nonbare neighbors. Let L=G[U]. Define F⊆L by putting xy in F when a revealed selected vertex is a common neighbor of x and y.

A bare neighbor of v has no adjacency to any other neighbor of v. An edge between two neighbors is itself nonbare because it forms a triangle with v. Three neighbors cannot form a triangle because G is K4-free. There is no constraint that contains v and a vertex outside its closed neighborhood. The conditional contributions with v absent and present are therefore (1+λ)^b Z_F and λ Z_L, respectively. In particular, putting
$$
T=b\log(1+\lambda)+\log Z_F-\log Z_L,
$$
we have θ exp(−T)≤Pr(v∈I | exterior)≤θ.

## Fractional chromatic bound

Suppose each link induced by nonbare neighbors has fractional chromatic number at most χ≥1. Every induced subgraph on r vertices of such a link has an independent set of size at least r/χ. For any nonempty U put r=|U| and M=E_F|I| under the graph hard-core measure. Entropy subadditivity and concavity of binary entropy h give log Z_F≤r h(M/r)+M log λ, while log Z_L≥(r/χ)log(1+λ). Hence
$$
\log Z_F-\log Z_L\le \kappa_\lambda(\chi)M,\qquad
\kappa_\lambda(\chi)=\log\frac{\lambda}{(1+\lambda)^{1/\chi}-1}.
$$
Indeed, with a=log(1+λ)/χ the quotient [h(y)+y log λ−a]/y is maximized at y=1−exp(−a). The sign of its derivative is the sign of log(1−y)+a. For empty U the gap is zero. Uniform lower bounds on all induced link independence ratios suffice in place of fractional coloring.

Conditional on the exterior and on v absent, the mean bare occupancy is bθ and the mean nonbare occupancy is M. Since the probability of v absent is at least 1−θ, averaging gives
$$
E T_v\le c_b\sum_{w\in N_B(v)\cap S}p_w+c_\nu\sum_{w\in N_G(v)\cap S\setminus N_B(v)}p_w,
\qquad
c_b=(1+\lambda)\log(1+\lambda)/\theta,\quad
c_\nu=(1+\lambda)\kappa_\lambda(\chi),
$$
where p_w=Pr(w∈I). Let D be the maximum weighted degree in G[S], giving ambient bare edges weight c_b and all other edges weight c_ν. Jensen over the exterior and a uniform root gives u≥θ exp(−Du) for the mean occupancy u. Hence
$$
\beta(G)\ge |S|W(D\theta)/D,
$$
with the expression interpreted as |S|θ at D=0. One can use a separate χ_v at each root. This replaces the nonbare charge at w by the sum of (1+λ)κ_λ(χ_v) over its nonbare neighbors v.

## Consequence at the Ramsey scale

Put L_n=sqrt(n log n). If the mean ambient bare and nonbare degrees are at most (ρ_b+o(1))L_n and (ρ_ν+o(1))L_n for fixed χ, set ρ=ρ_b+(log χ)ρ_ν. For fixed ρ>0 the bound gives
$$
\liminf \beta(G)/L_n\ge 1/(2\rho).
$$
Take λ=(log n)^−2 so the two edge weights tend to 1 and log χ. For any ε>0, delete a maximum-weighted-degree vertex from the current graph of order m whenever that degree exceeds A L_n m/n for A=(1+ε)ρ. If the process reached order δn, it would have removed weight greater than (A/2)(1−δ²+o(1))nL_n, exceeding the initial total of at most (ρ/2+o(1))nL_n for a fixed sufficiently small δ>0. In the remaining linear-size restriction, apply the finite bound with D replaced by A L_n m/n. The solution to u≥θ exp(−Du) is decreasing in D, so this replacement is valid. Uniformly for δn≤m≤n, W(A L_n mθ/n)=(1/2+o(1))log n. Let ε decrease to zero. When ρ=0 the same argument applies with every positive bound on the normalized total edge weight.

The Ramsey construction R(3,k)≥(1/2+o(1))k²/log k implies H(n)≤(1+o(1))L_n. Thus a fixed strict margin ρ<1/2 proves the exact integer comparison β(G)≥H(n) for all sufficiently large orders in this class. The argument imposes no triangle count bound. For instance, χ=5/2 and vanishing normalized bare degree permit mean nonbare degree below 0.545L_n with a fixed margin. [Hefty, Horn, King and Pfender](https://arxiv.org/abs/2510.19718)

## Missing link edges and their blockers

Let Q have the edges of L missing from F. Additional pointwise upper bounds on log Z_F−log Z_L are τ(Q) log(1+λ) and |E(Q)| log(1/(1−θ²)), where τ is the minimum vertex-cover size. For the first bound, delete a covering set C from F and L. The residual graphs coincide, and deleting C from F costs a partition-function factor of at most (1+λ)^|C|. For the second bound, add the missing edges one at a time. Each addition removes configurations containing a specified pair. Single-vertex conditional occupancy is at most θ, so each pair has occupancy at most θ² before its edge is added. The pointwise minimum with the entropy bound can be used in the Jensen step.

A further bound uses a random minimum cover of the actually occupied missing edges. Sample I under the measure on F, remove a deterministically chosen minimum cover K of L[I], and write s=E|K|. The remaining set J is independent in L. The entropy bound H(I)≤H(J)+H(K), followed by the Gibbs variational inequality for J and binary entropy for K, gives log Z_F−log Z_L≤r h(s/r)+s log λ. In particular, s≤θ²|E(Q)| since the cover number is at most the number of occupied missing edges.

For a link edge xy, all common neighbors of x and y other than v are outside the closed star and form an ordinary independent set C. The edge is missing from F exactly when none of C is selected. Conditional on memberships outside C, let Z count the viable vertices of C. These vertices are selected independently with probability θ, so the missing-edge probability is E(1+λ)^−Z. A large mean of Z alone gives no useful upper bound on this expectation. For example, give xy a common-neighbor set C of size r as well as v, and place bare edges of a complete bipartite graph between C and a new independent set D of size r. This is K4-free. Conditional on x and y absent, the measure on C∪D is the ordinary hard-core measure of K_{r,r}. As rλ→∞ with bounded λ, the mean occupancy of C diverges but C remains empty with probability tending to 1/2. The viability count Z is r when the selected set in D is empty and zero otherwise.

## Limitation of a uniform pointwise charge

Use an apex with link the balanced r-fold independent blow-up of C5 and with empty exterior. The host is K4-free and has no bare edges. Here χ_f(L)=5/2, F is edgeless, and M=5rθ. A two-class independent set gives Z_L≥(1+λ)^{2r}. Every independent set is supported on at most two independent classes of C5, so Z_L≤11(1+λ)^{2r}. For λ→0 with rλ→∞, the ratio (log Z_F−log Z_L)/M tends to 3/5. More generally, taking a balanced blow-up of any fixed triangle-free link J gives ratio 1−α(J)/|J| under the same scaling.

Every open neighborhood is free, so Δ≤β(G). With only this estimate on the degrees and a uniform charge κ on nonbare edges in the no-bare case, the occupancy argument gives a leading constant 1/sqrt(2κ) at the Ramsey scale. Thus this route requires κ≤1/2 to reach leading constant 1 from those inputs. The C5 example rules out such a uniform pointwise charge even at χ_f≤5/2. Sharper results could use the distribution of the revealed exterior, or a relation between weighted degrees and the global extremal parameter. The local example does not rule out either.
