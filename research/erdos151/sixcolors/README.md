# Six proper colors and the Ramsey comparison

Let \(\beta(G)\) be the largest set avoiding triangles and ambient bare edges, where a bare edge is an edge in no triangle. Let \(H(n)\) be the least independence number of a triangle-free graph of order \(n\). A good red-blue edge coloring avoids monochromatic triangles. In a \(K_4\)-free graph it gives the exact comparison \(\beta(G)\ge H(n)\), by retaining one color together with all ambient bare edges.

## Largest color classes

Assume \(\beta(G)\le k\), so \(d_G(v)\le k\) because all open neighborhoods are free. Take an independent class \(A\) of size \(a\) and write \(b(A)\) for the sum of its ambient bare degrees. The outside vertices \(W_0\) have no bare neighbor in \(A\), and the private group \(W_z\), for \(z\in A\), contains the outside vertices whose only bare neighbor in \(A\) is \(z\). Each \(W_z\) is ambient independent by bareness at \(z\). Since \((A\setminus\{z\})\cup W_z\) is free, its size gives \(|W_z|\le k-a+1\).

If \(a=k\), \(W_0\) is empty and each \(W_z\) is a singleton or empty. All remaining outsiders have at least two bare neighbors in \(A\), so
\[
b(A)\ge 2n-3k.
\]

If \(a=k-1\), \(W_0\) is a clique, since a nonadjacent pair could join \(A\). Put \(s=|W_0|\le3\) and let \(D\) count doubled private groups. Counting gives \(b(A)\ge2(n-a)-2s-a-D\). Every \(x\in W_0\) must see at least one member of every doubled group, or it could join that group and \(A\setminus\{z\}\). If \(s=3\), the three edges of \(W_0\) are nonbare. Each pair requires a common neighbor in \(A\) to prevent its addition to \(A\), and the two witnesses for any fixed \(x\) are distinct by \(K_4\)-freeness. Together with the two neighbors of \(x\) within \(W_0\), this gives \(D\le k-4=a-3\).

If \(s=2\) and \(D=a\), both \(W_0\) vertices exhaust their degree budgets on one another and exactly one member of every doubled group. Neither sees \(A\). Their mutual edge must be bare, or the pair could join \(A\). Each edge \(xw\) from one of the two vertices into a doubled group must be bare too: if it were nonbare, the union \((A\setminus\{z\})\cup W_z\cup\{x\}\) would contain no bare edges or triangles. Thus both \(W_0\) vertices have bare degree \(k\). The resulting bounds for \(a=k-1\) are
\[
b(A)\ge 2n-4k,\qquad
b(A)\ge 2n-4k+1\ \text{if the maximum bare degree is below }k.
\]

## All orders at maximum bare degree seven

Suppose \(G\) is properly six-colorable with maximum bare degree at most seven and fails the exact comparison. Write \(k=\beta(G)\) and \(M(j)=R(3,j+1)-1\). We have \(n>M(k)\) and \(n\le6k\), because each color class is independent. The existing threshold proof through \(H=13\) gives \(k\ge13\).

The witness bounds \(M(20),M(21),M(22),M(23)\ge121,130,133,150\) give \(M(k)\ge6k\) for \(20\le k\le23\). For \(24\le k\le39\), glue the budget-23 witness to the corresponding budget-\((k-23)\) witness, with order gain \(k-23\). The seed bounds in bare_budget.py give \(M(k)\ge6k\) on this interval too. For \(k\ge40\), use disjoint union with the budget-20 witness inductively. Thus \(k\le19\). [Threshold 13](../Order61.md) · [Witness sources](../degree11/README.md) · [Ramsey gluing](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf)

For \(k=13,\ldots,19\), lower bounds on \(M(k)+1\) are \(67,74,82,92,95,106,111\). These exceed \(6(k-2)\), so the largest class has size \(a=k-1\) or \(k\). An edge-minimal noncolorable core uses all six colors, since \(K_5\) admits a good coloring. Its minimum degree is at least eight. There is therefore a vertex of bare degree at most \(k-8\) in the largest class. The class bare sum is at most \(7a-\max(0,15-k)\), strictly below the appropriate lower bound at each indicated minimum order. This proves the all-order comparison. [Bikov's minimum core degree](https://arxiv.org/abs/1604.03716)
