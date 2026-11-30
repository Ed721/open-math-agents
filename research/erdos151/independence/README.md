# An independent set in a potential counterexample

Let $n$ be the order of a $K_4$-free graph, $a$ its ordinary independence number, and $k$ an upper bound on the size of a set that contains no maximal clique of order at least two. Then
\[
  2n+\min\{\max(2a-k,0),\lceil a/3\rceil\}\le a(k+4).
\]
In particular, at every order $n\ge67$, a graph with no free fourteen-set must have an ordinary independent nine-set. This eliminates the case $a=8$ at the first unresolved order. An ordinary independent nine-set by itself does not settle the comparison with $H(67)$.

Fix a maximum independent set $I$. For each outside vertex $x$, its mask is its nonempty set of neighbors in $I$. Vertices of mask exactly $\{i\}$ are private to $i$. They form a clique with $i$, because a nonadjacent pair could replace $i$ in $I$. There are at most two. Call $i$ good when it has both private vertices and degree $k$. Every open neighborhood is free, so all degrees are at most $k$.

Write $E$ for the sum of $\max(0,|M_x|-2)$ over outside masks and $s=a(k+4)-2n$. Double counting gives $s=E+\sum_i(2-p_i)+\sum_i(k-d_i)$, where $p_i$ is the private count. Thus at least $a-s+E$ roots are good. Masks of size at least three touch at most $3E$ roots.

Suppose a good root $i$ is untouched by those larger masks. Each other root $j$ has a common neighbor with $i$, since otherwise $j$ could join the free set $N(i)$. If $j$ is good, they have at least two common neighbors. Indeed, a unique common neighbor $x$ must have bare spokes to both roots to block both neighborhood extensions. Its mask is exactly $\{i,j\}$. The two private pairs form four distinct vertices, so some two vertices among them are nonadjacent. Both avoid $x$ because its spokes are bare. Those two and $x$ could replace $i,j$ in $I$.

If there are $g$ good roots, the common-neighbor counts at $i$ now total at least $a+g-2$. Their sum is exactly $k-2$, since all its nonprivate neighbors have two-element masks. This implies $s\ge2a-k$. If every good root is touched, $a-s+E\le 3E$ and $E\le s$ yield $s\ge\lceil a/3\rceil$. These are the two terms in the bound.

The three source files give a kernel proof including both the finite incidence count and its application to a graph. In the pinned checkout described in the [main index](../README.md), compile `Separator.lean`, `MaskCounting.lean`, and `PrivateExchange.lean` in that order with their output directory on `LEAN_PATH`, then check `GraphMask.lean`. Both `graph_bound` and `indep_ge_nine` use only the standard axioms.
