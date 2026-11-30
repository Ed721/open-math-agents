# Ordinary independence at free budget thirteen

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let \(G\) be \(K_4\)-free, with ambient free number \(\beta(G)\le k\). All open neighborhoods are free, so \(d(v)\le k\). Let \(I\) be a maximum ordinary independent set of size \(a\). For \(x\notin I\) write \(S_x=N(x)\cap I\), which is nonempty by maximality. A private group \(P_i\), for \(i\in I\), consists of the vertices with \(S_x=\{i\}\). It is a clique by maximality of \(I\), and has size at most two since it lies in \(N(i)\). Put
\[
\delta_P=2a-\sum_i |P_i|,\quad
\delta_D=\sum_i(k-d(i)),\quad
E=\sum_{x\notin I} (|S_x|-2)_+.
\]
Counting the edges from \(I\) gives
\[
s:=(k+4)a-2n=\delta_P+\delta_D+E.
\]
Call \(i\) good when it has degree \(k\) and a doubled private group. There are \(g\ge a-s+E\) good points. The union of high masks \(S_x\) of size at least three meets at most \(3E\) anchors.

## Corrected exchange and the order-67 bound

For a full root \(i\) and any \(j\in I\setminus\{i\}\), the two roots must have a common neighbor. Otherwise \(j\) joins the free set \(N(i)\). If both roots are full and they have a unique common neighbor \(x\), then both \(ix,jx\) are bare, since a nonbare one would let the corresponding root join the opposite neighborhood with only that nonbare edge. In particular \(x\) is anticomplete to both private groups.

If \(i,j\) are good, a unique common neighbor with mask exactly \(\{i,j\}\) is impossible. Choose a nonadjacent pair in \(P_i\times P_j\), which exists because both private groups are edges and a complete cross join makes a \(K_4\). Adding \(x\) and that pair to \(I\setminus\{i,j\}\) would enlarge the independent set. The exact two-element mask is needed to ensure \(x\) avoids the retained anchors.

At \(n\ge67,k=13\), the nonnegative slack excludes \(a\le7\). When \(a=8\), \(s\le2\), so \(g\ge6+E>3E\). Some good root \(i\) avoids every high mask. It needs at least two common neighbors with each other good root and at least one with every root. Hence
\[
\sum_{j\ne i}|N(i)\cap N(j)|\ge g+6\ge12.
\]
But every nonprivate neighbor of \(i\) now has exactly two anchors, so this sum is \(d(i)-|P_i|=11\). Thus \(\alpha(G)\ge9\).

## General slack inequalities

If some good \(i\) misses all high masks, the same argument gives \(a+g\le k\), so \(s\ge2a-k+E\). If all good roots are touched, then \(a-s+E\le g\le3E\) and hence \(s\ge a-2E\ge a-2s\). Together these prove
\[
s\ge\min\{2a-k,\lceil a/3\rceil\}.
\]

There is also a pointwise inequality accounting for high masks. For a good root \(i\), write \(E_i=\sum_{x:i\in S_x,\ |S_x|\ge3}(|S_x|-2)\). Its common-neighbor row sum is \(k-2+E_i\). The only way a pair of good roots can have fewer than two common neighbors is a unique high-mask contact. Each high mask of size \(q\) containing \(i\) accounts for at most \(q-1\) such pairs. Thus
\[
a+g-k\le \sum_{x:\ i\in S_x,\ |S_x|\ge3}(2|S_x|-3).
\]
If \(3\mid a\), \(s=a/3\) and \(2a-k>\max(s,3)\), equality is impossible. The untouched-root case would give \(s\ge2a-k+E\) and contradict the strict inequality. Thus all good roots are touched, \(E=s\), all roots are good and the high masks partition \(I\) into triples. The right side is three at every root, whereas the left side is \(2a-k\ge4\), contradiction. For example this excludes \((a,k,n)=(9,13,75)\) independently of the general order-67 argument.

A useful nonfull variant is that at most \(k-d(i)\) roots \(j\in I\setminus\{i\}\) can each individually extend \(N(i)\). Such roots are independent and all can be adjoined simultaneously. For two double-private roots, a unique common neighbor of mask \(\{i,j\}\) cannot block both directions, by exactly the previous exchange. If \(g_2\) counts double-private roots and \(D_2\) sums degree deficits on them, this gives for each double-private \(i\)
\[
a+g_2\le k+D_2-(k-d(i))+3E_i.
\]
Indeed any loss from the desired common multiplicities of one with ordinary roots and two with double-private roots either uses a compatible-root credit from \(i\) or another double-private root, or is a high-mask exception. A high mask of size \(q\) has at most \(q-1\le2(q-2)\) such exceptions in this row.

## The \(\alpha=9\) branch at order 67

The bare neighborhood of \(v\) is independent and anticomplete to its nonbare neighborhood. The latter is triangle-free by \(K_4\)-freeness. Thus if \(\alpha(G)\le9\), the nonbare neighborhood has independence number at most \(9-b(v)\). In particular bare degree 9 forces nonbare degree zero, bare degree 8 permits at most two nonbare neighbors, and bare degree 7 permits at most five by \(R(3,3)=6\). For \(b(v)\le6\), use \(d(v)\le13\). Consequently \(d(v)+b(v)\le19\) at every vertex. Equality requires either \(b=6,d=13\) or \(b=7\) and a nonbare neighborhood which is a 5-cycle.

For any edge \(uv\), its common neighbors are independent and anticomplete to either endpoint's bare neighborhood. Thus
\[
c(uv)\le9-\max(b(u),b(v)).
\]
In particular all edges incident to a weight-19 vertex have triangle-codegree at most three.

For an order-67 nongood graph in this branch, every vertex set meeting all minimal edge-Ramsey cores has size at least four. Suppose an inclusion-minimal such set \(A\) has size \(x\le3\). Each \(a\in A\) belongs to a core meeting \(A\) only there, and hence loses at least eight nonbare incidences to surviving core vertices. Let \(C\) be the union of all core supports. It has at least 21 vertices, and all its vertices satisfy \(d+b\le18\) by minimum core degree eight. The two good-color comparators on \(G-A\) have weighted degree sum
\[
W:=2e(J_1)+2e(J_2)\le19(67-x)-(21-x)-8x.
\]
Each comparator has independence at most 13. The lower bounds on \(e(3,14;m)\) for \(m=66,65,64\) are \(321,308,295\), respectively. They give \(W\ge4e(3,14;m)\), strictly above the displayed cap in each case. [Goedgebeur–Radziszowski density table and method](https://arxiv.org/pdf/1210.5826#page=20) · [Small-order derived bounds](ed151-dual-comparators/DensityUpgrade.md)

This does not exclude the order-67 branch \(\alpha=9\) with larger core transversals.
