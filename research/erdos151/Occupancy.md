# A free-set bound in terms of the mean bare degree and the number of triangles

Write β(G) for the largest free set in a K₄-free graph and H(n) for the smallest independence number of a triangle-free n-vertex graph. Let L=√(n log n), using natural logarithms. Let B consist of the ambient bare edges, and let T count triangles. Suppose along a sequence of graphs

    2e(B)/n ≤ ρL,       3T/n ≤ L n^(γ+o(1)),

where ρ>0 and 0≤γ<1/2 are fixed. Then

    liminf β(G)/L ≥ (1/2−γ)/ρ.

In particular the exact inequality β(G)≥H(n) holds at all sufficiently large orders in this class whenever ρ<1/2−γ. This uses H(n)≤(1+o(1))L, from the lower bound on R(3,k) proved by Hefty, Horn, King and Pfender. Neither strict inequality at the boundary nor the unrestricted conjecture follows. [Ramsey construction](https://arxiv.org/abs/2510.19718)

## Conditional occupation of a bare neighborhood

Restrict the ambient bare edges and triangles to any vertex subset S of size m>0. Do not introduce new bare pairs after restriction. Give each valid set I in S probability proportional to λ to the power |I|, with λ>0. Put θ=λ/(1+λ), let p_v be the inclusion probability, and write u=Σp_v/m. The argument uses the hard-core neighborhood calculation for triangle-free graphs, with an additional event at v for a pair in an ambient triangle. [Davies, Jenssen, Perkins and Roberts](https://arxiv.org/abs/1606.01043)

For v∈S condition on I outside the closed bare neighborhood of v. Distinct bare neighbors of v cannot be adjacent in the ambient graph, since that would put a bare edge in a triangle. Hence no constraint contains two of those neighbors. Every triangle at v uses two vertices outside its closed bare neighborhood. Let U_v be the event that no such pair at v is already present. Let Z_v count bare neighbors that are individually available given the exterior and with v absent. Conditional on v being absent, each of these Z_v neighbors is independently present with probability θ. The conditional probability of v is zero off U_v and is λ/(λ+(1+λ)^Z_v) on U_v. In particular

    p_v ≥ θ E[1_{U_v} exp(−Z_v log(1+λ))],
    E|I∩N_B(v)| ≥ θ(1−θ) E Z_v.

Average over a uniform v, and write q for its probability of U_v. Jensen conditional on U_v then gives

    u ≥ qθ exp(−C D u/q),       C=(1+λ)² log(1+λ)/λ,

where D is any upper bound on the maximum bare degree in S. Indeed the mean of E|I∩N_B(v)| is at most Du, and discarding outcomes off U_v only reduces the sum of the nonnegative Z_v. Here q>0 because the empty valid set has positive probability.

Given the membership of every vertex except x, its occupation probability is zero or θ, by downward closure of the constraint system. Hence P(x,y∈I)≤θ min(p_x,p_y). Sum this over the pairs opposite a root in each surviving triangle. A given triangle xyz contributes at most θ(p_x+p_y+p_z) after bounding each minimum by the average of its two arguments. Consequently

    1−q ≤ θ t u,

where t is the maximum number of remaining triangles at one vertex of S. These estimates also prove, for the full vertex set, versions with D and t replaced by their averages weighted by p_v.

## Passing from means to a large induced restriction

Here is a trimming argument using only elementary counting. Remove vertices lying in more than log(n) times the original mean number of triangles per vertex. This removes at most n/log(n) vertices (if T=0 remove none). The remaining set has size N=(1−o(1))n, maximum triangle incidence at most t₀=max(1,(3T/n)log n), and mean restricted bare degree at most (1+o(1))ρL. Fix ε>0, and choose 0<δ<1 with (1+ε)(1−δ²)>1. Put d₀=nρL/N. Repeatedly delete a current vertex of maximum bare degree. For some remaining set S with m≥δN the maximum bare degree is at most

    D = (1+ε) d₀ m/N.

Otherwise the total bare edges deleted down through order ceil(δN) would exceed (1+ε)d₀/N times the sum of those orders, hence exceed Nd₀/2 for all sufficiently large N. The original number of bare edges is at most Nd₀/2. This selection keeps the triangle bound t₀, and every valid set in S remains ambient free.

It suffices to work on a subsequence where β/L stays bounded. Then u≤β/m=O(L/n). Take

    λ = 1 / [log²(n) max(1,t₀/L)].

The blocker estimate gives 1−q=O(1/log n). Also C=1+o(1), and log(Dθ)≥(1/2−γ−o(1))log n. The local inequality, on putting x=CDu/q, says x exp(x)≥CDθ. Since log(CDθ) tends to infinity, this implies x≥(1−o(1))log(CDθ). Finally m/D=N/[(1+ε)d₀]=(1−o(1))n/[(1+ε)ρL]. Substituting into β≥mu and then taking ε down to zero proves the asserted liminf.

If at most a fraction a>0 of all graph edges are bare, 2e(B)/n≤aΔ(G)≤aβ(G) because every open neighborhood is free. On a subsequence with finite limit b=β/L, use ρ arbitrarily close to ab from above. This gives b≥√((1/2−γ)/a). For γ=0 it exceeds 1/√2 whenever a<1.

## A finite criterion

For fixed λ, μ>0 and a chosen minimum retained size m₀, write P=e(B)+μT and R=Σ_{j=m₀}^n j. Greedily delete a vertex maximizing d_B(v)+μ t(v) on the current set. This is its exact decrement in P. Hence there is a remaining set S of order m≥m₀ on which every such charge is at most mP/R. Otherwise more than the initial potential would be removed.

For target k≥1 let K=k−1 and q₀=1−θPK/(μR). If q₀>0 and

    K/m₀ < q₀ θ exp(−C PK/(R q₀)),

then β≥k. Indeed β≤K would give u≤K/m, hence Du≤PK/R, tu≤PK/(μR) and q≥q₀ on the chosen S. The local lower bound for u now exceeds K/m₀, a contradiction.

## Replacing some triangle constraints with pairs

One may start with any set M of nonbare edges such that no ambient triangle uses two of them. Use B∪M as the pair constraints and discard triangles hit by M. Every set satisfying these stronger constraints is ambient free. Each pair-neighborhood is still independent in the ambient graph, since a triangle on two spokes cannot involve an ambient bare edge or two M edges. The remaining triples at v use no pair-neighbor of v. Thus the local proof and the two mean bounds apply with the enlarged pair count and only the surviving triangle count. This can remove many triangles at low pair cost when their common edges can be chosen in this way.
