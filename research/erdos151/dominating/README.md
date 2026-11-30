# A small dominating set

Write $\beta(G)$ for the largest set avoiding the ambient maximal cliques of size at least two. Suppose a $K_4$-free graph on $n$ vertices has a dominating set on $q\le6$ vertices. Then
\[
             n\le q(\beta(G)+1)-\binom q2.
\]
The exact Erdős comparison follows at every order for domination number at most five. With domination number six it follows at every order except possibly 67, 68, 69, 74 and 75.

Let $R$ be the induced graph on the chosen dominators in some order. For $A\subseteq V(R)$ let $f_R(A)$ be the largest size of a subset of $A$ containing neither a triangle of $R$ nor an edge that is bare in $R$. This conservative choice is valid for the ambient graph. Each edge of the chosen subset is covered by a triangle already witnessed in $R$.

Assign every outside vertex to its first neighbor in the order. For a root $u$ let $P$ be the earlier roots and $Y_u$ the outside vertices assigned to $u$. We may join the whole of $Y_u$ to any free subset of $P\cup N_R(u)$ counted by $f_R$. Each $y\in Y_u$ is anticomplete to $P$. Any clique meeting $Y_u$ whose other vertices are adjacent to $y$ therefore consists entirely of neighbors of $u$. It extends by $u$. Hence
\[
 |Y_u|+f_R(P\cup N_R(u))\le\beta(G).
\]
Summing gives the order bound with the total of the $f_R$ values in place of the binomial coefficient. We can maximize this total over all orders.

The [independent replay](replay.py) generates every labeled graph through six vertices, groups them under relabeling, tests four-clique freeness, and checks every order of every surviving representative. At $q=1,2,3,4,5,6$ the minimum achievable best total is respectively $0,1,3,6,10,15$. At six vertices eight of the 120 surviving types attain fifteen. A separate graph6 enumeration and subset dynamic program gave the same histograms.

For the stated comparison, we already have the theorem through $H(n)=13$. In a counterexample write $k=\beta(G)\ge13$ and $M(k)=R(3,k+1)-1$. Then $n>M(k)$. For $q\le6$ the displayed upper bound increases with $q$. For $13\le k\le19$ the seed lower bounds on $M(k)$ are $66,73,81,91,94,105,110$. For $k\ge20$ the witness and gluing argument gives $M(k)\ge6k$. Comparing with $5k-5$ and $6k-9$ proves both statements. [Seed bounds and gluing](../sixcolors/README.md)

## Equality with six independent dominators at order 69

Suppose $q=6$, the dominators are independent, $n=69$, and $\beta(G)\le13$. Every outside vertex has a nonempty mask of adjacent roots. The vertices private to a root $i$ can all join the other five roots in a free set, so there are at most eight per root. Each root has degree at most thirteen. Among the 63 outsiders, the number of incidences is therefore at least $2(63)-48=78$ and at most $6(13)=78$. Each root has eight private vertices and degree thirteen, and all other masks have size two. Every root pair has a common neighbor, as otherwise one root could extend the full neighborhood of the other. There are precisely fifteen size-two masks, one for each pair.

Write $S_i$ for the eight private vertices and $x_{ij}$ for the neighbor shared by $i,j$. Both spokes of $x_{ij}$ are bare, since each full neighborhood must block the other root and the common neighbor is unique. Thus $x_{ij}$ is anticomplete to $S_i,S_j$ and to the other pair vertices sharing either label. For each $i$, adjoining $S_i$ to one choice from each of the five pairs $\{j,x_{ij}\}$ gives a free thirteen-set. The five chosen vertices are mutually independent and anticomplete to $S_i$.

Consequently $S_i$ blocks every outsider $y$ whose mask misses $i$. For each root $j$ in its mask choose $x_{ij}$, and elsewhere take the other root. All five choices avoid $y$. In order to block its addition, either $y$ has a bare edge to $S_i$ or its neighbors contain an adjacent pair of $S_i$. In particular, every private vertex has a neighbor in each of the five other private sets. For each $i\ne j$, any free subset of $S_i\cup S_j$ can also be extended by $x_{ij}$ and the four roots different from $i,j$, so its size is at most eight.
