# Strongly regular graphs and the triangle-free comparison

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Write β(G) for the maximum vertex set containing neither a triangle nor an ambient bare edge. Let H(n) be the minimum independence number of a triangle-free n-vertex graph. Every open neighborhood in a K4-free graph is free, so β(G)≥Δ(G).

## A power gap from nonedge codegrees

Let d be the maximum degree, b the number of bare edges and T the triangle count of a K4-free graph. Write c(uv)=|N(u)∩N(v)|. Double counting induced diamonds gives
$$
\sum_{uv\in E(G)}\binom{c(uv)}{2}
=\sum_{uv\notin E(G)}e(G[N(u)\cap N(v)])
\le\frac14\sum_{uv\notin E(G)}c(uv)^2.
$$
Indeed an adjacent pair has independent common neighbors by K4-freeness, and an arbitrary common neighborhood is triangle-free as a subset of an open neighborhood. The left counts a diamond by its internal edge, the right by its missing edge. By Cauchy and the identity ∑_{edges} c=3T, writing m=e(G), the left side is at least (3T)^2/(2m)−3T/2 (with T=0 when m=0).

If the squared nonedge codegree sum is O(d^4), then m≤nd/2 yields T=O(nd+√n d^(5/2)). Suppose also b=O(n^(13/9)). If d≥n^(5/9) the open neighborhood suffices. Otherwise T=O(n^(17/9)). Sample vertices independently with probability p=c n^(−4/9) for a sufficiently small fixed c. Delete one vertex from every sampled bare edge or triangle; the expected surviving size is at least np−bp²−Tp³=Ω(n^(5/9)). Thus β(G)=Ω(n^(5/9)) for this whole class. This assumes only a squared nonedge-codegree bound and a bare-edge count. It imposes no minimum degree. In particular if max nonedge codegree is O(d²/n), the squared bound follows.

For a K4-free strongly regular graph (n,d,λ,μ), when λ=0 the graph itself is triangle-free; every edge is bare and β(G)=α(G)≥H(n). When λ>0 there are no bare edges. If d≥(n−1)/2 then β≥d≥H(n), because disjoint edges handle even order, and C5 plus disjoint edges handles odd orders n≥5 with independence number (n−1)/2. Order 1 is triangle-free. At order 3 a triangle has β=2, so the small dense cases also hold. Otherwise μ(n−d−1)=d(d−λ−1) implies μ≤2d²/n. The squared nonedge-codegree theorem therefore applies, proving β=Ω(n^(5/9)) uniformly over all strongly regular examples with λ>0. In particular, β≥H(n) at all sufficiently large orders since H(n)=O(√(n log n)). No hypothesis on which parameter sets exist is necessary. [Kim, The Ramsey number R(3,t) has order of magnitude t²/log t](https://onlinelibrary.wiley.com/doi/10.1002/rsa.3240070302)

The strong-regular link also gives an explicit form. It is λ-regular and triangle-free on d vertices. Count its length-two paths at the middle, or over its nonadjacent endpoint pairs which share at most μ−1 other neighbors:
$$
\lambda(\lambda-1)\le(\mu-1)(d-1-\lambda).
$$
For μ≥2 this implies λ²≤μd. For μ=1 it implies λ≤1, and such triangles have edge-disjoint edge triples and can be 2-edge-colored. For d≤(n−2)/2 and μ≥2, alteration with p=√(2/(dλ)) gives
$$
\beta(G)\ge\max\left(d,\frac{2\sqrt{2}\,n}{3\sqrt{d\lambda}}\right)
\ge(2^{5/4}/3)^{4/9}n^{5/9}.
$$
The sharper local trace condition comes from fixing v and summing e(L[N(x)∩N(v)]) over x outside its closed neighborhood, with L=G[N(v)]. Each link edge has λ−1 outside common neighbors (none in L, because that would give K4). Every outside x contributes at most ⌊μ²/4⌋ by triangle-freeness. Hence
$$
d\lambda(\lambda-1)\le2(n-d-1)\lfloor\mu^2/4\rfloor.
$$

## Parameter reduction through order 410

The Python script /tmp/ed151-srg-params.py tests necessary conditions in the primitive branch λ≥4. It uses the basic SRG parameter identity, the trace condition above, triangle and degree integrality, and the restricted eigenvalue multiplicity condition. Namely the two restricted eigenvalues are (λ−μ±√D)/2 with D=(λ−μ)^2+4(d−μ). In the square case their multiplicities are positive integers with sum n−1 and forced trace zero including d. In the nonsquare case the conjugate eigenvalues have equal multiplicities, so n is odd and 2d+(n−1)(λ−μ)=0. This test does not assume the parameter list or graph isomorphism types are classified. The additional inequalities d≥2λ and n−3d+3λ≥0 count the outside vertices seeing exactly one or none of a fixed triangle. The λ≤3 branch is covered by the book-three comparison theorem already established in the project. Disconnected strongly regular graphs are disjoint unions of equally sized cliques, and the complementary disconnected case is complete multipartite. With K4 forbidden the clique sizes, or numbers of parts respectively, are at most three, so direct coloring applies.

The H upper bound table uses the published order-99 triangle-free witness with independence at most 17 and the distance-list certificates of orders 150 through 410 listed in Proposition 12. For smaller orders it uses (order, independence) pairs (1,1),(2,1),(5,2),(8,3),(13,4),(17,5),(22,6),(27,7),(35,8),(39,9),(66,13). Witnesses can be combined by disjoint union and trimmed to target order. The (66,13) pair is the locally kernel-checked Kolodyazhny construction. [Nagda–Raghavan–Thakurta witness](https://arxiv.org/abs/2603.09172v5) · [Circulant certificates, Table 7 and Proposition 12](https://arxiv.org/html/2608.18769v1#S7.SS4)

The scan leaves four parameter tuples from orders at most 410 after the open-neighborhood and elementary alteration tests: (162,23,4,3), (300,26,4,2), (342,33,4,3), and (352,39,6,4). An earlier trace-weaker scan also left (280,36,8,4), excluded by 1008>243·4 in the sharper trace test above. The three following arguments handle all except (352,39,6,4).

## Random priorities for (300,26,4,2)

Give every vertex an independent uniform priority on [0,1]. Retain each vertex that is not the least-priority member of any triangle. Every triangle loses its minimum. Conditional on a vertex priority, its higher-priority neighbors are independently selected with probability q, uniform on [0,1] when averaging over the root priority. The vertex survives iff these neighbors are independent inside its link.

A 4-regular link on 26 vertices has an independent six-set by the greedy degree bound. Use the four link edges at each of those six centers as a star group, with no edges repeated. Treat 28 remaining edges separately. For a star group, the probability there is no edge with two selected endpoints is 1−q+q(1−q)^4. For a single edge, it is 1−q². The no-edge events for all groups are decreasing on independent Bernoulli choices, so positive association implies the probability of their intersection is at least the product. Thus the expected size is at least
$$
300\int_0^1(1-q+q(1-q)^4)^6(1-q^2)^{28}\,dq>38.
$$
The strict inequality is exact by expanding the polynomial and integrating monomials, as replayed by /tmp/ed151-srg-priority.py. Hence β≥39, which matches the published witness upper bound H(300)≤39.

## One-pivot groups for μ=3

Fix A=N(v), and let M=n−d−1 be the number of outsiders other than v. Each outsider x has a triangle-free trace on three A-neighbors. Let e_x be its number of trace edges (0,1,2). Exactly 3−e_x different anchors s in the trace can be dropped from A to make x compatible; they are all three vertices, the edge endpoints, or the path middle. Group all compatible outsiders at pivot s. They are a subset of N(s), hence triangle-free. The only remaining obstacle to adding several of them to A−s is a mixed triangle with two group vertices x,y and a retained anchor z. The conflict graph joins x,y if this occurs. Such a z is nonadjacent to s by K4-freeness. The pair s,z has three common neighbors, already including v and x, so it has at most one other group vertex. Since there are at most 2−e_x possible retained trace neighbors z nonadjacent to s for x, its conflict-graph degree is at most 2−e_x.

For (162,23,4,3), M=138 and ∑e_x=dλ(λ−1)/2=138. The total group sizes sum to 3·138−138=276. Some anchor group has at least twelve outsiders. Its conflict graph has maximum degree two and therefore an independent four-set, giving β≥23−1+4=26≥H(162).

For (342,33,4,3), M=308 and ∑e_x=198. The conflict graphs themselves are triangle-free of maximum degree two. Any such graph has an independent set of size at least n_0+n_1/2+2n_2/5 with n_i its number of degree-i vertices. Check on components (isolates, paths and cycles); equality is possible only on isolated vertices, isolated edges, and five-cycles. Consequently assign weights 2/5, 1/2, 1 to group vertices with e_x=0,1,2 respectively. The group bound is at least the assigned weight, strictly if any vertex has actual degree strictly below 2−e_x. Summed over 33 groups the assigned weights total M+a_0/5≥330, where a_0 is the number of outsiders with no trace edge and a_0≥M−198=110. If the sum is strict, or any group independent-set bound is strict, there is a group with an independent eleven-set. That gives β≥43≥H(342).

Equality leads to a parity contradiction. It requires no outsider with e_x=2, every e_x=0 group entry on a five-cycle and every e_x=1 entry on an isolated edge of its conflict graph. For each anchor s there are exactly λ(λ−1)=12 group entries of type e_x=1 incident to s as an endpoint of their trace edge, counted via each link edge at s and its three outside common neighbors. Each group must have weight ten, so at s exactly ten e_x=0 outsiders occur. There are d−λ−1=28 outsiders adjacent to s altogether, leaving six e_x=1 outsiders for which s is the isolated trace label.

For a nonadjacent anchor pair s,z used by one e_x=0 outsider, the conflict degree two at s implies there must be a second outside neighbor in the conflict graph through z. That second outsider must likewise have e=0, because the five-cycle is entirely degree two. Thus exactly ten distinct such pairs at s use up both available outside common neighbors (there are 2·10 incidences from the ten triples at s). Likewise if s is an endpoint and z the isolated trace vertex of an e_x=1 outsider, its unique conflict partner in the group at s must meet z and have the same role. The roles cannot be reversed in that partner because an isolated s is not a pivot of an edge trace. Thus the 12 endpoint incidences at s give six ordered pairs s to z with both outside common neighbors used in this way, and the six isolated incidences at s give six distinct ordered incoming pairs (each isolated incidence supplies two endpoints, and each such pair has two outside common neighbors). These 22 unordered pairs at s are all distinct and have no common neighbor in the link, their three ambient common neighbors being v and the two outsiders. Among the 28 nonneighbors of s in the link, six remain. The 4·3=12 length-two paths from s in the link must end at them, and each can receive at most two, so each receives exactly two. Every length-two path in the link therefore belongs to a unique 4-cycle. But 33 times binomial(4,2) is 198 and not divisible by four, although each 4-cycle contributes four unoriented length-two paths. Contradiction.
