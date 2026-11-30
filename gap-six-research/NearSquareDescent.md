# Gap six from factors of a composite survivor

For $m>1$, let the divisor test accept $m$ if $m$ is nonsquare and every divisor $d>1$ satisfies
$$
 m\le d\big(d+10\,1_{m\equiv1\pmod3}\big).
$$
It suffices to test the smallest divisor exceeding one. All primes pass. Once $m>400$, the only composites that pass are products $q(q+6)$ of two primes. Consequently finding **one** passing pair $m,m+6$ with $m>(B+20)^2$ implies the existence of a prime $q>B$ with $q+6$ prime. This requires no density assumption on passing pairs. The equivalence between arbitrarily large passing pairs and the exact infinitude statement is kernel-checked in [GapSixSpread.lean](GapSixSpread.lean).

Indeed write $m=qr$ with $q$ the least prime factor. The test gives $r\le q+10$ and $q<r$ by the nonsquare condition. Since $q>B+10$ and every factor of $r$ is at least $q$, the inequality $r<q^2$ makes $r$ prime. Necessarily $m\equiv1\pmod3$, so $q$ and $r$ have the same residue modulo three. They are odd, and six is the only positive multiple of six at most ten. Conversely a product of primes $q(q+6)$ with $q>3$ satisfies the test.

For the cumulative functions $P(Y)$ for prime pairs and $Q(Y)$ for passing pairs (lower endpoint at most $Y$), this also gives
$$
 P(Y)\le Q(Y)\le P(Y)+2P(\sqrt{Y+6})+O(1).
$$
Each additional pair has a composite endpoint $q(q+6)\le Y+6$, and that endpoint can be in only two positions. There is no prior assumption about how often the internal prime pairs occur. In $10^6<m\le 2\cdot10^6$, direct enumeration found 13,033 prime pairs and three further passing pairs. For instance $1{,}267{,}867=1123\cdot1129$ and $1{,}267{,}873$ is prime.

## Exclusion for a growing interval of factor differences

For any odd factorizations $n=(s-a)(s+a)$ and $n+6=(t-b)(t+b)$ with positive factors, the following inequality holds:
$$
 |6+b^2-a^2|\ \ge\ s+t\ \ge\ 2\sqrt n .
$$
If $s=t$, then $a^2-b^2=6$, impossible modulo four. Otherwise the integer $|t-s|$ is at least one, and the expression on the left equals $|t-s|(t+s)$. The first inequality is also kernel-checked. In particular the squared factor differences of the two products differ by at least $8\sqrt n-24$. This is an obstruction on actual pairs at the prescribed distance.

Let $X<n\le2X$, $L=\log X$, and use a second test accepting odd nonsquares $m$ for which $m\le d(d+H)$ for every divisor $d>1$. Define $Q_H(X)$ as the number of pairs passing this test at both endpoints. For $1\le H\le X^{1/4}$ and all sufficiently large $X$, every composite survivor is $qr$ for odd distinct primes $0<r-q\le H$. Indeed the least divisor $q$ satisfies $q\gg\sqrt X$ and its cofactor lies in $(q,q+H]$, below $q^2$. The separation inequality prevents two composite survivors from occurring six apart. Thus $Q_H$ consists exactly of actual prime pairs plus pairs with one prime and a close-factor semiprime. The latter are counted once, without a double-composite term.

For any fixed $0<\eta\le1/4$, uniformly for $X^\eta\le H\le X^{1/4}$,
$$
 0\le Q_H(X)-[P(2X)-P(X)] \ll_\eta \frac{\sqrt X\,H}{L^3}.
$$
To see this write $q=s-a,r=s+a$ with $1\le a\le H/2$ and $s\asymp\sqrt X$. Both these forms and $(s-a)(s+a)\pm6$ must be prime. Enlarge to an enclosing rectangle of side lengths $O(\sqrt X)$ and $O(H)$. For each prime $\ell>3$, changing variables to $(q,r)$ modulo $\ell$ is invertible. The two axes contain $2\ell-1$ points and the disjoint hyperbola $qr=\mp6$ contains $\ell-1$. Hence the local density is $3/\ell-2/\ell^2$. For a squarefree modulus $d$ composed of these primes the total rounding error in the rectangular count is $O(3^{\omega(d)}(\sqrt X+H+d))$ by counting separately in each residue class. Apply the dimension-three upper sieve at level $H^{1/2}$ with sifting cutoff $H^{1/100}$. Its remainder sum is $O(\sqrt X H^{1/2}(\log X)^{O(1)})$ and its density product is $O((\log H)^{-3})$. These give the bound for both choices of sign. This estimate only bounds the excess over prime pairs. For $X=10^6,H=31$, the direct counts by number of composite endpoints were $13{,}033,\ 80,\ 0$.

For each fixed $H$, with an implied constant allowed to depend on $H$, the excess is $O_H(\sqrt X/L^3)$. Fix each nonzero $a\le H/2$ and sieve in $s$ alone. Apart from primes dividing $6a(a^2\mp6)$, the number of roots is $3+(\frac{a^2\mp6}{\ell})$. The quadratic character is nonprincipal since no integer square differs from $a^2$ by six. The prime number theorem for fixed progressions, or the convergence of the prime reciprocal sum twisted by this fixed character, gives sieve dimension three. A vanishing local survival density only improves the bound.

## Status of the lower estimate

Theorem 8 of Goldston, Graham, Pintz and Yıldırım gives an exponent pattern containing a square and four further distinct prime factors at each endpoint. Every such integer is removed by the preceding close-factor tests for large $X$, because a survivor has at most two prime factors. Theorem 3 in their separate paper on products of two primes permits both endpoints to have at most two prime factors and ensures a smallest factor above a tenth power. It does not constrain the difference between those factors to the interval required here. The construction gives no lower estimate for either passing-pair count on unbounded intervals. [Fixed-shift exponent patterns](https://arxiv.org/pdf/0803.2636) · [Small gaps between products of two primes](https://arxiv.org/pdf/math/0609615)
