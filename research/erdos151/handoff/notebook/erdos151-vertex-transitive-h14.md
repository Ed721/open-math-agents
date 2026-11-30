# Regular graphs with regular bare-edge subgraph at the H=14 rung

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free on n≥67 vertices with H(n)=14. A set is free if it contains neither an ambient triangle nor an ambient bare edge. Suppose G is regular and its spanning bare-edge subgraph is regular. This includes all vertex-transitive graphs, independently of whether they are Cayley graphs. Then β(G)≥14.

The proof uses the previously established all-order maximum-degree-eleven comparison, the seven marked degree-eight links (and their consequence that a K4-free maximum-degree-eight graph has a good triangle-bichromatic edge coloring), and standard minimal-core facts from the project. In an edge-minimal subgraph F admitting no good edge coloring, every active vertex has degree at least eight, and Seymour gives t(F)≥e(F). Here t(F) counts triangles in F. The book-three theorem is a second way to deduce the degree-eight coloring consequence from the marked list.

Assume β(G)≤13. Every open neighborhood is free by K4-freeness and because every edge within such a neighborhood is nonbare. Thus the degree d is at most thirteen. The case d≤11 is already covered. Let b be the bare degree. If d−b≤8, color the nonbare subgraph well by the degree-eight theorem. One color together with all bare edges gives a triangle-free comparison, whose independent sets are free. This proves the bound in that case. Hence d−b≥9, and b≤d−9. Any counterexample has a minimal noncolorable core F. Write a(v)=d_F(v) and t_F(v)=e(F[N_F(v)]). Summing gives Σ t_F(v)=3t(F)≥3e(F)=(3/2)Σ a(v). There is an active v with t_F(v)≥3a(v)/2≥12.

## A pivot bound with one unit of slack

Our pivot counting is valid around any vertex v of ambient degree d∈{12,13}, without regularity. Put S=N_G(v), X=V(G) minus ({v}∪S). For x∈X let c(x) be the number of its neighbors in S plus the number of bare spokes to S. Then
- if d=13, Σ c(x)≥4|X|−26;
- if d=12, Σ c(x)≥4|X|−48−12.

For the proof, an outsider is untouched-compatible if S+x is free. There are none at d=13. At d=12 their induced graph is a clique, since two nonadjacent such vertices together join S. Thus there are at most three and their low-cost deficit below four totals at most twelve.

For every other x with c(x)≤3, call s a pivot if x can join S minus s, with s a neighbor of x. Such an x always has a pivot. Its possible profiles are:
- A single bare spoke and no other S-neighbor (cost two), giving its unique pivot and weight two.
- Two nonbare spokes to adjacent endpoints (cost two), giving both endpoints as pivots of weight one each.
- One bare and one nonbare spoke (cost three), giving its bare endpoint as unique pivot of weight one.
- Three nonbare spokes (cost three), with trace a path of length two or an edge plus isolate, giving the middle of the path as pivot of weight one, or both edge endpoints as pivots of weight one half.

These profiles include every case since with no bare spoke a triangle-free trace on at most three vertices that is not independent has an edge or a length-two path. The weights split 4−c(x) over its pivots.

For fixed s, all its pivot users belong to N_G(s), so their graph is triangle-free and all its edges are nonbare. Define a conflict edge between two users when they cannot be added together to S minus s. This requires adjacency and a common retained S-neighbor z. If z is adjacent to s, the four vertices make K4. Therefore in a conflict z must be nonadjacent to s. A user whose s-spoke is bare cannot have any conflict at all, since any other user also sees s and must be nonadjacent to it. The two-nonbare-spoke cost-two user and path-middle user likewise have no conflict: all their retained S-neighbors see s. Thus all users of weight at least one are isolated in the conflict graph.

At d=13 any independent pair in the conflict graph creates a free fourteen-set, so that graph is complete and has at most two vertices. If an isolated weight-one or weight-two user is present it is the only user. Otherwise total weight is at most one, and overall at most two is sent to s. At d=12 the conflict graph cannot have an independent triple: the outsiders are themselves triangle-free, their mutual edges nonbare, and each mixed triangle is excluded by an individual pivot choice or by pair compatibility. Thus the graph is triangle-free with independence number at most two, so it has at most five vertices. If there are two weight-two users there are no others, again because they are isolated; if one, the other users form a clique of size at most two. Either way the weight is at most four. If none, then any isolated weight-one user leaves at most two others and total weight at most three. Without these, total weight is at most five halves. This proves the two cost estimates by summing deficits and ignoring any positive excess above four.

## Exact weighted count

For any center v, without regularity, let b(u) denote the number of ambient bare edges incident to u, and t_G(v) the number of triangles through v. The exact count is
    Σ_{x∈X} c(x) = Σ_{u∈S}(d(u)+b(u)) − d(v) − b(v) − 2t_G(v).
The ordinary crossing count subtracts the d(v) spokes to the center and twice the internal link edges. No internal link edge is bare, so the bare crossing count subtracts only b(v). Under both regularities this is (d+b)(d−1)−2t_G(v).

For d=13,b≤4 the exact upper bound at the chosen active center is ≤17·12−24=180. The pivot lower bound is ≥4(67−14)−26=186. For d=12,b≤3 the exact upper bound is ≤15·11−24=141, versus pivot lower bound ≥4(67−13)−60=156. These contradictions prove the theorem.

## A nontransitive extension and the general local constraints

The same proof works when all ambient degrees are 12 or 13 and all nonbare degrees are at least nine, without either regularity. For an active center v define s_F(v)=2t_F(v)−3a(v). At order at least 67:
- If d(v)=13, and ℓ counts its ambient neighbors of degree twelve, the upper bound d(u)+b(u)≤17 (or 15 when d(u)=12) and the pivot lower bound 186 give 2t_F(v)≤22−b(v)−2ℓ. Thus s_F(v)≤−2−b(v)−2ℓ_F, where ℓ_F counts its core neighbors of degree twelve.
- If d(v)=12 and k counts its ambient neighbors of degree thirteen, the upper bound and pivot lower bound 156 give 2t_F(v)≤12+2k−b(v). Put k_F for the number of its core neighbors of degree thirteen. Since k≤k_F+12−a(v), it follows that s_F(v)≤2k_F−4−b(v).

Summing over active vertices cancels the ±2 terms per cross-degree core edge and gives a strict negative sum, contrary to Seymour. At n≥70 the same calculation still works if all nonbare degrees are at least eight; increase the degree-plus-bare bounds to 18 and 16 while the pivot lower bounds rise to 198 and 168, respectively. The degree-thirteen surplus is then ≤−1−b(v)−2ℓ_F and the degree-twelve surplus is unchanged.

For arbitrary graphs write ν(u)=d(u)−b(u) and ε(u)=13−d(u). Expanding the exact count with d(u)+b(u)=17−2ε(u)+(9−ν(u)) gives, at n≥67,
    s_F(v) ≤ C−b(v)−3a(v)
             −2 Σ_{u∈N(v)} ε(u) + Σ_{u∈N(v)} (9−ν(u)),
where C=22 if d(v)=13 and C=36 if d(v)=12. For order n the constant can be decreased by 4(n−67). This records the precise obstruction to extending the argument: high bare-degree neighbors with ν<9 can offset the degree deficits. The formulas do not give a bound for an active center of ambient degree below twelve.

## Classification check at order 69

Independently, at order 69 all vertex-transitive graphs are circulants. For p=23,q=3 no condition of McKay–Praeger Theorem 1 holds: 9 does not divide 22, p is neither 5 nor (9+1)/2, neither 22 nor 24 is a power of two, and the exceptional pair (11,7) does not apply. So every such graph is Cayley. A group of order 23·3 is cyclic because the 23-Sylow subgroup is normal and its automorphism group of order 22 has no element of order three. This independently allows the order-69 circulant census. Orders 68=2²·17 and 70=2·35 are non-Cayley orders by the first McKay–Praeger paper. The regularity proof covers them without a classification. [McKay–Praeger, part I](https://users.cecs.anu.edu.au/~bdm/papers/cheryl1.pdf) · [McKay–Praeger, part II](https://users.cecs.anu.edu.au/~bdm/papers/cheryl2.pdf)
