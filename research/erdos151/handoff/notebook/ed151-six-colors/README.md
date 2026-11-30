# Six proper colors and the Ramsey comparison

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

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

The witness bounds \(M(20),M(21),M(22),M(23)\ge121,130,133,150\) give \(M(k)\ge6k\) for \(20\le k\le23\). For \(24\le k\le39\), glue the budget-23 witness to the corresponding budget-\((k-23)\) witness, with order gain \(k-23\). The seed bounds in bare_budget.py give \(M(k)\ge6k\) on this interval too. For \(k\ge40\), use disjoint union with the budget-20 witness inductively. Thus \(k\le19\). [Threshold 13](../../../Order61.md) · [Witness sources](../../../degree11/README.md) · [Ramsey gluing](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf)

For \(k=13,\ldots,19\), lower bounds on \(M(k)+1\) are \(67,74,82,92,95,106,111\). These exceed \(6(k-2)\), so the largest class has size \(a=k-1\) or \(k\). An edge-minimal noncolorable core uses all six colors, since \(K_5\) admits a good coloring. Its minimum degree is at least eight. There is therefore a vertex of bare degree at most \(k-8\) in the largest class. The class bare sum is at most \(7a-\max(0,15-k)\), strictly below the appropriate lower bound at each indicated minimum order. This proves the all-order comparison. [Bikov's minimum core degree](https://arxiv.org/abs/1604.03716)

## Larger bare caps on the order-67 rung

Here assume \(n\ge67\) and \(\beta(G)\le13\). Let the largest class have size \(a\in\{12,13\}\), and let \(L=2n-51\) for \(a=12\) or \(L=2n-39\) for \(a=13\), with maximum bare degree \(b<13\). Let \(C\) be the union of all minimal edge-Ramsey core supports. Delete \(X=A\cap C\), with \(x=|X|\), leaving a good-colorable graph on \(m=n-x\) vertices. Every core meets \(A\). Since active vertices have bare degree at most five,
\[
1\le x\le\left\lfloor \frac{ba-L}{b-5}\right\rfloor,\qquad
B_X:=\sum_{v\in X}b(v)\ge\max(0,L-b(a-x)).
\]
For this formula take \(b>5\). Lower caps are covered by the all-order result.

Let \(W\) be the sum of residual degrees \(d+b\), with bare status taken in the ambient graph. Before deletion each active vertex has weight at most 18 and each other vertex at most \(13+b\). There are at most \(n-21\) inactive vertices by the Folkman lower bound. The deleted vertices are independent, so they lose at least \(8x+2B_X\) weighted incidences from surviving vertices. Also any fixed minimal core \(F\) has \(\sum_{v\in F}(d_F(v)-8)\ge2\), by parity and the degree-eight coloring theorem. Each unit of this excess lowers a survivor's original weight cap or increases a deleted vertex's cut loss. Thus
\[
W\le18m+(b-5)(n-21)-8x-2B_X-2.
\]
A good coloring supplies two triangle-free comparators with the ambient bare edges in both. Each has independence number at most 13, and hence \(W\ge4e(3,14;m)\). The published edge bounds now give these conclusions. [Bikov–Nenov Folkman bound](https://ajc.maths.uq.edu.au/pdf/77/ajc_v77_p035.pdf) · [Goedgebeur–Radziszowski, Table 10](https://arxiv.org/pdf/1210.5826#page=20)

| Orders | Maximum bare degree for which \(\beta\ge14\) |
| --- | ---: |
| 67–68 | 7 |
| 69–70 | 8 |
| 71–72 | 9 |
| 73–74 | 10 |

At \(n=71,b=9\) the nearest case has \(a=12,x=4,B_X\ge19\). Its weight cap 1334 is below \(4e(3,14;67)\ge1336\). The arithmetic is reproducible with bare_threshold.py. At \(n=67,68\) with cap eight, the further two-color degree-cost test requires at least 20 and 38 vertices, respectively, outside the union of the core supports. It uses the Table 9 cost \(c_m(d)=2(d^2+e(3,13;m-1-d))-md\). For each triangle-free comparator, summing the edge bounds on all antineighborhoods gives \(\sum c_m(d)\le0\). Minimize the sum of two costs with fixed total degree and credit each lost incidence by the minimum slope up to its cap. [Degree-cost method](../ed151-dual-comparators/DensityUpgrade.md)

Without any global bare cap, at (n=67) the size-12 class requires (b(A)ge82), and the size-13 class requires (b(A)ge95). An active vertex contributes at most five and an inactive one at most 13. Thus a size-12 class contains at least three inactive vertices, and a size-13 class contains at least four. In particular the comparison on this rung also holds if all but at most two vertices are in the union of core supports.

## Matching coverage in every proper six-coloring

At budget 13 the ambient bare graph between classes \(A_i,A_j\) has a matching of size at least \(|A_i|+|A_j|-13\) by Kőnig, since its independent sets are free in the ambient graph. Choose one maximum matching for each pair. In every class at least \(n-65\) vertices are matched in all five incident matchings. The sum of the five matched counts is at least \(4|A_i|+n-65\), while each vertex contributes at most five. Thus at order 67 every class has at least two vertices with bare neighbors in all five other colors. If active, each has exactly five bare neighbors, full ambient degree 13 and core degree eight.

## Edge-color fingerprints

These tests work with a proper six-coloring of the nonbare graph alone. For pair \(ij\), define \(P_{ij}\) on the other four colors by putting an edge \(cd\) if some actual edge of colors \(ij\) has common neighbors of both colors \(c,d\). Put \(p=\sum_{ij}|E(P_{ij})|\). If \(\mu(e)\) is the number of distinct colors of the common neighbors of actual edge \(e\), then \(p\le \sum_e\binom{\mu(e)}2\).

The checker palettes.py verifies that each pair of distinct triangle types can be the only two monochromatic triangles of a red-blue \(K_6\). Thus any nongood graph has at most one missing type. To allow an adjustable pair \(ij\), fix the other fourteen pair colors. A color \(c\) with fixed edges \(ic,jc\) both red requires the actual \(ij\)-edges with that page color to be blue. The blue fixed pairs analogously force red. A palette works if its opposite forcing color sets have no edge of \(P_{ij}\) between them. Enumerating all palettes for the complete type deck yields the three balanced cuts. With one missing type \(T\), a nongood graph requires the following stronger local conditions.

| Position of \(ij\) | Required demands |
| --- | --- |
| Inside \(T\) | The demand graph on the three colors outside \(T\) is connected |
| One color in \(T\) | All four edges of the cut \((T\setminus ij)\mid(T^c\setminus ij)\) |
| Inside \(T^c\) | All three edges from the remaining color of \(T^c\) to \(T\) |

For a simultaneous test, partition the colors into triples \(A,B\). Give all same-side pairs blue and all cross pairs red except a perfect matching \(f:A\to B\). An \(A\)-repair at \((u,c)\), for \(u\in A,c\in B\), is available when \(P_{A\setminus\{u\}}\) lacks \(uc\). Choose \(f(u)=c\) and turn red all actual edges of that pair which have a page of color \(u\). The only originally red cross page color that could create a monochromatic triangle is \(c\), and none is present at a changed edge. A repair in \(B\) at \((d,v)\) works analogously with \(f(d)=v\). The two repairs do not interact, and their cells fit into the same matching exactly when equal or in distinct rows and columns.

Each demand is an edge of the Johnson graph on the twenty triples and is counted in exactly two partitions. In a nongood graph the two repair sets for each partition must be cross-incompatible. If both are nonempty, their combined size is at most five, as checked directly in johnson_refined.py. The checker tries all \(3^{10}\) possibilities obtained by either selecting a side with all nine demands present or declaring the partition mixed. It counts the union \(F\) of forced demands. At each mixed partition, it maximizes the total sizes of two nonempty, cross-incompatible repair sets on unforced cells. The difference from the number of unforced cells is the additional demand lower bound there. Sum these additional counts, divide by two and round up, then add \(|F|\). The minimum bound is 57. When one type is missing, johnson_missing.py adds the mandatory demands above and gives 63. Thus \(p\le56\) always guarantees a good coloring. If one type is missing, \(p\le62\) suffices.

### Triangle-by-triangle repair

For the same palette, an actual same-side edge opposite color \(i\) is safe to turn red if it has no page of color \(f(i)\) on the other side, using \(f^{-1}\) when the edge is in \(B\). Choose two of the three pair types in each side and turn all their safe edges red. No same-side triangle turns fully red because the third pair type stays blue. No red cross triangle arises by safety. A nongood graph therefore requires that for every partition and matching, some side has all three choices blocked. Each block is witnessed by an actual triangle with both corresponding edges unsafe.

For an actual triangle let \(S_i\) be the set of page colors in the complementary triple at its edge opposite color \(i\). A pair \(i,j\) is unsafe in \(|S_i||S_j|-|S_i\cap S_j|\) matchings. Summing at least three necessary witnesses over sixty palettes gives
\[
\sum_{\text{triangles}}\sum_{i<j}\bigl(|S_i||S_j|-|S_i\cap S_j|\bigr)\ge180.
\]
In particular there is a good coloring if each triangle has at most one edge whose pages use more than one color.

### Kempe changes

Fix two colors \(i,j\) and permit flips on components of their induced nonbare graph. For a pair of other colors \(c,d\), mark the unique \(i/j\) position of every triangle with other colors \(c,d\). If a component has marks of both original \(i,j\) colors in this column, both types persist under all flips. Otherwise each marked component gives one sign. Flips can send all marks to one chosen color and erase one of the two types. Two such flexible columns can both erase a type when their sign vectors agree everywhere or disagree everywhere on their common marked components. This includes intersections of size at most one. If an already absent type uses neither or both of \(i,j\), one flexible column suffices, since the absent type is preserved by the flips.

The unqualified order-67 case for proper six-colorings remains open.
