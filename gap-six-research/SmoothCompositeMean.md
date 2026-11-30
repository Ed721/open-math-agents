# Evaluating the large-prime-factor contribution to a centered Möbius sum

Write $L=\log X$, $N=X/L^2$, $M=\operatorname{Li}(2X)-\operatorname{Li}(X)$ and $S=4\prod_{\ell>2}(1-(\ell-1)^{-2})$, with the product over primes. For definiteness set
$$w=\exp(L^{1/10}),\quad T=L^{1/5},\quad
D=\sqrt{2X+6}\,e^T,\quad Y=(2X+6)/D.$$
Let $U(m)=\sum_{d\mid m,\ d\le D}\mu(d)$ and $P_6(X)=\#\{X<p\le2X:p,\ p+6\text{ prime}\}$. Sum over prime $p$ with $m=p+6$ and $P^-(m)>w$, indicated by a star. A paper calculation gives
$$\sum_p^*U(m)=o(N),\qquad
\sum_{\substack{p\\m\ {\rm composite},\ P^+(m)>Y}}^*U(m)=-2S N+o(N). \tag{1}$$
In particular
$$P_6(X)=2S N-
\sum_{\substack{p\\P^+(m)\le Y}}^*U(m)+o(N). \tag{2}$$
The remaining sum contains only composites, all of whose prime factors lie between $\exp(L^{1/10})$ and $\sqrt{2X+6}\exp(-L^{1/5})$. A liminf of that sum divided by $N$ strictly below $2S$ suffices for the conjecture. I have no such bound.

## Removing a large prime factor

For a composite $m$ and a prime $Q\mid m$ with $Q>Y$, the cofactor $v=m/Q$ is less than $D$. When $Q\nmid v$, splitting the divisors according as they contain $Q$ gives the exact identity
$$U(m)=-\sum_{\substack{r\mid v\\ Qr\le D}}\mu(r). \tag{3}$$
The divisors of $v>1$ cancel in the unrestricted Möbius sum. Formula (3) allows repeated factors within $v$. For a prime $m$ the original sum equals one and the right side vanishes, since $m>D$.

There are at most two prime factors above $Y$, counted with multiplicity. If distinct $Q,Q'>Y$ both divide $m=QQ'u$ and $u>1$, every squarefree divisor containing at most one of these primes is at most $D$, since it divides $m/Q$ or $m/Q'$. Every divisor containing both exceeds $D$. Here $Q,Q'$ are coprime to $u$ as $Y^3>2X+6$. It follows that $U(m)=-\sum_{r\mid u}\mu(r)=0$ for such $m$. When $u=1$ the extra counting of this $m$ has weight $-1$. If instead $m=Q^2u$ with $Q>Y$, the two contributions to $U(m)$ are $\sum_{r\mid u}\mu(r)$ and $-\sum_{r\mid u,\ Qr\le D}\mu(r)$. On the marked side $Qr\le D<Y^2$ forces $r<Q$, so divisors of $m/Q$ in this range are again divisors of $u$. The missing contribution is one precisely when $u=1$.

The exact correction to (4) is consequently **plus one for each semiprime whose two factors both exceed $Y$**, including squares. Their number for which $p$ is prime is $O((T+1)X/L^3)=o(N)$. Fix $Q$ in $(Y,D]$ and apply the dimension-two upper sieve to $Q'$ and $QQ'-6$ on an interval of length $X/Q=X^{1/2+o(1)}$, obtaining $O(X/(QL^2))$. The possible local correction at $Q$ is bounded absolutely. The reciprocal prime sum on $(Y,D]$ is $O((T+1)/L)$ by the prime number theorem.

Thus the second sum in (1) is, up to $o(N)$,
$$-\sum_{\substack{Y<Q\le D\\Q\ {\rm prime}}}
  \sum_{\substack{r\le D/Q\\P^-(r)>w}}\mu(r)
  \#\{X<p\le2X:Qr\mid p+6,\ P^-(p+6)>w\}. \tag{4}$$
In particular the original sign on arbitrarily factored large cofactors has disappeared from this part.

## Prime progression estimates

Put $V=\prod_{3<\ell\le w}(1-1/(\ell-1))$. Sieve $m$ by two consecutive inclusion–exclusion polynomials of degrees $J,J+1$ with $J=\lceil C\log L\rceil$. The positive next homogeneous term bounds the error even in the signed sums, after taking absolute values of the outer coefficients. The main density of this error is at most $(\sum_{3<\ell\le w}1/(\ell-1))^{J+1}/(J+1)!$, smaller than $L^{-10}$ for a sufficiently large constant $C$. The two primes 2 and 3 never divide these shifts for large $X$. The unsigned outer reciprocal-totient costs are $O(L)$ for the full sum, and $O((1+T)^2)$ is more than sufficient in (4).

The moduli in the first sum in (1) are $de$, with $d$ rough and $e$ smooth, so each modulus has a unique decomposition. In (4) the modulus is $Qre$. Again the smooth part $e$ is unique, and $Q$ is the only factor above $Y$ of $Qr$, since $Qr\le D<Y^2$ and $r\le D/Y$. The coefficients of the progression errors are bounded by one, for the inclusion–exclusion sums and the next-term bound. All moduli are at most $D w^{J+1}=\sqrt X\exp(O(T))$.

Below $\sqrt X/L^B$ use Bombieri–Vinogradov. The other moduli occupy $O(T+\log L)$ dyadic boxes. The fixed-residue Bombieri–Friedlander–Iwaniec estimate with residue $-6$ costs $O(X(T+\log L)^2/L^3)$ on each box, for both endpoints of the prime interval. The total is $O(X(T+\log L)^3/L^3)=o(N)$. All endpoints here are fixed across moduli. Replacing $\pi(2X)-\pi(X)$ by $M$ uses the ordinary prime number theorem. [BFI theorem in interval form, Fiorilli, Theorem 1.2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6F019883E34D9946AFD27A30A4061440/S0008414X00009342a.pdf/on_a_theorem_of_bombieri_friedlander_and_iwaniec.pdf)

It follows that the full sum is $M V\sum_{d\le D,\ P^-(d)>w}\mu(d)/\phi(d)+o(N)$. The model for (4) is
$$-M V\sum_{\substack{r\le e^{2T}\\P^-(r)>w}}\frac{\mu(r)}{\phi(r)}
           \sum_{Y<Q\le D/r}\frac1{Q-1}+o(N).$$
The inner prime sum is $2\log(D/(rY))/L+O((T+1)^2/L^2+L^{-4})$, uniformly in $r$. This follows by expanding the reciprocal-prime integral around $\log Q=L/2+O(T+1)$ and using the prime number theorem with logarithmic savings. Since $\sum_{r\le e^{2T}}1/\phi(r)=O(T+1)$ and $T^3=o(L)$, this replacement costs $o(N)$.

## The two Möbius kernels

Factor the Dirichlet series $\sum_{P^-(r)>w}\mu(r)r^{-s}/\phi(r)$ as $H_w(s)/\zeta(1+s)$. At $\ell\le w$ the Euler factor of $H_w$ is $(1-\ell^{-1-s})^{-1}$. At $\ell>w$ it is $(1-\ell^{-s}/(\ell-1))/(1-\ell^{-1-s})$. These give $V H_w(0)=S$ exactly. The norm of the absolute coefficients of $H_w$ at $\Re s=-1/\log w$ is $O(\log w)$. For the small primes, $\sum_{\ell\le w}(\ell^{1/\log w}-1)/\ell=O(1)$ and Mertens' product gives the bound. For larger primes the correction from one has summable absolute norm. As $V\asymp1/\log w$, the normalized tail of the coefficients above $Z$ is $O(\exp(-\log Z/\log w))$.

For the full model, convolve with $\sum_{n\le y}\mu(n)/n\ll_A(\log y)^{-A}$ for $y\ge2$, splitting the $H_w$ coefficients at $\sqrt D$. The kernel is bounded for all $y\ge1$. This gives $V\sum_{d\le D,\ P^-(d)>w}\mu(d)/\phi(d)=o(1/L)$. For the restricted model, convolve with $\sum_{n\le y}\mu(n)\log(y/n)/n=1+O_A((\log y)^{-A})$ for $y\ge2$, also bounded for $y\ge1$. At $Z=e^T$ the normalized coefficient tail is $O(e^{-T/\log w})$. Therefore
$$V\sum_{\substack{r\le e^{2T}\\P^-(r)>w}}\frac{\mu(r)}{\phi(r)}
       \log\frac{e^{2T}}r=S+o(1).$$
Both one-variable kernel estimates follow from the prime number theorem by partial summation, using the simple zero of $1/\zeta(1+s)$ at zero for the logarithmically weighted kernel. This proves (1) and (2).

## An integer benchmark for the remaining sum

Let $\mathcal B$ be all integers $X+6<m\le2X+6$ whose prime factors lie in $(w,Y]$. Then
$$\sum_{m\in\mathcal B} U(m)=(1+o(1))X/L.$$
For this calculation use the same projection (3) and the same two sums over *all* integers with $P^-(m)>w$. Divisibility by $de$ now has main density $1/(de)$ and rounding error $O(1)$, whose total cost is $O(Dw^{J+1})=o(X/L)$. Sieve also at 2 and 3. Replace $V$ by $\prod_{\ell\le w}(1-1/\ell)$, replace $1/\phi(r)$ by $1/r$, and replace the prime sum over $Q$ weighted by $1/(Q-1)$ by the one weighted by $1/Q$. In this case $H_w(s)=\prod_{\ell\le w}(1-\ell^{-1-s})^{-1}$ and the normalized Euler product at zero is one. The full mean is $o(X/L)$, the nonsmooth composite sum is $-(2+o(1))X/L$, and the prime contribution is $(1+o(1))X/L$. The double-mark correction is $O((T+1)X/L^2)$ by the ordinary prime number theorem for $Q'$. This proves the benchmark.

Equation (2) can thus be expressed as
$$P_6(X)=S N-\sum_{m\in\mathcal B}U(m)
\left(1_{\{m-6\ {\rm prime}\}}-\frac{S}{L}\right)+o(N).$$
In this form, a one-sided estimate for a centered prime weight on integers with at least three prime factors suffices. Indeed $Y^2<X$ for large $X$, including when factors are counted with multiplicity. The statistic $U$ has both signs on this set, so an upper bound for the total number of primes in this smooth set alone does not control the discrepancy.

As a check of the exact counting before estimating errors, take $X=10^6,w=7,D=5000,Y=(2X+6)/D$. Direct enumeration gives a total score of 922, made up of $-1008$ from smooth shifts, $13033$ from prime shifts, and $-11103$ from the other composites. The marked calculation for the latter gave $-15108$ plus the exact correction of 4005, including nine squares.

## A correlation supported on composites at both endpoints

For a separate choice of cutoffs, put $0<s\le1$, $D_s=\sqrt{2X+6}\,w^{s/2}$, $Y_s=(2X+6)/D_s$, and $b_s=2s e^{-\gamma}$, where $\gamma$ is Euler's constant. Define
$$A_s(m)=1_{P^-(m)>w}
\sum_{\substack{d\mid m,\ d\le D_s\\P^+(d)\le Y_s}}\mu(d),\qquad P^+(1)=1.$$
Define $C_s(m)$ on the interval $X<m\le2X+6$ by the following cases.

* For $w$-rough $m$ with $P^+(m)\le Y_s$, take $\sum_{d\mid m,\ d\le D_s}\mu(d)$.
* For $m=Q_1Q_2$ with both prime factors above $Y_s$, take one, allowing a square.
* Elsewhere take zero.

Then $A_s=1_{\mathbb P}+C_s$ exactly. For any $m$ with a prime factor above $Y_s$, the entire part of $m$ supported on smaller or equal primes is at most $D_s$. Its Möbius divisor sum is one only when that part equals one. There can be at most two primes larger than $Y_s$. In particular $C_s$ is supported entirely on composite numbers with largest factor at most $D_s$. Except for the explicit semiprime class they have at least three factors and largest factor at most $Y_s$.

Fix nonnegative smooth $W$ compactly supported inside $(1,2)$ with integral one. Write $P_{6,W}=\sum_n W(n/X)1_{\mathbb P}(n)1_{\mathbb P}(n+6)$. A two-endpoint calculation gives, for any fixed $s,t\in(0,1]$,
$$P_{6,W}=\sum_n W(n/X)C_s(n)C_t(n+6)
+ S(b_s+b_t-b_s b_t)N+o_{s,t,W}(N). \tag{5}$$
In particular $s=t=e^\gamma/2<1$ makes the explicit term exactly $S N$. A lower bound strictly above $-S$ for the normalized composite sum along any unbounded sequence is sufficient.

To see (5), first compute the two mixed prime means $\sum W P A_t$ and $\sum W A_s P$. They are respectively $(b_t S+o(1))N$ and $(b_s S+o(1))N$. Use the progression calculation above, with either residue $-6$ or $6$, and partial summation in the fixed smooth weight. In the rough-divisor model, the restriction $P^+(d)\le Y_s$ removes exactly the individual primes $Y_s<Q\le D_s$ from the unrestricted divisor sum. Indeed $D_s/Y_s=w^s\le w$, and any other factor would exceed $w$. Those individual coefficients were $-1$. Their reciprocal-totient sum is $(2s+o(1))\log w/L$ by the prime number theorem. Multiplying by $V\sim S e^{-\gamma}/\log w$ gives the mixed means. The unrestricted Möbius model has arbitrary logarithmic saving as above.

For $\sum W A_s A_t$, let $V_1=\prod_{\ell\le w}(1-1/\ell)$ and $V_2=\prod_{\ell\le w}(1-\nu_6(\ell)/\ell)$, where $\nu_6(\ell)$ is the number of distinct residues $0,-6$ modulo $\ell$. Define $K_s=\sum_{d\le D_s,\ P^-(d)>w,\ P^+(d)\le Y_s}\mu(d)/d$. The same argument with integer densities gives $V_1 K_s=(b_s+o(1))/L$. The zero-frequency lattice term in the double sum, after sifting, is
$$X V_2\sum_{\substack{d,e\ {\rm in\ the\ respective\ }K_s,K_t\\(d,e)=1}}\frac{\mu(d)\mu(e)}{de}.$$
Removing coprimality costs $O(X L^2\sum_{\ell>w}\ell^{-2})=o(N)$. The remaining main term is $X V_2 K_s K_t=(S b_s b_t+o(1))N$, since $V_2/V_1^2\to S$.

For the remainder, enforce $(n,6)=1$ separately and expand both small-prime masks into the same two Bonferroni sums. A discarded tail is bounded by its positive next homogeneous term times an upper polynomial on the other side, using the positive unsigned divisor sums for the two outer coefficients. The model errors are $o(N)$ by the factorial estimate with $C$ large, even after the polynomial logarithmic costs from both outer sums. Each combined modulus on either endpoint has size $\le X^{1/2+o(1)}$ and a bounded coefficient, by uniqueness of its rough and smooth parts. Process the two possible classes for $n\bmod 6$ and discard pairs of moduli sharing a prime above 3, for which there is no solution. On dyadic boxes of lengths $U,V$, Poisson summation gives nonzero-frequency phases $e(\pm h\bar u/v)$ times a constant on each pair of residue classes modulo six. The smooth weight decays to arbitrary order in $|h|X/(UV)$, also after partial summation in $u,v$. Duke–Friedlander–Iwaniec's Theorem 2 therefore bounds the contribution on each box by $X^{o(1)}(UV)^{7/8}(U+V)^{11/48}\le X^{95/96+o(1)}$. Here the factor $X/(UV)$ from Poisson cancels the effective length $UV/X$ of the frequency sum. When that length is below one the nonzero terms have additional decay. This argument applies to the signed terms and to the Bonferroni error majorants. Inserting the two mixed means and the double mean in the product of $C_s=A_s-1_{\mathbb P}$ and $C_t=A_t-1_{\mathbb P}$ gives (5). [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf)

## Keeping every unknown prime factor in a fixed power range

The following version works for the sharp interval $X<n\le2X$ and uses only sub-square-root distribution of primes. Fix $0<\theta<1/2$ and $s=\theta e^\gamma<1$. Now use $w=X^\delta$, $D=X^\theta$, $Y=D/w^s$, with $\delta$ small and fixed. Define $A(m)$ by the same smooth-divisor sum with cutoff $D$ and roughness $w$. To define $C(m)$ entirely by factorization, set it to zero unless $m$ is composite with all prime factors in $(w,(2X+6)/Y]$, and otherwise set $C(m)=A(m)$. Then $A(m)=1_{\mathbb P}(m)+C(m)$ on the required intervals. Indeed if a prime $Q>(2X+6)/Y$ divides a composite, the cofactor $1<m/Q<Y$ has all its divisors below $D$, and $Q>D$ for large $X$. Its full Möbius sum vanishes.

With these cutoffs one obtains the double limit
$$\lim_{\delta\downarrow0}\limsup_{X\to\infty}
\left|\frac{P_6(X)-\sum_{X<n\le2X}C(n)C(n+6)}{N}-S\right|=0. \tag{6}$$
For example take $\theta=2/5$. For all sufficiently small fixed $\delta$ both endpoints of every nonzero summand are composite, each prime factor is between $X^\delta$ and $X^{0.61}$, and each endpoint has at most $\lceil 2/\delta\rceil$ prime factors counting multiplicity. A lower bound of $-S N/2$ for this sum along unbounded $X$, for any sufficiently small such fixed $\delta$, would prove infinitude.

Here are the main-term and error calculations. On rough integers $d\le D$, the two reciprocal weights $1/\phi(d)$ and $1/d$ have ratio $1+o_\delta(1)$ uniformly. Their absolute sums are $O_\theta(1/\delta)$ by the prime Euler product between $X^\delta$ and $X^\theta$. For fixed $\delta$, the unrestricted rough sum of $\mu(d)/d$ tends to the Dickman function $\rho(\theta/\delta)$. Expand according to the number $j\le\theta/\delta$ of distinct prime factors, average over their order, and apply the prime harmonic sum to the variables $\log q/\log w$. The resulting finite integral series at $u=\theta/\delta$ has terms $(-1)^j/j!$ times $\int_{t_i\ge1,\ \sum t_i\le u}\prod_i dt_i/t_i$. Repeated primes have negligible mass. This series equals one on $[0,1]$ and satisfies $u\rho'(u)=-\rho(u-1)$ by differentiation and symmetry. The usual Dickman bound $\rho(u)=o(1/u^2)$ also follows by iterating $u\rho(u)=\int_{u-1}^u\rho(t)\,dt$ and monotonicity. Removing primes $Y<Q\le D$ from the allowed divisors consequently gives the limiting reciprocal sum
$$k_\delta=\rho(\theta/\delta)+\log(\theta/(\theta-s\delta)).$$
No multiple of one of these primes by a nontrivial rough factor is at most $D$. Thus $b_\delta=e^{-\gamma} k_\delta/\delta\to e^{-\gamma}s/\theta=1$.

For mixed sums apply the dimension-one fundamental lemma at level $X^\eta$, with $\eta=(1/2-\theta)/2$, to each rough $d$. Its relative upper and lower errors in the density $V$ are $O(e^{-c\eta/\delta})+o_\delta(1)$ for sufficiently small $\delta$. After summing in $d$ the absolute error is $O_\theta(N\delta^{-2}e^{-c\eta/\delta})+o_\delta(N)$. Bombieri–Vinogradov bounds the progression remainders because every modulus is $\le X^{\theta+\eta}$ and has a unique smooth and rough decomposition. The mixed main term on either side is $(S b_\delta+o_\delta(1))N$.

For the double sum, fix rough $d,e$ from the two outer weights. Shared factors are impossible. Sieve $n(n+6)$ simultaneously to $w$ using the dimension-two fundamental lemma at the same level $X^\eta$. At each small prime the density is $\nu_6(\ell)/\ell$, independent of the fixed rough moduli, by CRT. The count with an additional squarefree sieve divisor $r$ has rounding error $O(2^{\omega(r)})$ from its residue classes. Summed over all $d,e,r$, this costs $O(D^2 X^\eta L^{O(1)})=o(N)$. The density error relative to $N$ is $O_\theta(\delta^{-4}e^{-c'\eta/\delta})+o_\delta(1)$. Removing the coprimality condition from the reciprocal sums again costs $o_\delta(N)$ since $w$ is a fixed power. As $V_2/V_1^2\to S$, the double main term is $(S b_\delta^2+o_\delta(1))N$. Substitution in the exact expansion gives (6). Both fundamental-lemma applications use the sign of each outer coefficient to select between the upper and lower inequalities. [Beta sieve, Lemma 3.6](https://arxiv.org/html/2501.16723v1)

A separate finite check used $150000<n\le300000$ with $D=126,w=5,Y=45$. The support identity held at every endpoint. There were 2,615 prime pairs, and the four terms of the exact correlation expansion gave $107+3469+3465-4426=2615$. The example tests the finite algebra. The one-sided bound for the composite correlation in (6) remains unproved.
