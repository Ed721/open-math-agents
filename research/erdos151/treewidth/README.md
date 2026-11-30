# The comparison at every order for treewidth at most 21

Every $K_4$-free graph of treewidth at most 21 satisfies the Erdős 151 comparison. At the first unresolved general order, 67, the argument gives an absolute free fourteen-set. This includes graphs of unbounded maximum degree. The [triangle support version](TriangleSupport.md) also suffices when every bare edge and two edges of every triangle can be kept in a spanning subgraph of width at most 20. The separator and Ramsey gluing lemmas have kernel proofs. The tree calculation and the order-67 argument are written proofs with a finite arithmetic replay.

Write $\beta(G)$ for the largest ambient free-set size. A free set from an induced subgraph remains free in the host, because any maximal clique of the host contained in the induced subgraph is still maximal there. Free sets in mutually anticomplete parts can therefore be combined. A bare edge is an edge contained in no triangle.

## Counts from a tree decomposition

For $n>t$ embed a graph of treewidth at most $t$ in a $t$-tree on the same vertices. Its smooth decomposition has $N=n-t$ bags of size $t+1$. One obtains such a decomposition from the usual $t$-tree construction. Start with a clique on $t+1$ vertices. When a vertex is added to a $t$-clique, attach the new bag to a bag containing that clique. Adjacent bags intersect in $t$ vertices. Every graph vertex occurs in a connected subtree of the bags.

A decomposition edge cutting the tree into parts of $p$ and $N-p$ nodes gives two anticomplete vertex sets of exactly those sizes outside the bag intersection. At a bag, its incident branches give pairwise anticomplete sets of exactly their respective node counts. To verify the counts, root at that bag. Every nonroot node introduces exactly one previously unseen graph vertex. All vertices introduced in distinct branches are distinct and cannot share a bag.

Let $F(j)$ be an established absolute lower bound on $\beta$ at order $j$ in this treewidth class. For a proposed free cap $k$ at order $n$, each edge must satisfy $F(p)+F(N-p)\le k$, and each bag with branch sizes $p_i$ must satisfy $\sum F(p_i)\le k$. The [arithmetic replay](verify.py) tests whether a tree can obey both requirements using only already established bounds at smaller orders.

Root the possible tree anywhere. A subtree of $p$ nodes has $p-1$ child-subtree nodes and an outside branch of size $N-p$. It is feasible for these necessary conditions only if the child sizes can be chosen among feasible smaller subtree sizes with
\[
       \sum_{\text{children}} F(p_i) \le k-F(N-p).
\]
If $p<N$, also test the edge to its parent. The array in the replay records the least sum of child costs for each total size. Upon admitting a new size it permits any number of children of that size. By induction every subtree of an actual decomposition passes these tests. If no root subtree of size $N$ passes, increase the certified free lower bound by one. For a path, every size $1\le p<N$ occurs as an edge cut, giving a simpler independent check for pathwidth 21.

The starting absolute thresholds for free sets of sizes 1 to 13 are $1,3,6,9,14,18,23,28,36,42,50,59,68$. These use the comparison already proved through $H=13$ and the upper Ramsey bounds. Even where $H(n)>13$, one can first restrict to the smallest order with $H=13$, since $H$ increases by at most one at a time. [Threshold proofs](../README.md) · [Upper Ramsey bounds, Table 1](https://arxiv.org/abs/1210.5826)

## The two remaining finite entries

Write $M(k)=R(3,k+1)-1$. For each certified free cap lower bound $F(n)$ the test is $n\le M(F(n))$, using the seed witnesses and Ramsey gluing. The recurrence by itself passes at every order from 67 through 666 except 67 and 68. At both missing orders it gives thirteen.

At order 67 a centroid of the 46-node width-21 decomposition has only two possible branch profiles under that cap. The [forgotten-vertex proof](Order67.md) constructs a free fourteen-set in both. It uses the fact that the single vertex lost when crossing a decomposition edge misses every vertex introduced on the far side. At order 68 the induced graph obtained by deleting a vertex still has width at most 21, so the same fourteen-set lower bound holds. The 73-vertex triangle-free witness gives $M(14)\ge73$, more than required at either order. [Seed bounds](../sixcolors/README.md)

## All larger orders

It suffices to rule out a smallest failure within this hereditary treewidth class. Put $s=t+1=22$. If a separator of size $s$ leaves two anticomplete parts each of order at least $M(s-1)+1$, then both have $H\ge s$. Each smaller induced part satisfies the comparison by minimality, and its free set can be combined with one from the other part. The Ramsey gluing inequality gives $H(n)\le H(|A|)+H(|B|)$ when $n=|A|+|B|+s$ and both terms are at least $s$. This contradicts failure. [Kernel proof of the separator inequality](../Separator.lean) · [Xu, Xie and Radziszowski, Theorem 2](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf)

The published $M(15)\le97$ and the elementary Ramsey recursion $M(j)\le M(j-1)+j+1$ give $M(21)\le214$. If $n\ge667$, the centroid leaves $m=n-22\ge645$ vertices in branches of size at most $\lceil m/2\rceil$. If some branch has at least 215 vertices, use it as one side and the rest as the other. If all branches have fewer than 215, take branches until the first side reaches 215. This side has at most 428 vertices, leaving at least 217. The separator inequality applies in either case.

The independent C++ recursion and the Python replay agreed on the exceptional orders. The Python calculation also checks the pathwidth-21 recurrence through order 406. At order 407 and above a path cut already yields two parts of order at least $M(20)+1$ outside 21 separator vertices.
