# The three-factor correction for a shift of six

Let $P_6(X)$ count primes $p$ in $(X,2X]$ with $p+6$ prime. Write $N=X/(\log X)^2$ and $S=4\prod_{\ell>2}(1-(\ell-1)^{-2})$ over primes. The following is a paper argument. The final choice between a prime and a semiprime is open.

## An exact finite count from the two smallest factors

For $m>1$ with smallest prime divisor greater than $m^{1/4}$, let $K(m)$ count, **with multiplicity**, its prime factors at most $\sqrt m$. Let $T_\theta(m)$ count pairs of primes $a\le b$ for which $ab\mid m$, $b\le m/(ab)$ and $ab\le m^\theta$. For $1/2\le\theta\le2/3$, put
$$
 H_\theta(m)=1-K(m)+1_{m\text{ square}}+2T_\theta(m).
$$
Then $H_{2/3}(m)=1_{m\text{ prime}}$. For smaller $\theta$ the same equality holds except that an ordered triple $m=abc$, $a\le b\le c$, $ab>m^\theta$, gives $H_\theta=-2$. Indeed a prime has $K=0$. A semiprime has $K=1$ unless it is a square, when $K=2$. Every triple has $K=3$ because its two smallest factors have product exceeding $\sqrt m$. Its two smallest factors are the unique pair admitted by the divisibility and ordering tests, including in the case of equal factors, and $ab\le m^{2/3}$.

There is a simple reason the exponent $2/3$ occurs. Consider an additive test on lists of normalized logarithmic factor sizes that sums a common weight over visible divisor profiles of total size at most $\theta$. It may include the empty divisor. Below $2/3$ compare two copies of the prime profile $(1)$ and one copy of $(1/3,1/3,1/3)$ against three copies of $(1/3,2/3)$. Both sides have three empty divisors and three visible single factors of size $1/3$ when $1/2\le\theta<2/3$. The true prime counts differ by two. One may perturb the three equal sizes slightly, using the three distinct profiles formed by merging two sizes on the right, to retain the obstruction away from ties. This proves sharpness for exact recovery by such a linear test on continuous profiles. It puts no restriction on other uses of the actual integers. [Ford and Maynard on factorization regions and prime-producing sieves](https://arxiv.org/abs/2407.14368)

I checked the identity by explicit factorization of every $p+6$ with $p$ prime in each dyadic interval below and $P^-(p+6)>(p+6)^{7/25}$. The cutoff in this table is relative to the individual integer.

| $X$ | prime, semiprime, three-factor partners | sum of $H_{1/2}$ | sum of $H_{3/5}$ | sum of $H_{5/8}$ | sum of $H_{2/3}$ |
|---:|---:|---:|---:|---:|---:|
| $2^{16}$ | 1291, 1136, 67 | 1157 | 1183 | 1225 | 1291 |
| $2^{19}$ | 7538, 6686, 365 | 6808 | 6940 | 7172 | 7538 |
| $2^{21}$ | 24824, 22609, 1364 | 22096 | 22654 | 23428 | 24824 |

For large $X$, on shifted primes with $P^-(m)>X^d$, $1/4<d<1/3$, the total difference between the true count and the truncated count has limsup after dividing by $SN$ at most
$$
 8\int_{a\ge d,\ a\le b\le 1-a-b,\ a+b>\theta}
 \frac{da\,db}{ab(1-a-b)}.
$$
Here $a,b$ denote the first two normalized logarithmic sizes, not the primes themselves. Moving a boundary by $O(1/\log X)$ because of the dyadic interval has vanishing cost. The switched upper sieve giving the factor four for triples is detailed below. For $\theta=2/3-h$ the full ordered triangle before the $a\ge d$ restriction has area $3h^2/4$. For fixed $d<1/3$ this gives the upper bound $(162+o(1))h^2$ on the normalized count difference as $h\downarrow0$ after the large-$X$ limit.

## A lower bound with only two possible factorizations

Let $d_0=2/7$ and $e=289/1000$. My deduction from the published sieve estimates is
$$
 \liminf_{X\to\infty}\frac{1}{SN}
 \#\{X<p\le2X:\ p\text{ prime},\ P^-(p+6)>X^e,\ \Omega(p+6)\le2\}>0.010 .
$$
In particular, under the assumption of only finitely many prime pairs, every sufficiently large dyadic interval contains this order of magnitude of primes $p$ with $p+6$ equal to a product of two large primes. Repeated factors can be discarded at negligible cost.

**Initial count.** Start with shifted primes free of factors up to $X^{1/7}$. The well-factorable lower linear sieve at level $X^{4/7-o(1)}$ gives a limiting lower coefficient $(7/2)\log3$ in units $SN$. The dimension-one density is $1/(r-1)$ at a prime $r>3$ and zero at 2 and 3. Use $e^{-\gamma}f(s)/(1/7)$ at $s=4$, taking the level first with a fixed arbitrarily small exponent loss.

**Removal by least factor.** Apply Buchstab's identity from $1/7$ to $d_0$. At a least prime factor $r=X^t$ use the prefixed well-factorable upper linear sieve on the remaining factors, of level $X^{\vartheta(t)-t-o(1)}$, with
$$
 \vartheta(t)=\min((1+t)/2,(2-3t)/2).
$$
The total upper coefficient removed on any subinterval is at most the integral of $2/[t(\vartheta(t)-t)]$. In fact the upper sieve parameter is $(\vartheta(t)-t)/t$, in $[1,3]$ on this range, so $F(s)=2e^\gamma/s$. The prime harmonic measure contributes $dt/t$.

For the level check, subdivide the leading exponent into small fixed bins $[u,v]$, use the lower end $X^u$ as the cutoff in the upper sieve, and charge the upper end $X^v$ against the combined level. With fixed slack take the infimum of $\vartheta$ in the bin. If the prefix is $r$ and the remaining upper-sieve modulus is $d$, then $r$ is the largest prime in $rd$, $r^2$ is below the combined level in the interior, and $r$ times each partial product in the well-factorable support inequalities for $d$ is below the combined level. Thus the full modulus satisfies the support inequalities of Pascadi, Definition 5.1, with the specified leading prime. In the Rosser support the even-index cube inequalities after prefixing are the odd-index upper inequalities before prefixing. After Iwaniec's subdivision into prime boxes the one-prefix equidistribution estimate follows from Pascadi's Theorem 5.4 (equivalently apply Proposition 5.5 box by box as in the proof of Theorem 5.4). The residue $-6$ is fixed and coprime to the moduli. No pointwise equidistribution for an individual $r$ is used. The same sieve-with-prescribed-factors procedure is used by Lichtman around equations (6.9)–(6.14). First work below $2/7$ with slack and let the mesh and slack tend to zero. The final narrow strip to the endpoint costs $O(\text{strip width})SN+o(SN)$ by an upper sieve on $v,rv-6$ at a small fixed power of $X$, since $p+6=rv$ with $v$ free of all small factors. [Pascadi, §5.2](https://arxiv.org/html/2505.00653v2#S5.SS2) [Lichtman, §6](https://arxiv.org/pdf/2109.02851)

The remaining lower coefficient at $d_0$ is therefore
$$
 B_* = \tfrac72\log 3 -
 \int_{1/7}^{1/4}\frac{4\,dt}{t(1-t)}
 -\int_{1/4}^{2/7}\frac{2\,dt}{t(1-5t/2)}
 =\tfrac32\log3-2\log2>0.26162 .
$$

**Upper bound for unwanted factorizations.** At $d_0$ every survivor has at most three prime factors. In units of $X/\log X$ the ordinary density of ordered triples of primes $q_1\le q_2\le q_3$, all greater than $X^d$, is
$$
 S_3(d)=\frac13\int_d^{1-2d}\frac{\log((1-a-d)/d)}{a(1-a)}\,da .
$$
The analogous density for semiprimes with smaller factor of exponent in $[d,e]$ is $\int_d^e dt/[t(1-t)]$. These integrals follow by the prime number theorem on the last factor and partial summation on the other factors.

For either source restrict all prime factors to fixed exponent boxes and sieve the value $m-6$. The convolution of the interval-restricted prime indicators has Bombieri–Vinogradov distribution to every fixed level below $1/2$ by Motohashi's convolution theorem. In residue $6\bmod l$ the main term is the box count coprime to $l$ divided by $\phi(l)$. Sieve only at primes up to $X^{1/5}$, so every source integer here is coprime to all sieving moduli. Linear upper sieve with level $X^{1/2-\epsilon}$ gives the upper coefficient $2/(1/2-\epsilon)$, times $S$ times the source density. The sieving parameter is near $5/2$. Let $\epsilon$ tend to zero and refine the fixed boxes. Boxes touching boundary hyperplanes are covered from above and their total limiting volume tends to zero. Repeated factors cost $O(X^{1-d}+\sqrt X)$. Thus the upper coefficient is four, both for the triples at $d_0$ and for the semiprime slice from $d_0$ to $e$. [Motohashi's convolution theorem](https://www.jstage.jst.go.jp/article/pjab1945/52/6/52_6_273/_article) [Weighted sieves with switching](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C)

It follows that the requested prime-or-semiprime count has lower coefficient at least
$$
 B_*-4S_3(d_0)-4\log\left(\frac{e(1-d_0)}{d_0(1-e)}\right).
$$
I checked a strict lower bound of $0.01081$ for this expression using rational arithmetic. Use 1,024 equal subintervals and left endpoints for the decreasing integrand of $S_3(d_0)$. For $1\le x\le3$ bound $\log x$ using $2\sum_{j=0}^{17}y^{2j+1}/(2j+1)$ with $y=(x-1)/(x+1)$ and a positive tail at most $2y^{37}/[37(1-y^2)]$. Rounding each upper summand for $4S_3$ up to a multiple of $10^{-11}$ gives $4S_3\le0.18662596511$. The semiprime slice costs less than $0.0641800$.

As a check that does not use the improved prefix exponent, the classical $4/7$ lower sieve at $d=0.272$ gives $B(d)=(7/2)\log((4/7)/d-1)>0.33625$. The same triple upper estimate costs less than $0.313$. This already leaves a positive coefficient for a prime or two-prime partner with factors above $X^{0.272}$.

The one- and two-factor cases still share all the positive lower bounds in this section. The distribution estimates used here allow the main term to be accounted for by semiprimes. Infinitude at gap six requires a further estimate on those semiprimes or a direct positive lower bound on the prime contribution.

## A sufficient odd-factor proportion below one half

For the switched prime-product sequences we can sharpen the upper coefficient four to $24/7$. Indeed Lichtman's Proposition 5.5 applies to products of a fixed number of primes in short multiplicative boxes with each factor of size a fixed power. For the standard well-factorable upper weights, Corollary 2.7 and Proposition 5.5 give level $7/12-\epsilon$ on these switched sets, as the author explicitly uses at the end of §6. Use boxes of ratio $1+(\log X)^{-B}$ before summation. There are only logarithmically many to a fixed power, absorbed by taking the log saving sufficiently large. For each box use the product of its upper endpoints as the size variable of Proposition 5.5, so its exponents sum to one. Boundary boxes can be included in an upper cover and discarded in the density limit. The residue is now $6$ for the prime products and the sieving variable is still $X^{1/5}$, giving $s\to35/12<3$. The coefficient is $2/(7/12)=24/7$. [Lichtman, Proposition 5.5 and the application on pp. 33–34](https://arxiv.org/pdf/2109.02851)

This improves the rough prime-or-semiprime conclusion above to $e=0.291$, with lower coefficient $>0.013$. More importantly for gap six, fix $d=53/200=0.265$. Let $C_d$ count primes $p\in(X,2X]$ with $P^-(p+6)>X^d$. Let $O_d$ count the portion with $\Omega(p+6)$ odd, and $T_d$ the portion with exactly three factors. For all sufficiently large $X$,
$$
 O_d=P_6(X)+T_d.
$$
The sieve calculations give
$$
 \liminf C_d/(SN)\ \ge B_d>0.74529,\qquad
 \limsup T_d/(SN)\le (24/7)S_3(d)<0.33449,
$$
where $B_d=(7/2)\log3-4\log2-2\log([d/(1-5d/2)]/(2/3))$. At 2,048 equal panels the rational upper sum described above bounds $(24/7)S_3(d)$ by $0.33448664724$, and the same logarithm bounds give $B_d>0.74529544053$.

Consequently if at least $45\%$ of the members of $C_d$ have odd shift factor count for arbitrarily large $X$, then $P_6(X)/(SN)$ has a strictly positive limsup. Finitely many gap-six prime pairs would force $\limsup O_d/C_d<0.449$. The same estimates would also force a positive bias of the Liouville sign on these actual shifted primes, with $\liminf \sum_{p\in C_d}\lambda(p+6)/(SN)>0.0763$, where the summation uses the defining set for $C_d$. Here the sieve covers the three-factor possibility even if all such triples happen to have prime predecessor six below.

The finite counts for the one-, two- and three-factor cases at $X=2^{16},2^{19},2^{21}$ were respectively $(1291,1318,146)$, $(7538,7439,732)$ and $(24824,24532,2339)$. The last gives $27163/51695$ odd, about $52.54\%$. These checks used the fixed cutoff $X^{53/200}$ and integer-power comparisons. The lower bound on the odd proportion for unbounded scales is unproved.
