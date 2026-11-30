# A fixed-power roughness cutoff in the gap-six parity criterion

This is a paper derivation. Put $m=p+6$ for primes $X<p\le2X$, $L=\log X$, $M=\int_X^{2X}dv/\log v$, $w=X^\delta$, and $P^-(1)=\infty$. A star restricts to $P^-(m)>w$. Write $\lambda(n)=(-1)^{\Omega(n)}$ and
$$G(m)=\sum_{d\mid m}\lambda(d)(\log(\sqrt m/d))_+,\qquad
S=4\prod_{q>2}(1-(q-1)^{-2}).$$
All Euler products below run over primes. I obtain
$$\lim_{\delta\downarrow0}\limsup_{X\to\infty}
 \left|M^{-1}\sum_p^*G(p+6)-S\right|=0.$$
This order of limits allows a fixed positive $\delta$ in the following implication. There are fixed $\delta,\xi,\rho>0$ such that it suffices, on a sequence $X\to\infty$, to prove
$$\max_{X\le v\le 2X}\left|\sum_{\substack{X<p\le v,\ d\mid p+6\\P^-(p+6)>w}}\lambda(p+6)\right|
\le\frac{\rho M}{\phi(d)\log w}\quad
(d\le X^{1/2-\xi},\ P^-(d)>w). \tag{1}$$
The implication would yield $\gg X/\log^2 X$ prime pairs on those intervals. The bound (1) is open in this argument.

## The ordinary mean

Let $V=\prod_{3<q\le w}(1-1/(q-1))\asymp1/\log w$. After expanding $G$, every $d$ may be taken $w$-rough. Sieve the remaining small primes $3<q\le w$ using dimension-one upper and lower beta-sieve weights at level $w^b$. For fixed sufficiently large $b$, their model sums against $1/\phi(e)$ differ from $V$ by $O(V(e^{-c b}+o_b(1)))$ with an absolute $c>0$. This follows from the fundamental lemma for the local factors $1/(q-1)$, which satisfy the dimension-one Euler product bound with an absolute constant. For either sign of $\lambda(d)$ both inequalities are available. In each band below, the coefficients of the prime-progression errors are bounded by one at each logarithmic layer. Indeed $k=de$ uniquely determines its rough part $d$ and its smooth part $e$. The layer $d\le t$, $p\ge t^2-6$ integrated against $dt/t$ gives the logarithmic weight with common prime interval endpoints across moduli. An arbitrary fixed log saving on the sums of AP errors suffices. [Beta sieve, Lemma 3.6 and equations (3.3)–(3.4)](https://arxiv.org/html/2501.16723v1)

Fix a large integer $J$ and put $s=2J$. Eventually $\delta$ is sufficiently small in terms of $J$. In the bands
$$\sqrt X/w^{j+1}<d\le\sqrt X/w^j,\qquad j\ge J,$$
use $b=j/2$. The moduli $de\le X^{1/2-j\delta/2}$ are within Bombieri–Vinogradov. Only $O(1/\delta)$ bands are nonempty. The sum of $1/\phi(d)$ over rough $d$ in any such band is $O(1)$ with an absolute constant as $X\to\infty$. For dyadic intervals $d\asymp D$ above $w$, the elementary upper sieve gives $O(D/\log w)$ integers, sieving to $\min(w,D^{1/4})$. Below $w$ only $d=1$ occurs. Also $d/\phi(d)\le2$ for all these $d$ when $X$ is large with fixed $\delta$. The largest logarithmic weight in band $j$ is $(j+2)\log w$. The total absolute sieving error in the model replacement, divided by $M$, is therefore
$$O\left(\sum_{j\ge J}(j+2)e^{-cj/2}\right)+o_{\delta,J}(1).$$

In the remaining region $\sqrt X/w^J<d\le\sqrt{2X+6}$, call a divisor $d$ good if it has a factor in $[X^\eta,X^{1/20}]$, with $\eta=8s\delta$. For good $d$ take $b=s$. Apply Maynard's Corollary 1.2 with excess exponent $\kappa=2s\delta$ and its second parameter equal to $\kappa$. Each $k=de$ is below $x^{1/2+\kappa}$, and inherits the convenient factor of $d$. For sufficiently small $\delta$ the factor exponents lie strictly between $3\kappa$ and $\min(1/10-12\kappa/5,1/2-20\kappa)$. These margins work for every endpoint $X\le x\le2X$. Maynard bounds the sum of the absolute AP errors at residue $-6$ with any fixed logarithmic saving. The integral over the layer costs at most $O(L)$. The fundamental-lemma error on the good part divided by $M$ is $O((J+2)^2e^{-cs})+o_{\delta,J}(1)$. [James Maynard, Corollary 1.2](https://arxiv.org/pdf/2006.06572)

For the other $d\asymp D$ in this region write $d=tr$, where $t$ contains all factors below $X^\eta$ with their multiplicities. Then $t<X^\eta$. Otherwise the first partial product reaching $X^\eta$ would be at most $X^{2\eta}<X^{1/20}$. Every prime factor of $r$ exceeds $X^{1/20}$. Since $D/t\gg X^{0.4}$, the upper sieve gives $O(D/(tL))$ possible $r$ for each $t$. The sum of $1/t$ is $O(1+\eta/\delta)$ by the Euler product over $w<q\le X^\eta$. A band of multiplicative width $w$ therefore has harmonic mass $O(\eta+\delta)$ of these bad $d$.

Uniformly for all rough $d$ in the near region, the number of actual starred primes with $d\mid m$ is $O(X/(d L\log w))$. For this, write $m=da$. Sieve out the two roots of $a(da-6)$ modulo $3<q\le w$ and then the roots of $da-6$ for $w<q\le X^{1/100}$. Ignoring 2 and 3 costs a constant. Primes dividing $d$ in the second set have no forbidden residue and their local correction is $\ll d/\phi(d)\le2$. Use the product of two nonnegative upper beta-sieve majorants, each at level $X^{1/10}$ on disjoint sets of primes. After expansion, the residue-count rounding errors total $O(X^{1/5}L^{O(1)})$ by the divisor bound on average. The main local product is $O(1/(L\log w))$. The length of the interval for $a$ is $\gg X^{0.49}$, and both sieve ratios are sufficient for constant upper bounds. The arithmetic model $M V/\phi(d)$ obeys the same upper bound. Discarding bad $d$ on both sides thus costs $O((J+2)^2(\eta+\delta)M)$. Replacing $\pi$ by $\operatorname{Li}$ uses the prime number theorem and partial summation against the logarithmic layers.

It remains to evaluate
$$V\int_X^{2X}\frac{dv}{\log v}
\sum_{\substack{d\le\sqrt{v+6}\\P^-(d)>w}}
\frac{\lambda(d)}{\phi(d)}\log\frac{\sqrt{v+6}}d.$$
Write the Dirichlet series in $d$ as $H_w(z)/\zeta(1+z)$. Its small-prime factors in $H_w$ are $(1-q^{-1-z})^{-1}$. Above $w$ the coefficient of $q^{-z}$ is $O(q^{-2})$ and the higher coefficients have summable absolute norm at $\Re z=-1/\log w$. The absolute coefficient norm of $H_w$ on that line is $O(\log w)$, since $\sum_{q\le w}(q^{1/\log w}-1)/q=O(1)$ by the prime harmonic estimate weighted by $\log q$. After multiplying by $V$, the coefficient tail beyond $X^{1/8}$ costs $O(e^{-1/(8\delta)})$. Here the inner convolution kernel $\sum_{n\le y}\mu(n)\log(y/n)/n$ is bounded on $y\ge1$ and equals $1+O_A((\log y)^{-A})$ for $y\ge2$ by the prime number theorem. The Euler factors at zero give $V H_w(0)=S\prod_{q>w}(1+1/((q+1)(q-2)))$. The normalized integral is consequently $S+O(e^{-1/(8\delta)})+o_\delta(1)$. Taking $X\to\infty$, then $\delta\downarrow0$, then $J\to\infty$ proves the displayed double limit.

## The signed mean

Choose a fixed $\delta$ for which the lower bound for the ordinary mean is $3SM/4$ for large $X$. Let $\xi=c_0\delta$ with $c_0$ small. The rough $d$ between $X^{1/2-\xi}$ and $\sqrt{2X+6}$ have harmonic mass $O((\xi L+1)/\log w)$. Their logarithmic weights are at most $\xi L+O(1)$. The same upper bound on starred primes for each near $d$ gives a total absolute contribution at most $O(M((\xi+1/L)/\delta)^2)$ to the signed mean. Choose $c_0$ so this is below $SM/8$. The other rough $d$ have total reciprocal totient $O(1/\delta)$ by the preceding band bounds. Integrating (1) over the common endpoint layers costs $O(\rho M/\delta^2)$. Choose $\rho$ sufficiently small in terms of $\delta$ to make this below $SM/8$.

The exact complementary-divisor identity gives $J_6(X)=\sum_p^*(1-\lambda(m))G(m)+o(M)$, where $J_6$ weights prime pairs by $\log(p+6)$. Indeed the square terms contribute $O(\sqrt X L)$, and $m=q t^2$ with $t>1$ rough can be bounded even by summing over all $t>w$ and all integer cofactors, at cost $O((X/w+\sqrt X)L)$. The lower bound for $J_6$ under (1) follows.

In a termwise check on $10^6<p\le2\cdot10^6$, $\delta=0.15$ left 43,994 rough shifts, including 13,033 primes. At $\xi=0.15\delta$ the signed sum below the cutoff was $-6411.52$ and the remaining strip gave $-211.09$. The ordinary sum was $184190.20$. The difference recovered the pair log weight $184994.68$ after subtracting $5818.13$ from composites. This checks the decomposition on a finite interval. The limiting estimates use small fixed $\delta$.

## Which even factorizations can contribute positively

There is also an exact way to narrow the upper bound on the signed contribution using the factors of a single shift. Squareful rough shifts may be discarded at cost $o_\delta(M)$: $\tau(m)\le 2^{O(1/\delta)}$, and the number of integers in the interval divisible by $q^2$ for any $q>w$ is $O(X/w+\sqrt X)$. On squarefree shifts the centered weight is zero for odd $\Omega(m)>1$ by the complementary-divisor identity. For a prime it is $\frac12\log m$.

For squarefree $m$ with even $\Omega(m)\ge2$, let $a\le b$ be the logarithms of its two smallest prime factors and $u=m/\exp(a+b)$, an integer. Pairing divisor choices for those two primes in the definition of $G$ gives
$$G(m)=\sum_{r s=u}\lambda(r)K_{a,b}\left(\tfrac12\log(s/r)\right),\qquad
K_{a,b}(x)=\min\{a,((a+b)/2-|x|)_+\}.$$
This follows by evaluating the centered second difference of the function $x\mapsto x_+$ at increments $a,b$. The two factors $r,s$ have the same parity of $\Omega$. For a semiprime, $G(m)=a$. For four factors with successive log sizes $a\le b\le c\le d$, the two extreme divisor choices have weight zero since $c+d\ge a+b$, giving the exact nonpositive formula
$$G(m)=-2\min\{a,((a+b-d+c)/2)_+\}.$$
For any even $\Omega(m)\ge6$, every positive term in the kernel expansion requires **both** $r$ and $s$ to have at least two prime factors and $|\log(s/r)|<a+b$. Indeed the empty choice and the full choice have weight zero, and a positive sign requires even $\Omega(r),\Omega(s)$. This describes factor by factor what must be upper-bounded if one uses the ordinary mean alone to force a prime shift. The outstanding terms are the semiprimes and these weighted pairs of composite factors. Negative contributions, including the entire four-factor class, may be kept to sharpen the bound.

There is a second restriction on the positive part. Order the distinct prime factors as $q_1<\cdots<q_k=Q$ for even $k\ge4$, set $v=m/Q$ and $t=\sqrt m/Q$. Then
$$G(m)=-2\sum_{d\mid v}\lambda(d)(\log(t/d))_+.$$
Indeed the untruncated sum of $\lambda(d)(\log\sqrt m-\log d)$ over $d\mid v$ vanishes because $v$ is squarefree with at least two factors. Reflect its terms beyond $\sqrt m$ by $d\mapsto v/d$, using $\lambda(v)=-1$. These yield one copy of the negative sum, and divisors of $m$ containing $Q$ give the other copy. If $t\le q_3$, at most the first two primes can contribute nontrivially inside the last sum. Their second difference of $x_+$ is nonnegative everywhere. Consequently **$G(m)>0$ requires $Qq_3<\sqrt m$**. All troublesome even shifts with at least four factors in the starred sum are thus simultaneously rough and smooth, with largest factor below $\sqrt{2X+6}/w$. An exhaustive check of the kernel on 4,095 squarefree products with two, four or six factors recovered the direct divisor sum in every case. Six-factor signs can differ. The factors $5,7,11,13,17,19$ give $G=9.17829\ldots$, whereas replacing $19$ by $85081$ gives $G=-0.00004701\ldots$.
