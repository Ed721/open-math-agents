# Triangles in sharp Ramsey residuals

Let $R$ be a vertex subset of a $K_4$-free host. Only the host's bare edges and triangles are forbidden. Suppose the largest ambient free set contained in $R$ has size at most $k$.

| $k$ | $|R|=R(3,k+1)-1$ | Maximum number of ordinary triangles in $R$ |
|---:|---:|---:|
| 4 | 13 | 0 |
| 5 | 17 | 0 |
| 6 | 22 | 0 |
| 7 | 27 | 1 |

The one-triangle bound is attained. At orders 13, 17 and 22, the ambient bare edges restricted to $R$ themselves form a triangle-free Ramsey graph with independence number at most $k$. The host may still have additional edges inside $R$ with triangle witnesses outside $R$.

For every row in the table and **each** outside vertex $s$, there is an ambient free $k$-set inside $R$ anticomplete to $s$. If a larger set of anchors is already anticomplete to $R$, this lets one further compatible anchor be added at no cost to the $k$-set.

## Avoiding one prescribed neighborhood

Every open neighborhood inside $R$ is ambient free, hence $\Delta(G[R])\le k$. A good red-blue edge coloring of an induced subgraph extends one vertex at a time in a $K_4$-free graph of maximum degree at most seven. This uses the seven-vertex link-extension theorem. [Link proof and source](../DegreeNine.md)

Color the edges inside $N(s)\cap R$ red. This is a good initial coloring since $N(s)$ is triangle-free. Extend to $R$, and keep the blue edges together with all ambient bare edges in $R$ as a comparison graph $J$. It is triangle-free, every independent set of $J$ is ambient free, and $N(s)\cap R$ is independent in $J$. Attach a new vertex to precisely this independent set. The resulting triangle-free graph has $R(3,k+1)$ vertices. An independent set of size $k+1$ has to use the new vertex since $\alpha(J)\le k$. The other $k$ vertices give the assertion. The general last step is [kernel-checked](RootedAvoidance.lean) against the pin with only standard axioms.

## The possible triangle configurations

For $v\in R$, precolor all spokes at $v$ blue and the edges of their rim red, then extend and take the red comparison with all ambient bare edges. Its degree at $v$ is exactly the internal ambient bare degree. The nonneighbors of $v$ in this comparison have independence number at most $k-1$. This gives at least $|R|-R(3,k)$ internal bare neighbors. Thus the graph on $R$ of edges that are nonbare in the host has maximum degree at most $0,2,2,3$ in the successive rows. In the last row triangles can only form vertex-disjoint single triangles and diamonds. Two meeting at just one vertex would give four spokes at that vertex. In a diamond the spine endpoints already have three neighbors, either page has two, and joining the two pages would create a four-clique. No further triangle can meet this diamond.

Form $J$ from exactly the ambient bare edges together with one representative edge from each single triangle and the spine from each diamond. This is triangle-free and every independent set is ambient free. We can change the representative of any single triangle to either other edge. For a diamond we may replace the spine by one spoke to each page. All such comparisons remain triangle-free and have independence number at most $k$.

In $J$ let $ab$ be the chosen edge of a triangle with third vertex $c$. The vertex $c$ is at distance at least three from both $a,b$ in $J$. Otherwise an additional neighbor witnessing distance two would form a triangle in the host using an ambient bare edge at $c$; the comparisons select no other representative there. The same reasoning applies to each diamond page. For a candidate $abc$ check that replacing $ab$ by $ac$ or $bc$ still gives a Ramsey graph. Equivalently, every independent $(k+1)$-set created by removing $ab$ contains $c$. For a diamond test two nonadjacent common far vertices $c,d$, and require every newly created $(k+1)$-set to contain at least one of them. For disjoint single triangles test all nine joint representative choices.

The exhaustive scan used the full published Ramsey catalogues. At orders 13, 17 and 22 there were no admissible triangles. At order 27, 1,814 catalogue graphs admitted 1,823 marked triples. No diamond passed. There was one pair of disjoint candidate triples before the joint test, and its nine choices failed. Of the 1,823 triples, 1,094 used a representative edge whose deletion increases independence. Two independently written programs agreed. [McKay's catalogue and original classifications](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html) · [Brinkmann and Goedgebeur's enumeration](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v19i4p36/pdf/)

Conversely, given an admissible triple, keep $J$ and adjoin $ac,bc$. The only triangle is $abc$, by the far-vertex condition. An eight-set that omits any member of this triangle is blocked by an edge in at least one of the three Ramsey comparisons, choosing the representative that is absent from the putative free set. Thus every admissible triple realizes a sharp 27-vertex example. In every example the three marked vertices have exactly five internal bare neighbors apiece. If any of them belongs to a minimal edge-Ramsey core of a host of maximum degree 13, its minimum core degree of eight forces all its nonbare incident edges into the core. All three marked vertices consequently belong to the core.

## Replay

Compile the [independent checker](audit.cpp) with a C++20 compiler. Pass $k$ as its single argument and feed the decompressed graph6 catalogue on standard input. The inputs' SHA-256 checksums below refer to the indicated on-site files, before decompression.

| Input | Graphs | SHA-256 |
|---|---:|---|
| r35_13.g6 | 1 | eb4d3f787f07ed14c0a82a83bee170ed096c24b6a7e971fded185ca1a760798f |
| r36_17.g6 | 7 | 3286c5366ddc70f349c3f7e798d7acbc79dc026c7abe0c8f406cad41ca990361 |
| r37_22.g6 | 191 | 228d886ee01b3003d90c768af57804954f7adccbca901a3eeb3c69ccc020e8c5 |
| r38_27.g6.gz | 477142 | 9a2e9723342872c95327c5bc194f5d22764b87f079047bcffcba359abf5cc7b5 |
