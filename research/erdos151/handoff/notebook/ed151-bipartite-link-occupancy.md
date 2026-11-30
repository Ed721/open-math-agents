# Sharp occupancy charge for bipartite nonbare links

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let \(G\) be \(K_4\)-free. An ambient free set avoids triangles and ambient bare edges. Let \(\beta=\beta(G)\), \(L_n=\sqrt{n\log n}\), and \(H(n)\) be the least independence number of a triangle-free graph of order \(n\). The 2025–26 Ramsey construction gives \(H(n)\le(1+o(1))L_n\). The matching lower bound for \(H(n)\) is unproved. The conclusions below only use the stated upper bound. [Hefty–Horn–King–Pfender, Theorem 1.3](https://arxiv.org/html/2510.19718v3)

## Local bipartite partition-function estimate

Put \(\theta=\lambda/(1+\lambda)\), \(g=\log(1+\lambda)\). Take graphs \(F\subseteq J\) on the same \(r\)-vertex set with \(J\) bipartite, and write \(M\) for the expected size of a hard-core independent set \(I\) on \(F\) at fugacity \(\lambda\). Then
\[
\log Z_F-\log Z_J\le\frac{g}{2\theta}M .
\]

Indeed let \(A,B\) be the bipartition. Conditional on \(I_A=I\cap A\), the vertices in \(B\) unblocked by \(I_A\) are independent coins of parameter \(\theta\). Writing \(M_A,M_B\) for the respective mean occupancies, the free-energy identity and conditional entropy give
\[
\log Z_F
= {\cal H}(I_A)+M_A\log\lambda+\frac{g}{\theta}M_B
\le |A|g+\frac{g}{\theta}M_B .
\]
Swap sides and average. Since \(Z_J\ge(1+\lambda)^{r/2}\), this proves the bound. Using the larger lower bound \(\log Z_J\ge\alpha(J)g\) and \(M\le\theta r\) also yields the charge coefficient \((1-\alpha(J)/r)g/\theta\). Balanced complete bipartite \(J\) with empty \(F\) and \(r\lambda\to\infty\), \(\lambda\to0\), attains the limiting coefficient \(1/2\).

There is an exact identity for the shortfall in the first bound. If \(\pi_A,\pi_B\) are the marginals of \(I\), and \(\mu_A,\mu_B\) the product Bernoulli-\(\theta\) laws, then
\[
\frac{gM}{2\theta}-(\log Z_F-\log Z_J)
=\tfrac12[D(\pi_A\Vert\mu_A)+D(\pi_B\Vert\mu_B)]
 +\log Z_J-rg/2.
\]
Each term is nonnegative. Thus an improved global leading constant would follow from a systematic lower bound on the accumulated entropy or partition-function slack near extremal configurations.

## Closed-star inequality

Keep the ambient forbidden pairs and triples when restricting to \(S\subseteq V(G)\). Use the hard-core probability proportional to \(\lambda^{|I|}\) for its free sets. At \(v\in S\), reveal \(I\) outside its closed ambient neighborhood in \(S\). Let \(b\) be the number of viable ambient bare neighbors, and \(U\) the viable nonbare neighbors. Viable means individually permissible with the revealed set and \(v\) absent. Let \(J=G[U]\) and \(F\subseteq J\) consist of link edges whose endpoints have a common neighbor already selected in the exterior.

The partition contributions with \(v\) absent and present are \((1+\lambda)^b Z_F\) and \(\lambda Z_J\). Bare neighbors have no neighbors within \(N(v)\). Three vertices in the link cannot form a triangle, and the only new pair constraints in the absent branch are exactly \(F\). Thus with \(T=bg+\log Z_F-\log Z_J\), the conditional occupation of \(v\) is at least \(\theta e^{-T}\) and at most \(\theta\). With \(v\) absent, the mean occupancies of bare and nonbare neighbors are \(b\theta\) and \(M\). The actual conditional means, before conditioning on absence, are at least \(1-\theta\) times these. Averaging and applying Jensen give
\[
p_v\ge \theta\exp\!\left[-c_\lambda\sum_{u\in N_B(v)\cap S}p_u
-\frac{c_\lambda}{2}\sum_{u\in N_\nu(v)\cap S}p_u\right],
\qquad c_\lambda=\frac{(1+\lambda)^2\log(1+\lambda)}{\lambda}=1+O(\lambda).
\]
Here \(B\) is the ambient bare graph and \(N_\nu\) denotes the ambient nonbare neighborhood. This applies when all nonbare links are bipartite.

## Cheap nonbare edges and high-book links

Fix \(K=n^{o(1)}\). Call a nonbare edge low if it is contained in at most \(K\) ambient triangles, and high otherwise. It is enough to require bipartiteness on the subgraph of each link induced by its high neighbors. To see this, split viable link vertices into \(Q\) low and \(R\) high. First add the missing \(J\)-edges within \(R\) to \(F\), producing \(F^+\). Under the original \(F\)-measure, condition on \(I_Q\). The allowed \(R\) subset is then restricted only by unchanged \(Q\)-to-\(R\) interactions; its remaining constraint graph in \(F^+\) is the full induced \(J[R]\) on that allowed subset. Apply the local bipartite bound there. Use the original marginal law on \(I_Q\) and the conditional \(F^+\) law on \(R\) as a trial distribution in the Gibbs variational inequality for \(F^+\). This proves
\[
\log Z_F-\log Z_{F^+}\le \frac{g}{2\theta} M_R(F).
\]

Next add all missing edges incident to \(Q\), one at a time. In any hard-core graph at fugacity \(\lambda\), occupation of both endpoints of an unconstrained pair is at most \(\theta^2\), by conditioning on all but the second endpoint. Each edge insertion costs at most \(-\log(1-\theta^2)\) in log partition function. There are at most \(K|Q|\) such missing edges, since the degree of viable vertex \(u\) in \(J\) is at most the ambient triangle-codegree of \(uv\). Also every \(u\in Q\) in the original \(F\)-measure has occupation at least \(\theta(1-\theta K)\), by the union bound on neighbors. Hence the additional cost is at most \(o(1)M_Q(F)\) when \(\lambda K=o(1)\).

We obtain symmetric charges, uniform on all current restrictions, of \(1+o(1)\) on bare edges, \(1/2+o(1)\) on high nonbare edges and \(o(1)\) on low nonbare edges. Choose \(\lambda\to0\) with \(\lambda K=o(1)\) and \(\log(1/\lambda)=o(\log n)\).

## Mean-degree comparison

More generally suppose local inequalities \(p_v\ge\theta\exp(-\sum_u c_{vu}p_u)\) hold in every restriction with symmetric nonnegative weights \(c_{vu}\). If the mean weighted degree is at most \((\rho+o(1))L_n\) with fixed \(\rho>0\), then
\[
\liminf \frac{\beta}{L_n}\ge \frac1{2\rho}.
\]
For completeness, delete a maximum-weighted-degree vertex whenever that degree is greater than \((1+\varepsilon)\rho L_n m/n\) at current order \(m\). A fixed small \(\delta>0\) ensures the process cannot reach \(m=\delta n\): the weight removed would exceed \((1+\varepsilon)\rho(1-\delta^2+o(1))nL_n/2\), contrary to the initial total. In the retained set, summing local inequalities and applying Jensen gives \(u\ge\theta e^{-Du}\) for its mean occupancy and weighted-degree cap \(D=(1+\varepsilon)\rho L_n m/n\). Thus \(\beta\ge mW(\theta D)/D\), with \(W\) the Lambert inverse and \(W(\theta D)=(1/2+o(1))\log n\). Let \(\varepsilon\) decrease to zero.

In particular, let \(a\) and \(s\) be limiting fractions of all ambient edges that are bare and low nonbare, respectively. The mean ordinary degree is at most \(\beta\), since all open neighborhoods are free. With bipartite high-neighbor links, the new charges imply
\[
\liminf\frac{\beta}{L_n}\ge \frac1{\sqrt{1+a-s}},
\]
where a zero denominator means divergence. For \(s>a\) this proves the exact integer inequality \(\beta\ge H(n)\) at all sufficiently large orders, allowing positive bare density and a positive proportion of high-book edges. When the mean bare degree is \(o(L_n)\), the lower leading constant is at least one without any assumption on the low-edge fraction, and hence \(\liminf\beta/H(n)\ge1\); this alone gives no eventual integer comparison. If the mean degree is at most \((1-\varepsilon)\beta\), the lower constant improves by the factor \(1/\sqrt{1-\varepsilon}\). Thus any asymptotic counterexample in the negligible-bare, bipartite-link class must have mean degree \((1-o(1))\beta\).

## Fractional coloring and variable root weights

The pointwise exponential inequality has a fractional counterpart. For a root \(v\), let \(D_v=\sum_u c_{vu}\) be its ambient row sum and \(t_v=W(\theta D_v)\). The tangent inequality to the exponential gives
\[
\frac{e^{t_v}p_v}{\theta(1+t_v)}
 + \frac{\sum_u c_{vu}p_u}{1+t_v}\ge 1.
\]
Build a fractional free coloring by continuously filling each vertex's coverage to one, at each step sampling free sets from the hard-core distribution on the vertices not yet filled. Turn the current distribution into interval weights by scaling it until the next vertex fills. At the fill-time of \(v\), integrating the displayed inequality shows the elapsed time is at most \(e^{t_v}/[\theta(1+t_v)]+D_v/(1+t_v)=D_v/W(\theta D_v)\). At \(D_v=0\) take the limiting value \(1/\theta\). This proves a fractional coloring by ambient free sets with these local deadlines. It is the local-occupancy fractional filling argument on a hereditary set system. [Davies–Kang–Pirot–Sereni](https://arxiv.org/abs/2003.14361)

For differing link types, one may also choose nonnegative root multipliers \(w_v\le C\) for a fixed \(C\). If \(U=\sum_v w_v=\Theta(n)\), weighted log-sum gives
\[
\sum_v w_v\log(\theta/p_v)\ge U\log(\theta U/M)-O(n),
\qquad M=\sum_v p_v.
\]
Indeed it is minimized at \(p_v=Mw_v/U\), and \(\sum w_v\log w_v\le U\log C\). The pointwise inequalities upper bound this expression by \(M\max_u\sum_v w_v c_{vu}\). This supplies type-sensitive bounds from the maximum weighted incoming charge, without assuming directed charges can be trimmed symmetrically.

For example, with mean bare degree \(o(L_n)\), remove \(o(n)\) vertices to leave maximum bare degree \(o(L_n)\). If nonbare charges are bounded above by \(\kappa_v+o(1)\) out of root \(v\), use multipliers inverse to the charges, with a fixed positive lower cap on the charges. The incoming charge contributed by nonbare neighbors is then at most \(\beta\) and the bare contribution is \(o(L_n)\). For available fixed coefficients \(\kappa_v\ge1/2\), one gets
\[
\liminf\frac{\beta}{L_n}\ge
\sqrt{\frac12\liminf\frac1n\sum_v\frac1{\kappa_v}},
\]
allowing zero weight on unclassified roots. In particular the leading coefficient one still holds if only \(1-o(1)\) of the links are bipartite, with arbitrary remaining links.

## Robust almost-bipartite links

It is enough for the relevant link to have a distribution on induced bipartite subsets retaining every vertex with probability \(h=1-o(1)\), uniformly over the roots. This is inherited by every induced subset. To check the charge, condition on the complement of a sampled bipartite subset \(U\). The conditional hard-core graph in \(U\) is bipartite, so the partition inequality and the variational bound for the complement give, after averaging over \(U\),
\[
\log Z_F\le(1-h/2)rg+\frac{h g}{2\theta}M,\qquad
\log Z_J\ge(h/2)rg.
\]
For \(h\ge0.9\) and \(\lambda\le0.1\), the general entropy upper bound \(\log Z_F\le M[1+\log(\lambda r/M)]\) together with the lower bound above forces \(M\ge\theta r/8\). Thus the gap coefficient is at most \([h/2+8(1-h)]g/\theta=1/2+o(1)\). The same proof applies to the high-neighbor links only.

One sufficient condition is odd girth \(\omega(\log n)\) in all relevant links. In each component choose independent exponential shifts of rate \(2\log n/R\), with integer \(R\) satisfying \(2R+1\) strictly below the odd girth and \(R/\log n\to\infty\). Assign a vertex to the center maximizing shift minus graph distance. Except with probability \(1/n\), all shifts are at most \(R\), so each cluster is contained in a ball of radius \(R\). Such a ball is bipartite by BFS levels. At any given vertex, the winning score exceeds the next by more than two with probability at least \(\exp(-4\log n/R)\): condition on all other shifts for each candidate winner, use the exponential memoryless tail beyond its winning threshold, then sum over winners. Keep only vertices with this margin when all shifts are at most \(R\). A kept vertex has all its neighbors assigned to the same center, since scores change by at most one per unit distance. The retained graph is bipartite and each vertex survives with probability \(1-o(1)\). Thin the retained set further to equalize its retention probabilities if desired. Another sufficient condition is homomorphism of the relevant links into odd cycles with lengths tending to infinity, by omitting a uniformly random target label.

## Exact finite orientation criterion

In a graph with bipartite nonbare links, make \(X\) whose vertex labels are the connected components of the nonbare links. An original nonbare edge \(uv\) joins the component at \(u\) containing \(v\) to the component at \(v\) containing \(u\). Pick a shore bit \(c_u(v)\) in each local component. The equations
\[
z_{C_u}+z_{C_v}=1+c_u(v)+c_v(u)\pmod2
\]
give compatible orientations of the original edges and make every triangle a directed cycle, when solvable. The right side sums to zero on the triangle cycles in \(X\). In particular the equations are solvable whenever those triangle cycles span its binary cycle space. Coloring oriented edges by whether they agree with a fixed total ordering gives a good edge coloring, and hence the exact comparator at every order. General locally bipartite graphs may have extra homology cycles, so the cyclic orientation is not automatic. Good edge coloring itself is automatic when every link is bipartite: delete and restore vertices, coloring the restored spokes by a proper coloring of the forward link. The existing forward-link theorem even allows one exceptional edge per link component. The orientation criterion concerns the stronger directed-cycle property. [Forward-link theorem](../../LinkElimination.lean)


## Audit against forward-link colorability

If every link is bipartite, greedy spoke extension proves the exact comparison irrespective of bare density. If only \(o(n)\) vertices have nonbipartite links, deleting them produces a colorable graph on \(n-o(n)\) vertices. The elementary inequality \(H(n)\le H(n-r)+H(r)\), proved by disjoint union of two triangle-free extremizers, shows that this gives the relative asymptotic result already, since \(H(r)=o(L_n)\) for \(r=o(n)\). The genuinely additional regimes above are the high-neighbor condition restricted to long-book edges, the corresponding degree/short-book strict bounds, and near-bipartite links without a small exceptional vertex set.

There are nongood graphs on the \(L_n\) scale in the high-neighbor class for which no deletion of \(o(n)\) vertices makes the graph good-colorable. Fix an edge-minimal \(K_4\)-free Folkman graph \(F\) of order \(s\), so every edge of \(F\) is in a triangle. Take \(T\) to be a tripartite-block graph of order \(m\) from the \(s=3\) Morris–Sahasrabudhe–Verstraëte construction, deleting all ambient bare edges of \(T\). The deletion preserves every triangle and hence its \(O(L_m)\) maximum triangle-free induced order. Its links are bipartite because distinct block links are disjoint, and it has no bare edges. Now take the Cartesian product \(F\square T\), with edges changing exactly one coordinate along an edge of the corresponding factor. Each triangle, and every larger clique if present, would lie entirely in a factor fiber. Thus the product is \(K_4\)-free and has no bare edges. Its \(m\) disjoint \(F\)-fibers force at least \(m\) vertex deletions for a good coloring. All \(F\)-fiber edges are low for fixed \(K\) larger than \(|F|\), and the high-neighbor link at every product vertex is an induced subgraph of a \(T\)-link. The free number lies between \(\beta(T)\) and \(s\beta(T)\), hence is \(\Theta(L_{sm})\). In particular this is a genuinely nongood family on the required scale, not an \(o(n)\)-exception application of forward-link coloring. [Tripartite block construction](https://arxiv.org/html/2607.16118v1#S2) · [Finite edge-Folkman graph](https://arxiv.org/abs/1207.3750)

A bare-free elementary version uses \(T=K_{t,t,t}\). All vertices lie in cores and all long-book links are bipartite, but only \(O(n)\) edges come from the fixed cores, against \(\Theta(n^2)\) total. Thus positive vertex density of cores alone need not impose a positive fraction of short-book edges. In the scale-tight MSV product, too, the fixed copies themselves add only \(O(n)\) edges, whereas \(e(T)=\Omega(mL_m)\) follows from its \(O(L_m)\) free upper bound and the locally bipartite mean-degree lower estimate.

## Strict core packing and conditional density

If all high-neighbor links are bipartite, the subgraph on high edges alone is good-colorable by greedy forward-link coloring. Every noncolorable core therefore contains a low edge. A packing of edge-disjoint cores of bounded size covering a fixed positive fraction of all edges forces a fixed positive low-edge fraction. More generally it suffices to assign nonnegative weights to cores, with total weight at least \(\eta e(G)\) and at most one unit of weight incident to any ordinary edge. Count one low edge per weighted core to get \(e_{\rm low}\ge\eta e(G)\). With negligible bare fraction, this gives a strict leading gap by the mixed-book inequality. A packing by vertices only gives \(O(n)\)-scale information and does not imply this argument.

There is a separate strictness criterion from the local KL identity that measures the density of constraints actually blocked by selected exterior vertices. It works in the high-neighbor sector. In the mixed-book argument, reveal the exterior and then condition on the low-neighbor choices in the original absent-vertex measure. Write \(F'\subseteq J'\) for the resulting viable high graph pair, \(r\) for their order and \(M\) for the \(F'\)-occupation. Let \(p_u\) be its vertex occupations. Suppose \(F'\) contains a subgraph \(F_0\) with at least \(cr/\theta\) edges and maximum degree at most \(C/\theta\), for fixed \(c,C>0\). Summing over all vertices, put \(S=\sum_u(1-p_u/\theta)\).

For a vertex \(u\), the hard-core coin identity gives \(1-p_u/\theta\) as the probability that some \(F'\)-neighbor is occupied. Let \(X\) count its occupied \(F_0\)-neighbors. The two-point bound \(\mathbb P(x,y\in I)\le\theta\min(p_x,p_y)\) implies \(\mathbb E X^2\le(1+\theta\Delta(F_0))\mathbb E X\). Cauchy–Schwarz on the event \(X>0\) therefore gives
\[
1-p_u/\theta\ge \frac{\sum_{w\in N_{F_0}(u)}p_w}{1+\theta\Delta(F_0)}.
\]
Sum over \(u\) and use \(\sum_w d_{F_0}(w)p_w\ge\theta(2e(F_0)-\Delta(F_0)S)\). This yields
\[
S\ge \frac{2\theta e(F_0)}{1+2\theta\Delta(F_0)}
\ge \delta r,\qquad \delta=\frac{2c}{1+2C}.
\]
On \([0,\theta]\) the Bernoulli relative entropy to parameter \(\theta\) has second derivative at least \(1/\theta\), giving
\[
\frac12\sum_u D(\mathrm{Ber}(p_u)\Vert\mathrm{Ber}(\theta))
\ge \frac{1}{4\theta}\sum_u(\theta-p_u)^2
\ge \frac{\theta r\delta^2}{4}\ge\frac{\delta^2}{4}M.
\]
The sum lower-bounds half the two side marginal divergences by entropy subadditivity. The local log-gap therefore saves at least \(\delta^2M/4\) from the baseline \(M g/(2\theta)\). The same conclusion, with saving \(\delta M\), follows if \(\alpha(J')\ge(1/2+\delta)r\), using the partition-function part of the slack identity.

Suppose these dense blocked states account for at least a fixed fraction \(\eta\) of summed conditional high occupation \( \sum_v \mathbb E M_v\), with expectations over the sampled exterior and low choices as above. Apply the variational conditioning argument for the high split while retaining the saving. Summing the resulting star log-charges gives an upper bound by the bare and cheap contributions plus \((1/2-\eta\delta^2/4+o(1))\Delta(G)\sum_v p_v\). The factor from conditioning on the root being absent is \(1+O(\lambda)\). If the mean bare degree is \(o(L_n)\), first trim the few vertices with \(d_B\) exceeding \(o(L_n)\), and apply the stated condition on that retained restriction. Jensen and \(\Delta(G)\le\beta\) now give
\[
\liminf\frac{\beta}{L_n}\ge \frac{1}{\sqrt{1-\eta\delta^2/2}}>1.
\]
Thus blocked-edge density gives a concrete strictness test even if the short-book fraction is small. There is no established implication from positive core vertex coverage to the required sampled blocked-edge density.

The unrestricted leading constant-one comparison and an asymptotic disproof both remain open in this investigation.
