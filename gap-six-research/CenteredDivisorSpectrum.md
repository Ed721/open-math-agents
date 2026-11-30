# Isolating the prime contribution to a gap-six correlation of centered divisor sums

Write $L=\log X$, $N=X/L^2$, and $S=4\prod_{\ell>2}(1-(\ell-1)^{-2})$ over primes. Let $P_6(X)$ count prime pairs $(n,n+6)$ with $X<n\le2X$. On squarefree $m>1$ set
$$
 D(m)=\sum_{d\mid m}\mu(d)\left(1-\frac{2\log d}{\log m}\right)_+ .
$$
The sum only uses divisors below $\sqrt m$. In particular $D(p)=1$. The results below concern estimates for composite contamination. No lower bound obtained here proves prime-pair infinitude.

## The shape of the divisor sum on composites

Let $q_1,\ldots,q_k$ be the prime factors, $t_i=\log q_i/\log m$, and $t_I=\sum_{i\in I}t_i$. No divisor of a nonsquare squarefree $m$ equals its square root. If $k$ is odd, complementing subsets gives
$$
 2D(m)=\sum_I(-1)^{|I|}(1-2t_I).
$$
This gives $D=0$ for odd $k\ge3$, and $D=1$ for $k=1$. For even $k$ let $\mathcal I=\{I:t_I<1/2\}$. Exactly one subset in each complementary pair belongs to $\mathcal I$, and complementary signs agree. Therefore $\sum_{I\in\mathcal I}(-1)^{|I|}=0$. Thus on a region with fixed $\mathcal I$,
$$
 D(m)=-2\sum_{i=1}^k a_i t_i,\qquad a_i=\sum_{I\in\mathcal I,\ i\in I}(-1)^{|I|}\in\mathbb Z .
$$
Every constant value on a full-dimensional region of the simplex is an even integer, since then the $a_i$ must coincide. In fact $m^{D(m)}$ is a rational square for even $k$, so $D(m)$ cannot equal any odd integer when $m$ is composite and squarefree.

## A uniform bound near every odd integer

Fix $0<\delta<1/2$. Let $R(m)$ indicate that $m$ is squarefree and $P^-(m)>X^\delta$, and set weights to zero off this set. For $X^{-\delta/4}\le v\le 1/2$, the number of pairs with both endpoints in $R$, a specified endpoint $m$ composite, and $\operatorname{dist}(D(m),2\mathbb Z+1)\le v$, is
$$
 \ll_\delta v X/L^2 . \tag{1}
$$
Here is a proof uniform even when the thickness shrinks as a power. The odd factor-count case has score zero. For even $k$, the number of factors, number of regions, magnitudes of the coefficients and number of candidate odd integers $j$ are bounded in terms of $\delta$. A constant region cannot contribute. Label the largest prime $q_k$ and choose $i<k$ with $a_i\ne a_k$. Split the interval for $m$ into $O(1/h)$ multiplicative intervals $[Y,(1+h)Y]$ with $h=\min(1,vL)$. Freeze all factors other than $q_i,q_k$. The level condition implies
$$
 \left|2\sum_{\ell<k}(a_\ell-a_k)\log q_\ell+(2a_k+j)\log Y\right|\ll_\delta v L .
$$
The admissible $q_i$ lie in a log interval of length $O_\delta(vL)$. The sum of their reciprocals is $O_\delta(v)$. For $vL\ge1$ this follows by division into unit log intervals. Otherwise enlarge to a physical interval of length comparable to $vL$ times its left endpoint $T\ge X^\delta$. The prime upper-bound sieve there gives $O_\delta(TvL/L)$ primes since this length exceeds $X^{\delta/2}$. The other fixed prime variables have bounded total harmonic mass, each ranging from $X^\delta$ to $3X$.

At fixed $d=\prod_{\ell<k}q_\ell$ the last prime lies in an interval of length $hY/d\gg hX^\delta$ whenever there is a candidate. Sieve $q_k$ and $dq_k\pm6$ to $X^{\delta/100}$. Every sieving prime above three has two excluded residue classes since the factors of $d$ exceed $X^\delta$. A dimension-two upper sieve bounds the count by $O_\delta(hY/(dL^2))$ uniformly. For example one may take level $X^{\delta/4}$, with CRT remainder sum $O(X^{\delta/4}L^{O(1)})$ negligible compared with the interval length. Summing over the previous factors and the $O(1/h)$ intervals proves (1). The same two-dimensional upper sieve gives $O_\delta(N)$ for the unrestricted rough-pair count.

For an even integer $J$ put
$$
 K_J(s)=\left|J^{-1}\sum_{a=0}^{J-1}\exp\big(\pi i a(s-1)\big)\right|^2 .
$$
At a prime the value is one. For $2\le J\le X^{\delta/4}$ we obtain
$$
 0\le\sum_{X<n\le2X} R(n)R(n+6)K_J(D(n))K_J(D(n+6))-P_6(X)
 \ll_\delta X/(JL^2). \tag{2}
$$
Indeed $0\le K_J\le1$ and it is bounded by $O(\min(1,(Jv)^{-2}))$ at distance $v$ from the nearest odd integer. Use (1) up to distance $1/J$ and then in successive doubling intervals up to $1/2$. Distances greater than $1/2$ cost $O_\delta(N/J^2)$. Either endpoint can be composite. In particular the error in (2) admits a power saving if $J$ grows as a sufficiently small fixed power.

As a finite check, with $X=100000$, $\delta=1/10$, direct enumeration gave $P_6(X)=1848$. The excess in (2) was $2330.26,483.32,118.51,56.80$ for $J=4,16,64,128$, respectively. These values illustrate the filter and are not used to infer any limiting count.

## A fixed low-degree version with an explicit error constant

Set $w=(2X+6)^{1/6}$, restrict to squarefree $m$ with $P^-(m)>w$, and write $x(m)=\max(0,D(m))$. There are at most five factors. The positive values of $x$ on this set are exactly $1$ for primes and $2\log q/\log m$ for semiprimes $m=qr$, $q<r$. To check the four-factor case, order the exponents $a\le b\le c\le d$. If $d\ge1/2$, only subsets of the first three can enter and the alternating difference of the resulting linear function vanishes. If $d<1/2$, the three pair terms to retain are $a+b,\ a+c,\ \min(a+d,b+c)$. Substitution gives
$$
 D=-\min(4a,2-4d).
$$
The formula extends across equalities by continuity.

Let $P_j$ denote the Legendre polynomials normalized at one, and define
$$
 H_s(x)=x^2\left[\frac{\sum_{j=0}^s(2j+1)P_j(3x-2)}{(s+1)^2}\right]^2 .
$$
Let $W_s(m)=H_s(x(m))$ on the restricted set and zero elsewhere. This lies in $[0,1]$ since the only positive arguments are in $[1/3,1]$ because $\log m\le\log(2X+6)$. Write $W_s=P+B_s$ with $P$ the prime indicator on the interval. The nonnegative $B_s$ is supported on semiprimes. Its one-variable mass in units $X/L$ tends to
$$
 b_s=\int_{1/3}^1 H_s(x)\frac{2\,dx}{x(2-x)}
 \le\frac{4}{3(s+1)^2}.
$$
Count the largest prime by the prime number theorem and sum harmonically over the smaller. The variable is $x=2\log q/L+O(1/L)$. The bound follows from $2x/(2-x)\le2$ and orthogonality of the shifted Legendre polynomials on $[1/3,1]$.

For each orientation the number weighted by $B_s$ at one endpoint with the other $w$-rough is at most $(4b_s+o(1))SN$. To verify this, partition the smaller prime log-exponent into fixed bins, use the supremum of its continuous weight on each, and refine after taking the limit in $X$. Each bin of the ordered semiprime sequence has Bombieri–Vinogradov distribution up to fixed exponents below $1/2$ by the convolution theorem applied to interval-restricted primes. One may impose increasing factors by first using disjoint log bins in both coordinates and bounding the diagonal strip by the same sieve with unrestricted ordering. All sieving divisors are made up of primes below $w$, hence coprime to the source integer. At primes above three the sieve density is $1/(\ell-1)$, and at two and three it is zero. The sieve product is $(S+o(1))e^{-\gamma}/\log w$. At level $X^{1/2-\epsilon}$ the upper linear sieve parameter tends to $3-6\epsilon$, giving coefficient $2/(1/2-\epsilon)$ after normalization. Let $\epsilon\downarrow0$. [Motohashi, convolution theorem](https://www.jstage.jst.go.jp/article/pjab1945/52/6/52_6_273/_article) [Matomäki and Zuniga-Alterman, linear sieve functions](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C)

Consequently
$$
 0\le\limsup_{X\to\infty}\frac{\sum_n W_s(n)W_s(n+6)-P_6(X)}{SN}
 \le 8b_s\le\frac{32}{3(s+1)^2}.
$$
Indeed $W_sW_s'-PP'\le B_s1_{P^-(n+6)>w}+1_{P^-(n)>w}B_s'$ pointwise, where primes denote evaluation at the shifted argument in this inequality. With only one filtered endpoint the error bound is $4b_s$. At $s=3$, a limit point strictly above $2/3$ for the normalized two-endpoint sum suffices. The genuinely needed result is a fixed-shift lower estimate for this sum. One-variable orthogonality supplies the upper estimate for interference from composites.

At $s=3$ the cubic inside the square is $P(x)=(-193+1035x-1755x^2+945x^3)/32$. Direct rational integration improves the two-endpoint threshold to **0.582**. Indeed on $[1/3,1]$ the degree-twelve polynomial
$$
 g(x)=\sum_{j=0}^{11}x^j/2^{j+1}+x^{12}/2^{12}
$$
majorizes $1/(2-x)$ by the geometric series remainder. Integrating $2xP(x)^2g(x)$ on this interval gives $5810972409014791/80011378825297920$, whose product by eight is less than $0.582$. Thus it suffices that $\sum W_3(n)W_3(n+6)/(SN)$ exceed $0.582$ on an unbounded sequence. The filters at both endpoints can be evaluated without a primality test there.

## What prescribed residue patterns give

Cheuk Fung Lau's theorem on consecutive primes selects $m$ entries, in nondecreasing index order, from a much longer prescribed word. The bound on repetitions refers to a selected index. It allows distinct indices carrying the same residue. In particular labeling the supplied indices with either color from the modulo-four dilation argument gives a color occurring at least half the time, from which $m$ distinct indices can be selected when the word has length at least $2m$. Thus this theorem's selection condition does not force a change of color or fix the distance at six. [Residue Class Patterns of Consecutive Primes, Definition 1.4 and Theorem 1.5](https://arxiv.org/pdf/2409.12819)
