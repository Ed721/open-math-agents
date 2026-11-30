# A four-shift inequality for a prime pair six apart

Let $X_i=1_{\mathbb P}(n+6i)$ for $i=0,1,2,3$, and $D=\{(0,2),(0,3),(1,3)\}$. These are the index pairs whose distances are 12 or 18. Pointwise,

$$\sum_i X_i-1-\sum_{(i,j)\in D}X_iX_j\ \le\ 1_{\exists i<3:\,X_iX_{i+1}=1}.$$

Indeed a selection containing no neighbors has at most two elements and a selection of two nonneighbors incurs one subtraction. Among three selected vertices there is at least one nonneighbor pair. All four incur three subtractions. Thus a strictly positive weighted mean of the left side on arbitrarily distant intervals would prove the target. This tests a singleton lower estimate together with upper estimates for three other pairs.

## An exact polynomial test

On $\Delta_4=\{t_i\ge0,\ \sum t_i\le1\}$ use the polynomial

$$F=5-12(t_0+t_3)-3(t_1+t_2)+9(t_0^2+t_3^2)+5(t_0t_1+t_2t_3)+12t_0t_3,$$

extended by zero on the rest of the unit cube. Write $I=\int F^2$ and $J_S=\int (\int F\,dt_S)^2\,dt_{S^c}$. Direct integration gives

$$I=403/6720,\qquad A=\sum_i J_{\{i\}}=9539/90720,\qquad B=\sum_{(i,j)\in D}J_{\{i,j\}}=2071/75600.$$

Take $\rho=7/10$. If an actual probability weight on translates with $X<n\le2X$ gives, along unbounded $X$, the estimates

$$\mathbb E\sum_iX_i\ \ge\ \rho A/I-o(1),\qquad \mathbb E\sum_{(i,j)\in D}X_iX_j\ \le\ \rho^2 B/I+o(1),$$

then its probability of seeing a prime pair six apart is at least $4763/1360125-o(1)$. The first target is about 1.227332 and the second about 0.223830. I verified the integrals by exact rational monomial inner products and separately by repeatedly integrating the polynomial up to the remaining simplex boundary. All 16 binary configurations satisfy the displayed pointwise inequality.

These integrals suggest a multidimensional divisor-square weight. The corresponding test function on logarithmic divisors is the integral of $F(s/\rho)$ over $s_i\ge t_i$ with $F$ extended by zero off its simplex. Its support has $\sum_i t_i\le0.7$ in units of $\log X$. Squaring allows divisor products as large as $X^{1.4}$. Neither a singleton estimate nor the three pair estimates at that support has been proved here. In particular the ordinary Maynard formulas do not establish the displayed arithmetic inequalities. As a benchmark, on two coordinates the optimal single-prime integral ratio is $M_2=1.38593\ldots$, and $0.7M_2<1$. The three nonneighbor estimates make the four-coordinate numerical test strictly stronger at the same radius. [Polymath, Corollary 36](https://link.springer.com/article/10.1186/s40687-014-0012-7)

## Compatibility of the smaller-support moments with empty gap six

For a fixed admissible tuple of distinct shifts $H$, join vertices at distance six. Each component is a path on at most four vertices. Five consecutive shifts in steps of six would hit all residues modulo five. In particular at least half the vertices may be occupied without an edge. Knowledge of how many primes a translate contains gives no direct implication that a particular distance six occurs when the guaranteed number is at most half. The unconditional DHL[50,2] theorem guarantees two primes somewhere in the tuple. The recent bound of 240 also leaves the realized distance unspecified. [Polymath, Theorem 16](https://link.springer.com/article/10.1186/s40687-014-0012-7) [Stadlmann, Bounded gaps between primes](https://arxiv.org/abs/2608.31126)

One can test even the hypothetical full family of product moment formulas away from six. For a nonzero square-integrable $F$ supported on the unit simplex in $k$ coordinates, prescribe $m_S=\rho^{|S|}J_S(F)/I(F)$ for all sets $S$ of shifts without a distance six. There exists a random subset with all these inclusion probabilities and with no distance six whenever $0\le\rho\le 3/(4\log 4)$. In particular the ordinary simplex at half the logarithmic scale admits such a model for every $F$. This is a statement about the integral data. Its construction does not alter any actual prime or assert these moment asymptotics for primes.

To prove the assertion, let $P_i$ average the $i$th coordinate over $[0,1]$ and let $P_S=\prod_{i\in S}P_i$. The operators are commuting orthogonal projections and $J_S=\langle F,P_SF\rangle$. Assign zero moment to sets containing an edge. Within a component $C$, Möbius inversion gives the operator for selecting exactly an independent subset $U$ as

$$\rho^{|U|}P_U\left(1-\rho\sum_{i\in R}P_i+\rho^2\sum_{\substack{i<j\in R\\ |h_i-h_j|\ne6}}P_iP_j\right),\qquad R=C\setminus (U\cup N(U)).$$

Here $N(U)$ denotes vertices adjacent to $U$ and $1$ is the identity operator. There are no higher terms because $C$ has independence number at most two. This operator is positive after compression to the component simplex. Indeed in the quadratic form replace $F$ by $P_UF$ inside the parentheses. As a function of the remaining coordinates this still vanishes when their sum exceeds one. Fix the coordinates outside $R$ and apply the simplex bound $\sum_{i\in R}J_i\le (4\log(4)/3)I$ on each slice; smaller simplices only decrease the factor. This follows from Polymath's $M_j\le j\log(j)/(j-1)$ for $2\le j\le4$ and the single-coordinate Cauchy–Schwarz inequality. Each pair term is nonnegative. [Polymath, Corollary 37](https://link.springer.com/article/10.1186/s40687-014-0012-7)

The global exact-selection operator factors over components. Compressing to the product of component simplices gives the tensor product of the positive compressed operators. The global simplex lies inside that product. The quadratic forms of all these operators, divided by $I(F)$, are therefore nonnegative, sum to one, and recover the prescribed moments by inversion. Auxiliary shifts and moments of arbitrary order away from six cannot repair the ordinary small-support test using those formulas alone.

## Finite arithmetic check

I also evaluated the divisor-square weight itself on every $X<n\le2X$ with $n\equiv1,11\pmod{30}$, the two classes where all four shifts avoid two, three and five. For each tuple of squarefree divisors $d_i\mid n+6i$ with $\prod d_i\le X^{0.7}$, put $x_i=\log d_i/(0.7\log X)$ and $h=1-\sum x_i$. The amplitude is the sum over those tuples of

$$\left(\prod_i\mu(d_i)\right) h^4\left(F(x)+\frac h5\sum_i\partial_i F(x)+\frac{58h^2}{30}\right).$$

This is the integrated polynomial specified above, up to a constant common to all translates. I squared the amplitude and normalized by the sum of the weights. At $X=10^5$ the mean score was $0.165183$ and the mass of translates with a gap-six pair was $0.354607$. At $X=10^6$ they were $0.123919$ and $0.324645$. At both scales the mean for the three nonneighbor pairs exceeded the separate benchmark $0.223830$; the larger first moment kept the combined score positive. These finite checks make the combined score a better experimental target than insisting on the two separate estimates. Its sign for arbitrarily large $X$ is unproved.

## Three shifts and a bound for the competing gap

For three shifts write $P_i=1_{\mathbb P}(n+6i)$, $i=0,1,2$. Their score has the exact form $P_0+P_1+P_2-1-P_0P_2=P_1-(1-P_0)(1-P_2)$. On the unit three-dimensional simplex the linear polynomial $F=2-2(t_0+t_2)-t_1$ gives $I=7/60$, $\sum J_i=67/360$, $J_{02}=11/420$. At $\rho=7/10$ its formal mean score is $1/150$. This uses just one competing pair, at distance 12. These integrals do not give the arithmetic estimates. Its cumulative divisor kernel on the face $t_0=t_2=0$ is proportional to $(1-z)^3/6-(1-z)^4/24$ for $z=t_1/\rho\in[0,1]$.

There is a different choice of boundary value for which the competing contribution from composite centers admits an unconditional upper estimate. Put $L=\log X$, $r=\mathrm{rad}(m)$, $u=\log r/L$, and $g_v(m)=\sum_{d\mid m}\mu(d)(v-\log d/L)_+$. For $m>1$ one has

$$g_{u-v}(m)=\mu(r)\big(g_v(m)-\Lambda(r)/L\big).$$

Complement the divisors of $r$ and use $x_+-(-x)_+=x$ and $\sum_{d\mid r}\mu(d)\log d=-\Lambda(r)$. Fix $0<s<1/8$ and a smooth probability density $\psi$ on positive cutoffs supported in $(s/2,3s/2)$ with mean $s$. Write $\sigma=\sup\operatorname{supp}\psi$ and $f(t)=\int(v-t)_+\psi(v)dv$. Define $g(m)=\int g_v(m)\psi(v)dv$, $G(m)=\int g_{u-v}(m)\psi(v)dv$. On integers with at least two distinct prime factors, $G^2=g^2$ exactly. On prime $m\in(X,2X+12]$, $g(m)=s$ and $G(m)=\log(m)/L-s$. The radical in the long cutoff accounts for repeated prime factors.

Use the ordinary primorial $W$ and an admissible class $b$ from Polymath's Theorem 19 for the three shifts. Write $B=(\phi(W)/W)L$, $Y=X/(WB^3)$, and let every sum below run over $X<n\le2X$, $n\equiv b\pmod W$. Then

$$\limsup_{X\to\infty}\frac{1}{Y}\sum_{P_0=P_2=1,\ P_1=0}G(n+6)^2\ \le\ \frac{s}{1/4-\sigma}.$$

To prove the bound, the $O(\sqrt X\log X)$ proper prime powers in the middle cost $o(Y)$ since $G$ is bounded on prime powers. At the other composite centers replace $G^2$ by $g^2$ and enlarge the sum to all prime outer pairs. Keep the first prime and majorize the second by $\lambda_H(n+12)^2$ where $H(0)=1$, $\lambda_H(m)=\sum_{d\mid m}\mu(d)H(\log d/L)$, and $H$ is smooth of support length $a<1/4-\sigma$. On a prime in this interval $\lambda_H=1$. Bombieri–Vinogradov in Polymath's Theorem 19 gives the upper bound $(\int |f'|^2\int |H'|^2+o(1))Y$, using $2(a+\sigma)<1/2$ and $1_{\mathbb P}(n)\le\vartheta(n)/L$. Here $|f'|\le1$ and $\int |f'|=s$. Smooth choices of $H$ approaching the linear cutoff give energies arbitrarily close to $1/a$. Let $a$ increase to $1/4-\sigma$. [Polymath, Theorem 19](https://link.springer.com/article/10.1186/s40687-014-0012-7)

In particular suppose a divisor amplitude $V(n)$ equals $G(n+6)$ whenever both outer numbers are prime. This boundary value can be imposed on any starting divisor amplitude $V_0$ by adding $(G(m)-A_0(m))H_0(n)H_2(n+12)$, where $A_0(m)$ is its value on that face and the two outer sieve factors equal one at primes. A single remaining lower bound would suffice:

$$\limsup_{X\to\infty}Y^{-1}\sum (P_0+P_1+P_2-1)V(n)^2 > s/(1/4-\sigma).$$

Indeed, if the target had finitely many solutions, all sufficiently large translates with the two outer primes would have composite centers. The proved upper bound and the three-shift pointwise inequality would contradict this display. This removes the need for a new estimate for a pair of primes twelve apart from the criterion. The linear polynomial and the reflected boundary are different weights; its $1/150$ margin cannot be transferred to the corrected weight without a fresh estimate.

For a factorized test $V=H_0(n)H_2(n+12)G(m)$, reflection behaves rigidly under the same finiteness hypothesis. Replacing $G$ by $g$ preserves the one-prime surplus in the last display up to $o(Y)$ for fixed bounded divisor coefficients. The weights agree after squaring on all centers with two distinct prime factors. At a prime center both outer numbers are composite, so the multiplier $P_0+P_1+P_2-1$ vanishes. Proper prime powers cost $X^{1/2+o(1)}$. For ordinary short outer Selberg factors with profile support lengths $a_0,a_2$, each equal to one at primes, put $I_i=\int |H_i'|^2$ for their profiles and $I_f=\int |f'|^2$. When all three prime sums and the ordinary mass are in the range of Theorems 19–20, their combined main coefficient for the short test is

$$I_0 I_2\left[s^2-I_f(1-I_0^{-1}-I_2^{-1})\right].$$

For example if the sum of each pair of support lengths among $a_0,a_2,\sigma$ is below $1/4$, the coefficient is negative by $1/I_i\le a_i$ and $s^2\le\sigma I_f$. Thus reflecting only this separable test cannot supply the remaining lower bound. For a sum $U+V_1G$ with short middle terms in $U$, the mixed term on centers with two distinct prime factors instead carries the sign $\mu(\mathrm{rad}(m))$ in $2UV_1g(m)$.

As an independent check I evaluated the unsmoothed reflection at $s=0.06$ for every center $n+6$ with $10^5<n\le2\cdot10^5$. The maximum discrepancy was below $8\cdot10^{-16}$. Among 1,853 translates with two outer primes, 335 had prime center and the remaining 1,518 had centers with at least two distinct prime factors.
