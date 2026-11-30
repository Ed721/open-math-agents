# Finite reduction for ambient maximum degree twelve

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let H(n) be the minimum independence number of an n-vertex triangle-free graph. For a K4-free graph G on n vertices with Δ(G)≤12, the dense-link profiles yield β(G)≥ceil(5n/36), and in particular prove β(G)≥H(n) for n≥238. The profile recurrence also suggests a substantially shorter list of small orders requiring additional arguments.

## Dense centers and profile verification

Use the core and anchor-deletion arguments in dependencies/degree11/README.md with maximum ambient degree twelve. In an edge-minimal triangle-Ramsey core, each degree-eight vertex has nonpositive surplus, since every marked link on eight vertices has at most twelve edges. The whole core cannot have maximum degree eight by the degree-eight coloring theorem. Seymour's inequality thus yields some center of core degree q∈{9,10,11,12} and surplus ≥0. Its ambient induced link is triangle-free, marked, has at least ceil(3q/2) edges, and its link degrees are in [2,q−4].

Each profile is a list of upper bounds D_r on the deletions needed to extend every free set in the residual by r anchors. For a nonempty ambient-independent J in the link, a star with r−1 selected leaves costs at most 13−|J| plus the sum of the r−1 cheapest costs 12−h−H(max(0,7−h)) among those leaves, where h denotes link degree. For the full neighborhood with r=q, cost is at most
```
1+12q−2e(L)−ceil(Σ_{u∈L} g(max(3,7−h_u))/2),
g(z)=min_{0≤s≤z}(z−s+2H(s)).
```
The mark bounds and both deletions are exactly those of dependencies/degree11/README.md with the new degree cap. The reciprocal core codegree bound gives at least max(3,7−h) exterior core spokes; multiple contacts and their retention savings are accounted for by the same formula.

Compile profiles_simpler12.cpp from local state and feed it triangle-free geng output with command `geng -qtd2 q lo:hi`, where lo=ceil(3q/2), hi=floor(q²/4), and use `sort -u`. The explicit profiles are checks/ed151-d12-allprofiles.dat, with SHA256 85b726571e8eb9d0c3849424bd02dd3b7b95336fef59113b508846ac6e2f2440. Orders 9,10,11,12 yield respectively 69,359,1239,4667 distinct rows, and the maximum over each order of min_r D_r/r is respectively 64/9,36/5,78/11,85/12. Thus in the nongood-coloring branch some admissible deletion has D≤36r/5. Apply induction to the actual residual, since r+5(n−D)/36≥5n/36. In the good-coloring branch a triangle-free comparison of maximum degree at most 12 has independence ratio at least the Shearer recurrence value 3232126503211/19467510703225>5/36. This proves the linear estimate for every n.

## All orders at or above 238

Write k=ceil(5n/36), which is at least 34 for n≥238. We have n≤floor(36k/5). For each k from 34 through 48, Coniglio et al. [Table 7 and Proposition 12](https://arxiv.org/html/2608.18769v1#S7.SS4) give a triangle-free witness with independence at most k on at least floor(36k/5) vertices. For 49≤k≤56 use the order-410 witness of independence at most 48. For 57≤k≤61 add a disjoint C35, yielding order 445 and independence at most 56. For k=62 or 63, glue the order-410 witness to one C35 and add a disjoint C5, obtaining order458 and independence at most 58. For 64≤k≤66, add two disjoint copies of C35 to the order-410 witness, giving order480 and independence at most 64. For k=67, glue the order-410 witness to the disjoint union of two copies of C35, giving order496 and independence at most 64. Gluing refers to the standard operation in dependencies/degree11/README.md. For k≥68 use the 34-budget witness of order252 and induction on k−34 via disjoint unions: the added order exceeds 36·34/5. Taking induced n-vertex subsets proves H(n)≤k.

## Remaining small orders from numerical recurrence

checks/ed151-d12-dp9b.py combines the 9–12 profiles with known low-order Erdős 151 rungs, the Ramsey witnesses in its dictionary (the large witnesses come from the cited Table 7; small inherited witness metadata still needs a source audit). The provisional gaps through 237 are
```
67, 74–76, 82–83, 111–114, 122–123, 137, 167.
```
The recurrence uses only numeric lower bounds on the residual free-set size and upper bounds on H(n) from constructions. It does not assume exact off-diagonal Ramsey numbers at those orders.
The stronger link test in [four additional exact orders](ed151-degree12-three-orders.md) excludes the gaps 114, 123, 137, and 167.
