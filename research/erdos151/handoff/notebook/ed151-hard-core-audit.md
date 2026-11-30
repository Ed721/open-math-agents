# Audit of hard-core measure on free sets

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Fix a K4-free ambient graph G. Write B for its bare spanning graph, t(v) for the number of ambient triangles at v, and beta for the maximum free set size. The free sets form a downward-closed system with minimal forbidden sets consisting of bare edges and triangles. Give a free set I probability proportional to lambda^|I| for lambda>0. Write p_v=P(v in I), u=sum_v p_v/n, theta=lambda/(1+lambda) and C=(1+lambda)^2 log(1+lambda)/lambda.

## Local law and averaged inequality

Condition on I outside the closed B-neighborhood of v. The bare neighbors of v are independent in the ambient graph: an edge between two such neighbors would put both incident edges in a triangle. Every forbidden set therefore contains at most one bare neighbor. A forbidden set containing both v and a bare neighbor is just their bare edge. Ambient triangles through v use no bare neighbor. Given the outside configuration, let Z be the number of bare neighbors individually available when v is absent. Their possible inclusion decisions then have weight (1+lambda)^Z. If v is unblocked by triangles, adding v contributes a competing weight lambda because all its bare neighbors must be absent. If it is blocked, v contributes weight zero. Therefore the conditional probability of v being chosen when unblocked is lambda/(lambda+(1+lambda)^Z), at least theta*exp(-log(1+lambda)*Z). Also the conditional probability of v being absent is always at least 1/(1+lambda). Hence
    E|I intersect N_B(v)| >= lambda/(1+lambda)^2 E Z.

Let q be the mean probability v is triangle-unblocked. Jensen over a uniformly random vertex and the conditional outside configuration, restricted to unblocked outcomes, proves if q>0
    u >= q theta exp(-C b_hat u/q),
where b_hat = (sum_v d_B(v) p_v)/(n u). The weighted degree appears because sum_v E|I intersect N_B(v)| = sum_v d_B(v) p_v.

For distinct vertices x,y, downward closure gives P(x in I | y in I)<=theta: map a free set containing x and y to its set with x deleted, compare their fugacity weights, and keep y fixed. In particular P(x,y in I)<=theta min(p_x,p_y), and p_v<=theta. Summing the violated-triangle indicators for blocked vertices and applying min(a,b)<=(a+b)/2 yields
    1-q <= theta t_hat u,   t_hat=(sum_v t(v) p_v)/(n u).
Each triangle is counted once for each choice of its blocked vertex. The factor 1/2 is canceled because each occupied endpoint of a triangle is counted in two of its opposite pairs. In addition
    1-q <= 3 theta^2 T/n,
where T is the total triangle count. Thus q >= 1 - min(theta t_hat u, 3 theta^2 T/n). With global maximum degree Delta and triangle edge codegree kappa, one also has
    t_hat <= kappa(Delta-b_hat)/2,
since t(v) is half the sum of the triangle codegrees on the nonbare edges incident to v. This is stronger than a uniform triangle maximum when most occupancy is in vertices whose degrees are almost all bare. The main lower bound is increasing in q (at fixed u and b_hat), so any positive lower bound on q can be substituted.

## Asymptotic audit and degree-tail version

Put L=sqrt(n log n). To examine failure of a proposed bounded-constant lower bound one may assume beta=O(L), giving u<=O(L/n). Suppose t_max=max_v t(v)<=L n^(gamma+o(1)). Choosing lambda=1/(log^2 n max(1,t_max/L)) gives q=1-o(1). If max bare degree is <=rho L for fixed rho>0, taking logs of the averaged inequality gives
    beta/L >= (1/2-gamma)/rho - o(1).
For 0<=gamma<1/2 this implies the exact Erdős 151 inequality for all sufficiently large graphs in the class with rho<1/2-gamma, using H(n)<=(1+o(1))L. The same implication holds under the directly weaker cap b_hat<=rho L for the chosen fugacity. [Triangle Ramsey upper bound for H](https://arxiv.org/abs/2510.19718)

A degree-tail condition can replace the maximum. For a chosen d_0 >= 0, put E_+=n^(-1) sum_v (d_B(v)-d_0)_+. Since p_v<=theta,
    b_hat u <= d_0 u + theta E_+.
Set lambda=1/(log^2 n * max(1,t_max/L,E_+)). The extra term in the exponential is o(1). If d_0<=rho L, t_max/L<=n^(gamma+o(1)), and E_+<=n^(eta+o(1)) for nonnegative gamma,eta, the same calculation yields
    beta/L >= (1/2-max(gamma,eta))/rho - o(1)
whenever max(gamma,eta)<1/2. In particular this is a mean-bare-degree theorem with d_0 equal to the mean if its mean positive deviation is subpolynomial, or more generally if that deviation costs no extra exponent. It also covers a small set of outlier vertices without their maximum degree entering.

In either application one may replace t_max/L in the lambda denominator by min(t_max/L,sqrt(3T/n)). If the second term wins, q=1-o(1) follows from the triangle-count bound, without the assumption beta=O(L) for that part. If triangle density is highly concentrated, it can save an exponent.

## Why the plain mean upgrade requires more information

The conversion b_hat<=ordinary mean is invalid in general. For a clean example at fugacity 1, choose a triangle-free graph J on m vertices with alpha(J)<=m/5, available by triangle Ramsey constructions. For D large compared with m, take a disjoint union of m copies of K_{D,D} and 2D copies of J, so both kinds of components have the same total order. The first kind has degree D and occupancy tending to 1/4. The second kind has mean occupancy at most 1/5 and degrees below m. The covariance of degree and occupancy is positive for large D, as its between-kind term grows linearly in D and the within-kind term is bounded by m. This example concerns the conversion in isolation, and does not have beta=O(sqrt(n log n)).

Even keeping all the individual exponential lower inequalities does not suffice algebraically. Consider an unbalanced complete bipartite graph with parts m=floor(n^.4) and n-m and lambda=1/log^2 n. There are no triangle blockers. Set fake occupancies
    p_large=theta exp(-C m theta/2),
    p_small=theta exp(-C (n-m) p_large).
For large n, p_small>=theta/2. Both sets obey 0<=p_v<=theta and every local lower inequality p_v>=theta exp(-C sum_{w in N_B(v)}p_w). Yet total fake occupancy is O(m/log^2 n), much smaller than n log(d_bar)/d_bar for its ordinary mean bare degree d_bar=Theta(m). The graph's actual independent sets are large. This shows an average-degree proof needs an additional property of the genuine hard-core law or a different measure, beyond these local inequalities. The tailored degree-tail condition above gives a valid partial average-degree statement.
