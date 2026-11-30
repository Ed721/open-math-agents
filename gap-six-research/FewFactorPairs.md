# A positive fixed-shift criterion with two to four factors

Let $P_6(X)$ count primes $n$ in $X<n\le 2X$ with $n+6$ prime. Write $L=\log X$, $N=X/L^2$, and $S=4\prod_{q>2}(1-1/(q-1)^2)$, with the product over primes. For a fixed smooth real function $F$ on $[0,\infty)$ with $F(0)=1$ and support in $[0,r]$, $r<1/4$, put
$$
 A(m)=\left(\sum_{d\mid m}\mu(d)F(\log d/L)\right)^2,\qquad
 b=\int_0^\infty F'(t)^2\,dt.
$$
Let $H_j(m)=A(m)$ if $m$ is squarefree, has exactly $j$ prime factors, and every prime factor exceeds $X^{1/1000}$. Otherwise set $H_j(m)=0$. Write $U=H_2+H_3$ and $V=H_4$. With all sums over the interval above, define
$$
 T_6(X)=\sum_n \big[U(n)U(n+6)+U(n)V(n+6)+V(n)U(n+6)\big].
$$
There exists such an $F$ with the following properties.

* If $\limsup_{X\to\infty}T_6(X)/(SN)>17.8$, then $P_6(X)\gg X/\log^2 X$ along an unbounded sequence. This would give the requested infinitude.
* Let $u=\lim (L/X)\sum U(n)$ and $v=\lim (L/X)\sum V(n)$. The product of the one-variable densities for these classes satisfies $u^2+2uv>17.85$.

The second assertion is an unconditional benchmark. Deducing the first assertion's hypothesis for the fixed shift from this benchmark is open in this argument.

## Divisor correlation

With $P=1_{\mathbb P}$ and $C=A-P$, both $C$ and $A$ are nonnegative on the interval since $A=1$ at primes. Shifting the interval by six preserves this property. Hence $T_6\le\sum C(n)C(n+6)$. The two mixed means and the integer mean give
$$
 \sum P(n)A(n+6)\sim\sum A(n)P(n+6)\sim S b N,\qquad
 \sum A(n)A(n+6)\sim S b^2 N .
$$
Expansion yields $P_6(X)\ge T_6(X)-S b(b-2)N+o(N)$.

Here are details of the constants. In the integer mean expand four divisor sums. Each compatible pair of least common multiples has the CRT density of its one class. The total rounding error is $O_F(X^{4r})$. In a mixed mean the admissible modulus $h=[d,e]\le X^{2r}$ is coprime to six and has prime density $1/\phi(h)$ relative to the ordinary prime count. Other residue classes contribute only primes dividing six. Bombieri–Vinogradov applies with any fixed logarithmic saving. The multiplicity is bounded by $3^{\omega(h)}$ since the divisors are squarefree. For the weighted error use Cauchy–Schwarz, the ordinary unweighted theorem with enlarged saving, and $E(h)\ll X/\phi(h)$ for the maximum absolute progression error here. The sum of $9^{\omega(h)}/\phi(h)$ up to $X$ is a fixed power of $L$.

For each squared cutoff, insert the Fourier transform of a smooth compact extension of $e^tF(t)$. The two divisor variables acquire exponents $z_j=(1+i\xi_j)/L$, with either Fourier sign convention after reversing the frequencies. The singular factor at that endpoint is
$$
 K(z_1,z_2)=\frac{\zeta(1+z_1+z_2)}{\zeta(1+z_1)\zeta(1+z_2)} .
$$
Removing one such factor per squared cutoff leaves an Euler product with $O(1/q^2)$ errors uniformly for nonnegative real parts outside the primes dividing six. Indeed the first-order terms come from one nonempty divisor selection at one endpoint. Simultaneous selections at both endpoints are incompatible at $q\nmid6$. For a mixed mean replacing $1/q$ by $1/(q-1)$ costs $O(1/q^2)$. At zero the local density quotient in the integer mean is $(1-\nu_6(q)/q)/(1-1/q)^2$, where $\nu_6(q)$ counts the residues $0,-6$. The mixed quotient is $1/(1-1/q)$ for $q\mid6$ and $(1-1/(q-1))/(1-1/q)$ otherwise. Both products are $S$. Finally $LK\to (1+i\xi_1)(1+i\xi_2)/(2+i\xi_1+i\xi_2)$. Inserting the integral of the exponential for the reciprocal denominator gives $b$ by Fourier inversion. To control tails, discard frequencies exceeding $L^{1/4}$ using rapid decay and the absolute Euler product bound $L^{O(1)}$. Inside this range the pole expansion bounds each $LK$ by a polynomial in the frequencies for dominated convergence. This is the divisor correlation method of [Polymath, Section 4](https://arxiv.org/pdf/1407.4897), with the local factors at the fixed shift retained.

## Individual factor densities

Put $\delta=1/1000$, $t_k=1-\sum_{i<k}t_i$, and
$$
 D_F(t)=\sum_{I\subseteq\{1,\ldots,k\}}(-1)^{|I|}F\Big(\sum_{i\in I}t_i\Big).
$$
For $k=2,3,4$, the ordinary prime number theorem gives
$$
 m_k(F)=\lim_{X\to\infty}\frac{L}{X}\sum_n H_k(n)
 =\int_{\delta\le t_1\le\cdots\le t_k}\frac{D_F(t)^2}{\prod_i t_i}\,dt_1\cdots dt_{k-1}.
$$
To see this, fix the first $k-1$ increasing primes with product $d$. Count the last prime in $(X/d,2X/d]$ using the prime number theorem, with $\log p_k/L=1-\log d/L+O(1/L)$. Away from the ordering boundary its count is $(1+o(1))X/(d\log(X/d))$, uniformly since the last exponent stays bounded away from zero. Use the prime harmonic sum on log-exponent boxes for the other variables. Shrinking boxes at the ordering boundary cost a vanishing contribution by the same harmonic sum and the prime upper bound in the full interval. Repeated large primes have negligible density since $\sum_{p>X^\delta}1/p^2=O(X^{-\delta})$. This proves the formula and gives $u=m_2+m_3, v=m_4$.

First take $F_0(t)=(1-4t)_+^2$, so $b_0=16/3$ and $b_0(b_0-2)=160/9$. The integer calculation below gives $u_0^2+2u_0v_0>17.869$. The integral densities are continuous in the uniform norm on this compact simplex. Smooth functions with support ending strictly below $1/4$ and value one at zero approximate $F_0$ in $C^1([0,1])$ by first compressing the support, then mollifying a smooth left extension near zero and normalizing. Thus one can fix $F$ with $b(b-2)<17.8$ and $u^2+2uv>17.85$. No uniform-in-profile sieve asymptotic is needed.

## Exact quadrature lower bound

[FewFactorIntegral.cpp](FewFactorIntegral.cpp) uses integer arithmetic throughout. On grid $M=1000$ take full boxes $a_i/M\le t_i\le(a_i+1)/M$ in the first $k-1$ coordinates. The indices are nondecreasing, $a_1\ge M\delta$, and the last dependent coordinate is at least the largest independent coordinate throughout the box. Skip boxes near the boundary where this condition fails. Equal independent indices require the symmetry factor $1/\prod_j e_j!$ for the multiplicities of the equal bins.

Let $B$ be a full box before applying that factor. Use uniform expectation on $B$ and write $c_i=\mathbb E_B t_i$. By Cauchy–Schwarz the mean integrand is at least $(\mathbb E_B D_{F_0})^2/(\mathbb E_B\prod t_i)$. Independence of the first $k-1$ variables and $t_k=1-\sum_{i<k}t_i$ give
$$
 \mathbb E_B\prod t_i=\Big(\prod_{i<k}c_i\Big)\Big(c_k-\sum_{i<k}\mathrm{Var}(t_i)/c_i\Big)\le\prod_i c_i .
$$
The derivative of $F_0$ is 32-Lipschitz, so the mean of a subset term differs from its midpoint value by at most 16 times the variance of its argument. This variance is $h/(12M^2)$, where $h$ counts independent coordinates that have coefficient $1$ or $-1$ after eliminating $t_k$. Summing $h$ over subsets gives $(k-1)2^{k-1}$. Accordingly the program computes $4M^2 D_{F_0}(c)$ exactly, takes its absolute value, subtracts $6(k-1)2^{k-1}$ after rounding $16/3$ upwards, and takes the positive part. Dividing by $4M^2$ gives a lower bound for $|\mathbb E_B D_{F_0}|$. Each cell integral is rounded down to a multiple of $10^{-14}$.

| Factors | Cells retained | Integral lower bound |
| --- | ---: | ---: |
| 2 | 499 | 2.17688557201344 |
| 3 | 82,834 | 1.60515798968370 |
| 4 | 6,882,111 | 0.47133387184304 |

These rational bounds give $u_0^2+2u_0v_0\ge17.86906397340229707788127799$. The finer grid $M=2000$ gives respective lower bounds $2.17689613516115, 1.60705604640647, 0.47303442073997$. Both runs concern the one-variable integrals. The necessary lower estimate for $T_6$ concerns two different integers at one specified separation.

## An unconditional contribution at shift six

For the same sufficiently close smooth approximation, one can prove
$$
 \liminf_{X\to\infty} T_6(X)/(SN)>0.000039 .
$$
This uses only the orientation with $n$ a semiprime. Put $\theta=0.375$, $c=0.10$, $y=0.29$ and $\eta=0.79$. Choose distinct primes $p,q$ with $X^{0.07}<p,q<X^{0.08}$, let $n=p\ell$ for a prime $X/p<\ell\le 2X/p$, and impose $q\mid p\ell+6$. Set $m=(p\ell+6)/q$. Sift $m$ to $X^c$. For each remaining $m$, use the weight
$$
 W(m)=1-\eta^{-1}
 \sum_{\substack{h\mid m,\ h\ {\rm prime}\\ X^c\le h<X^y}}
       \left(1-\frac{\log h}{yL}\right).
$$
If $m$ is squarefree with at least four factors, the inner sum is at least $4-\log(m)/(yL)>\eta$ for all sufficiently large $X$, since $(4-\eta)y>0.93$. Thus $W>0$ requires at most three factors once square divisors are removed. Each such $n$ determines $p$ uniquely as its smaller factor, and $q$ uniquely as the only prime below $X^c$ dividing $n+6$. The square-divisor exceptions among the sifted numbers contribute $o(N)$ to the positive part, by summing $O(X/h^2+1)$ for $X^{0.07}<h\le \sqrt{2X+6}$. The weights are bounded above by one.

Write $M_{pq}=(\operatorname{Li}(2X/p)-\operatorname{Li}(X/p))/(q-1)$. Divisibility by squarefree $d$ in $m$ has main term $M_{pq}g(d)$, with multiplicative local factors $g(h)=1/(h-1)$ for $h\nmid 6pq$, $g(q)=1/q$, and $g(h)=0$ for $h\mid 6p$. Indeed, the prime $\ell$ then occupies one reduced class modulo $qd$ whenever $g(d)>0$. The sieve product is
$$
 \prod_{h<X^c}(1-g(h))=(1+o(1))S e^{-\gamma}/(cL)
$$
uniformly in $p,q$, by Mertens' theorem. Changing the factors at $p,q$ costs relative $o(1)$.

Apply the lower linear sieve to the first term in $W$ with level $X^\theta$. For each marked $h$ in the second term apply the upper sieve with level $X^\theta/h$ and local main density $M_{pq}g(h)$. The errors summed over $p,q,h,d$ are $o(N)$. In fact for each fixed $p$ the modulus is at most $X^{0.08+\theta}=X^{0.455}$, whereas $\sqrt{X/p}\ge X^{0.46}$. Both the prime in the prescribed class and the interval length are on scale $X/p$. At fixed modulus the choices of $q$ and a marked $h$, when present, have bounded multiplicity since their sizes exceed fixed powers of $X$. The remaining sieve modulus is determined. Bombieri–Vinogradov bounds the summed errors with arbitrary log saving, and $\sum_p1/p=O(1)$ over the chosen interval. The linear sieve main-term errors are uniform here since the Euler density satisfies the dimension-one product bound uniformly and the sieve parameters range over compact positive intervals.

In the lower term $s=\theta/c=3.75$, and in the upper term $s=(\theta-t)/c$ for $t=\log h/L\in[c,y]$. Thus the normalized lower and upper coefficients are $2e^\gamma\log(s-1)/s$ and $2e^\gamma/s$, respectively. For $s\le1$ in the upper estimate, sift instead to the square root of the available level and use the product estimate to express the result relative to the original cutoff. This gives the same upper coefficient. [Matomäki and Zuniga-Alterman, weighted sieve bounds](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C)

Prime harmonic summation now bounds the total signed $W$ count divided by $SN$ from below by $K+o(1)$, where
$$
 J=\log(y/c)+(1-\theta/y)\log((\theta-c)/(\theta-y)),\qquad
 K=\frac{2}{\theta}\left(\log(\theta/c-1)-J/\eta\right)
       \log\frac{0.08/0.92}{0.07/0.93}\log(0.08/0.07)>0.01022 .
$$
Here $J$ is the integral of $(1-t/y)\theta/[t(\theta-t)]$ on $[c,y]$, the first prime-factor logarithm integrates $dt/[t(1-t)]$ for $p$, and the second integrates $dt/t$ for $q$. Excluding $p=q$ has negligible mass.

It remains to lower bound the actual divisor weight on every positive squarefree summand. First work with $F_0$. At $n=p\ell$, the absolute divisor sum is at least $1-F_0(0.07)=0.4816$. The largest factor of $m$ has exponent greater than $1/4$ since it is one of at most three sharing log-exponent at least $0.92$. Discard the terms involving it in the divisor sum at $n+6$. For prime $m$, the resulting difference is again at least $0.4816$. For two factors in $m$, it is a second difference with steps at least $0.07,0.10$. Its value is at least $32(0.07)(0.10)=0.224$ by integration of $F_0''=32\,1_{(0,1/4)}$ on the positive half-line. For three factors in $m$, write $b_1,b_2$ for the two smaller exponents. Positivity of $W$ gives $b_1+b_2>(2-\eta)y>0.35$, and both are at least $0.10$. The three difference steps consequently dominate $0.07,0.10,0.175$ in increasing order. The third signed difference is increasing in each step. Indeed it is 32 times the integral of $\delta_{1/4}(s+t+w)$ over the box from zero to the three steps, by the third distributional derivative of $F_0$. At the minimal box it equals $16(0.095^2-0.025^2)=0.1344$. These inequalities persist with absolute divisor sum exceeding $0.13$ at $n+6$ and squared divisor sum exceeding $0.23$ at $n$ for a sufficiently close uniform smooth approximation. There are at most 16 subset terms.

Each resulting pair contributes more than $0.23(0.13)^2$ to $T_6$. Multiplication by $K$ gives the claimed lower bound. The gap between this bound and $17.8$ remains.

## Stronger unconditional bounds using the factor-class marginals

The normalized correlation $T_6/(SN)$ in fact has lower limit greater than **14.44**, for a sufficiently close choice of the fixed smooth profile. If the $(4,4)$ class is included, the corresponding lower limit is greater than **16.96**. The sufficient threshold of $17.8$ also applies when this class is included, by the same nonnegative composite majorization.

To prove these estimates one needs only lower bounds on mixed correlations. For each $j=2,3,4$ and each orientation,
$$
 \liminf_{X\to\infty}\frac{\sum_n H_j(n) A(n+6)}{SN}\ge b\,m_j(F).
$$
For details, partition $[\delta,1+o(1)]$ using fixed exponent bins (one may partition $[\delta,2]$). Keep only tuples where the $j$ factors occupy distinct increasing bins. For each choice, take the infimum of the squared divisor difference on the whole box as its nonnegative coefficient. The resulting sum of prime convolutions is a pointwise minorant of $H_j$. Each integer in a retained box occurs once because the bins are disjoint.

For a fixed box the convolution of the $j$ restricted prime indicators has Bombieri–Vinogradov distribution up to every fixed level below one half. Apply Motohashi's convolution theorem successively. Its divisor bound, character sum condition at logarithmically small conductors, and Bombieri–Vinogradov input for the prime indicator remain uniform under interval restrictions by differencing maximal partial sums. The constants in the induction depend on those input bounds and the fixed number of factors. The mixed progression calculation then applies exactly as for $P A$. For a modulus $h$ coprime to six the reduced-residue main term is the box count coprime to $h$, divided by $\phi(h)$. There are at most $O_\delta(1)$ primes exceeding $X^\delta$ dividing $h$ in the required range. Omitting integers having any such factor changes the full box count by $O_\delta(X^{1-\delta})$. Even after summing with $3^{\omega(h)}/\phi(h)$ this costs $o(N)$. For $(h,6)>1$ the progression is empty. The same divisor-weighted error estimate used for the prime indicator applies because the box convolution is bounded by one. Consequently the normalized mixed sum for each box is $b$ times its one-variable density, in either orientation. Taking a refining sequence of fixed partitions after the $X$ limit gives the claimed bound by continuity, with the coincident-coordinate diagonals of measure zero. [Motohashi, convolution theorem](https://www.jstage.jst.go.jp/article/pjab1945/52/6/52_6_273/_article) [Goldston, Graham, Pintz and Yıldırım, Lemma 2 and its discussion](https://arxiv.org/pdf/math/0609615)

Now write $i_U,i_V$ for the indicators of the two disjoint factor classes, so $U=A i_U$ and $V=A i_V$. Put $J=i_U+i_V/2$. Pointwise the indicator of an allowed pair in $T_6$ is at least $J(n)+J(n+6)-1$. This follows by checking the three endpoint classes $U,V,$ and the complement. Multiply by $A(n)A(n+6)\ge0$ and use the mixed lower bounds and the known integer mean to obtain
$$
 \liminf T_6/(SN)\ge b(2u+v-b).
$$
With the $(4,4)$ class included, take $J=i_U+i_V$ instead and obtain $b(2u+2v-b)$. At $F_0$ the $M=2000$ certificate bounds these last two expressions below by $14.4405624$ and $16.9634126$ respectively. The strict, rounded bounds in the first paragraph persist under a sufficiently close smooth approximation. These calculations use the fixed shift directly. Both lower bounds fall short of the sufficient threshold.

## A comparison preserving the mixed correlations

Under the one-variable measure assigning mass $(L/X)A(n)$ to each integer in the interval, the two parities of $\Omega(n)$ each have limiting mass $b/2$. Indeed the untwisted total has limit $b$ by the one-endpoint divisor calculation. In the Liouville-twisted sum, expansion of the square gives inner sums of $\lambda(m)$ up to scales $X/[d,e]\ge X^{1-2r}$, times the sign $\lambda([d,e])$. The prime number theorem for $\lambda$ with arbitrary fixed log saving absorbs the logarithmic sum of the absolute divisor coefficients against $1/[d,e]$.

Consider an abstract joint distribution of endpoint factor classes with mass equal to the product of their one-variable masses multiplied by $1-(-1)^{\Omega(n)+\Omega(n+6)}$. Equivalently double the mass of opposite-parity products and remove same-parity products. The equal total masses of the two parities ensure that all marginals against the full endpoint weight are preserved, with total joint mass $b^2$. The singular-series factor $S$ is already divided out. This comparison therefore obeys the mixed correlations used for the marginal lower bounds, including the mixed prime correlations.

Let $e,o$ be the one-variable masses of the allowed even and odd composite classes, respectively. In this comparison the normalized mass of the target is $4eo$ with or without the $(4,4)$ class, as that class has same parity at the two endpoints. Since the prime class alone has odd mass one, $e\le b/2$ and $o\le b/2-1$. Consequently
$$
 4eo\le b(b-2).
$$
The inequality is strict for our profile: squarefree integers with five prime factors having exponents in a small neighborhood of $1/5$ have positive one-variable weighted density by the same simplex calculation. The divisor sum for $F_0$ at that center equals $1-5(1-4/5)^2=0.8$, so it remains positive after smoothing. These integers use positive odd mass outside the allowed classes. The model explains precisely why even perfect one-variable factor densities and their stated mixed moments alone cannot establish the sufficient bound. A genuine fixed-shift estimate must distinguish the actual distribution from this opposite-parity comparison.

## A restriction on dilating three linear forms to realize the prescribed gap

One possible way to use a theorem that selects some successful pair among three forms is to ensure that every selectable pair can be multiplied by its own two positive rough integers to give difference six. For integer affine forms $L_i(t)=A_it+B_i$, with $A_i>0$, even allowing different multipliers on each edge cannot do this if all multipliers are odd.

Indeed an edge requires odd $d_i,d_j$ with $d_i A_i=d_j A_j$ and $d_iB_i-d_jB_j=\pm6$. On each connected component all slopes have a common 2-adic valuation $s$. Write $a_i=A_i/2^s$, and assign the residue $v_i=B_i a_i^{-1}\pmod4$. On an edge, $T=d_ia_i=d_ja_j$ is odd, so $T(v_i-v_j)\equiv2\pmod4$. Thus edges can only join classes $0,2$ or classes $1,3$. The graph is bipartite and cannot contain a triangle. This rules out obtaining a rough pair at gap six by covering all three possible outputs of the admissible-triplet $E_2$ theorem with such dilations. The theorem itself allows any pair among the three. [Goldston, Graham, Pintz and Yıldırım, Theorem 2](https://arxiv.org/pdf/math/0609615)
