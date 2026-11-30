# A cyclotomic condition on the shift of a prime

Put $L=\log X$, $U=1+\log\log X$, and fix $B>0$. Let $\ell\ge7$ be a prime with $U\le\ell\le L^B$. Write $H_\ell(X)$ for the number of primes $X<p\le2X$ for which $p+6\equiv1\pmod\ell$ and $\Phi_\ell$ has a root modulo $p+6$. Write $P_{6,\ell}(X)$ for the number among them with $p+6$ prime. My paper deduction is the uniform estimate
$$
 0\le H_\ell(X)-P_{6,\ell}(X)
 \ll_B \frac{XU}{\ell^2L^2}.
$$
Thus a lower bound $H_\ell(X)\ge cX/(\ell L^2)$ on any sequence with $X\to\infty$ and $\ell/U\to\infty$ would imply infinitely many gap-six prime pairs. It would even suffice for the ratio of $H_\ell$ to $XU/(\ell^2L^2)$ to be unbounded. Neither lower bound is established here. The modulus can grow as slowly as $(\log\log X)^{1+\epsilon}$, choosing a prime within a factor of two.

## Upper bound for composites

For $m\equiv1\pmod\ell$, the root condition holds exactly when every prime factor of $m$ is $1\pmod\ell$. Indeed $\ell$ is invertible modulo $m$. In each residue field the roots of $\Phi_\ell$ have exact multiplicative order $\ell$, and each is a simple root that lifts to every prime power. Apply the Chinese remainder theorem.

Write $m=ar$, with $r$ its largest prime factor and $a>1$. All primes of $a$ are $1\pmod\ell$. For a prime $q>3$ put $h(q)=(q-1)/(q-2)$ and extend to $h(a)$ by a product over the distinct prime divisors greater than three. Brun–Titchmarsh and partial summation give, uniformly for $y\le3X$,
$$
 \sum_{q\le y,\ q\equiv1\ (\ell)}\frac1q\ll U/\ell
$$
where the sum runs over primes. Start at $2\ell$, bounding the lower interval trivially, and integrate $1/[t\log(t/\ell)]$. Consequently, when $y\ge\ell$ and $s=1-1/\log y$, the sum of $h(a)a^{-s}$ over $a>1$ supported on those primes is at most $\exp(CU/\ell)-1\ll U/\ell$. Indeed $q^{1/\log y}\le e$ on this support, the local prime-power series converge and the subtraction of one removes $a=1$. [Brun–Titchmarsh in Ramaré's explicit estimates, Chapter 16](https://ramare-olivier.github.io/TME-EMT/Latex/booklet.pdf)

The number of $m\le3X$ supported entirely on primes $q\equiv1\pmod\ell$ with $q\le\ell^2$ is $\ll X\exp[-L/(2\log\ell)+CU/\ell]$ by the same Euler product and Rankin's bound, now including $a=1$. This is negligible uniformly for $\ell\le L^B$. Hence take $r>\ell^2$. Also $r<X$ for sufficiently large $X$ since $a\ge\ell+1$.

Partition $r$ into $X^{1/(j+1)}<r\le y=X^{1/j}$, $j\ge1$. Only use $a$ for which the band contains a possible $r$ and $m\le3X$. Write $r=1+\ell t$. The upper-bound sieve for the two linear forms $1+\ell t$ and $a-6+a\ell t$ on $1\le t\le T=3X/(a\ell)$ gives
$$
 \#\{r\text{ in this band}:r,ar-6\text{ prime}\}
 \ll \frac{X(j+1)^2}{a\ell L^2}h(a).
$$
Here $3X/a$ exceeds both $\ell^2$ and $X^{1/(j+1)}$, so $\log T\ge L/[2(j+1)]$. Outside primes dividing $6a\ell$ there are exactly two excluded classes. At $q\mid a$ the singular-series multiplier is $h(q)$, and the factor for the one omitted prime $\ell$ is bounded absolutely. One explicit derivation sieves at primes up to $T^{1/20}$ with a dimension-two upper sieve of level $T^{1/2}$, counting each squarefree modulus with remainder at most $2^{\omega(k)}$. A possible prime value of the first form below the sifting threshold costs $O(T^{1/20}+1)$, absorbed into $T/\log^2(2T)$, and the second prime value in the dyad exceeds the threshold. All dimension bounds are uniform since dropping local classes only lowers the sieve dimension bounds. The main term is bounded by the stated Euler product via Mertens' theorem.

Since $a>X/y$, its indicator costs at most $e^{-(j-1)}a^{1/\log y}$. Summing the preceding bound over $a$ now costs at most
$$
 \frac{X}{\ell L^2}(j+1)^2e^{-(j-1)}
 \bigl(\exp(CU/\ell)-1\bigr).
$$
The sum over $j$ converges. The argument permits repeated prime factors.

## A lower bound for the truncated root condition

Put $z=X^{1/5}$. Let $H_\ell^{\le z}$ retain the conditions that $p$ is prime and $p+6\equiv1\pmod\ell$, but require only that every prime factor of $p+6$ up to $z$ is $1\pmod\ell$. Uniformly for the same moduli there are $\gg_B X/(\ell L^2)$ such primes. Indeed even the subset with *no* prime factor up to $z$ has this lower bound. Apply the dimension-one lower linear sieve to primes $p\equiv-5\pmod\ell$ at level $X^{1/2-\epsilon}$, for fixed $0<\epsilon<1/10$. Bombieri–Vinogradov controls the sum over the combined moduli $\ell k$ at this level with arbitrarily many logarithms saved. The factor $\ell\le L^B$ can be absorbed in that saving. Moduli $k$ are coprime to $6\ell$. For primes $q>3$ distinct from $\ell$, the sieving density is $1/(q-1)$. The sieve parameter exceeds two and the product of the surviving densities is comparable to $1/L$, uniformly. The initial progression has asymptotic size $X/[(\ell-1)L]$ by Siegel–Walfisz. [Linear sieve and the distribution of primes, Koukoulopoulos, Chapters 18 and following](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

There is a specific obstruction to extending this lower bound. Because $p+6\equiv1\pmod\ell$, a survivor of the truncated test which fails the full test must have at least two prime factors above $z$ outside the class $1$, counted with multiplicity. When there are exactly two their residues are inverses. Bounding that population below the available lower bound is still open here.

## A second check independent of the sieve

For $m>1$ let $g(m)=\gcd_{r\mid m,\ r\text{ prime}}(r-1)$. Prime $m$ has $g(m)=m-1$. For every $X\ge2$,
$$
 \sum_{X<m\le2X,\ m\ {\rm composite}}\frac{g(m)}{m-1}\ll (\log(2X))^2.
$$
In fact a composite $m=rk$ with $r$ any prime factor and $k>1$ has $g(m)\mid\gcd(r-1,k-1)$. Bound the sum by counting *all* ordered integer factorizations $r,k\ge2$. For fixed $k\le X$ put $R=X/k$. Expand $\gcd(r-1,k-1)=\sum_{d\mid r-1,\ d\mid k-1}\varphi(d)$. A contributing $d\le2R$ admits at most $3R/d$ choices of $r\in(R,2R]$. The sum before division by $m-1$ is thus $O(R\tau(k-1))$. Finally $\sum_{k\le X}\tau(k-1)/k\ll\log^2(2X)$ by writing divisors as a double sum. This total also bounds the error on *any* subset of the dyad. The identity $g(m)=\sum_{d\mid g(m)}\varphi(d)$ relates this weight to root existence for the various cyclotomic polynomials $\Phi_d$.

For $X=2^{21}$ direct prime factorization gave the following counts. Within the dyad 140,336 primes $p$ had 24,824 prime partners $p+6$. The sum of $g(p+6)/(p+5)$ over its composite partners was approximately $0.17259$.

| $\ell$ | $p+6\equiv1\pmod\ell$ | pass with $p+6$ composite | pass with $p+6$ prime |
|---:|---:|---:|---:|
| 7 | 23,401 | 1,205 | 4,912 |
| 11 | 14,052 | 427 | 2,762 |
| 17 | 8,787 | 109 | 1,632 |
| 31 | 4,644 | 17 | 863 |
| 101 | 1,405 | 2 | 249 |
| 127 | 1,103 | 0 | 179 |

Directly testing the truncated condition at $\ell=101$ classified the surviving shifts by their number of factors outside $1\pmod {101}$, with multiplicity. Each factor in this list is larger than $X^{1/5}$. At $X=2^{16},2^{19},2^{21},2^{23}$ the counts for zero, two, three and four factors were respectively $(14,15,5,1)$, $(65,93,26,0)$, $(251,360,75,3)$ and $(829,1101,289,10)$. Each two-factor case satisfied the inverse-residue identity.

## Comparison for the integers before imposing the prime predecessor

For the unrestricted integers $X<m\le2X$ passing the same full test, the prime count is asymptotic to $X/[(\ell-1)L]$ by Siegel–Walfisz. The composite count is
$$
 \asymp_B \frac{XU}{\ell^2 L}\qquad (U\le\ell\le L^B).
$$
For the upper bound, repeat the largest-prime argument using Brun–Titchmarsh for the single condition $r$ prime in $1\pmod\ell$. The fixed-$a$ bound becomes $O(X(j+1)/(a\ell L))$ for the bands used above, and the same Euler product and convergent sum apply. For the lower bound take $m=qr$ with $\exp(\sqrt L)\le q\le X^{1/3}$, and $X/q<r\le2X/q$, both primes in $1\pmod\ell$. These factorizations are counted once. Siegel–Walfisz on $r$ gives $\gg X/[q(\ell-1)L]$ choices uniformly. On the range for $q$ we have $\ell\le(\log q)^{2B}$. Partial summation of Siegel–Walfisz gives a reciprocal prime sum $(\tfrac12\log L+O(1))/(\ell-1)$ there, taking the error saving sufficiently large depending on $B$. Thus before imposing $m-6$ prime, the relative size $U/\ell$ of the composite contribution has the correct order.

A related theorem of Harman and Matomäki proves a lower bound for shifted primes in semigroups generated by a set of primes of density sufficiently close to one. The generating primes here have density $1/(\ell-1)$. Their large-prime-factor theorem for smaller positive densities also allows the shifted element to have a nontrivial cofactor. [Harman and Matomäki, Theorems 1.2 and 1.3](https://doi.org/10.7169/FACM/1229624649)

Finally the global weight gives a divergence criterion without requiring a density conjecture. Since $g(m)\le\sqrt m-1$ for composite $m$, squaring $g(m)/(m-1)$ adds a factor at most $1/(\sqrt m+1)$. The composite contribution to the sum of squared weights over *all* $m>X$ is therefore $O(X^{-1/2}\log^2(2X))$ by summing the dyadic estimate. Thus $\sum_p[g(p+6)/(p+5)]^2$ diverges if and only if there are infinitely many gap-six prime pairs. Growth of this series has not been established.

## A full root condition with a power cutoff for the third cyclotomic polynomial

There are absolute constants $c,C,\delta_0>0$ with the following property. For each fixed $0<\delta<\delta_0$, let $A_\delta(X)$ count primes $X<p\le2X$ for which every prime divisor of $p+6$ exceeds $X^\delta$ and is $1\pmod3$. Then
$$
 c\,\delta^{-1/2}\ \le\ \liminf_{X\to\infty}\frac{A_\delta(X)L^2}{X}
 \ \le\ \limsup_{X\to\infty}\frac{A_\delta(X)L^2}{X}\ \le\ C\,\delta^{-1/2}.
$$
In particular $t^2+t+1$ has a root modulo every counted shift. The constants are uniform with the large-$X$ limit taken first for each fixed $\delta$. This is a paper deduction from the half-dimensional and vector sieve estimates. [The beta sieve and vector inequality, §§3.2–3.3](https://arxiv.org/html/2501.16723v1#S3.SS2) [Iwaniec, The half dimensional sieve](https://doi.org/10.4064/aa-29-1-69-95)

Restrict the initial primes to $p\equiv1\pmod3$, so $m=p+6\equiv1\pmod3$. Write minus for primes $2\pmod3$ above 2 and plus for those $1\pmod3$. The prime 2 never divides the shift. Each family has sieve density $1/(r-1)$ at its primes, and Mertens' theorem in progressions gives $V_\pm(z)\asymp(\log z)^{-1/2}$ and the half-dimensional sieve hypotheses. Fix small $0<\eta<1/20$. First sift the minus family to $z_-=X^{1/2-\eta}$ with level $D_-=X^{1/2-\eta/2}$ and the plus family to $z_+=X^\delta$ with level $D_+=X^{\eta/4}$. Take $\delta<\eta/4$. The product level is $X^{1/2-\eta/4}$. The combined progression modulus includes the fixed factor three. Bombieri–Vinogradov controls the sum of remainders with arbitrary logarithmic saving. Since the two prime families are disjoint, every product of two sieve moduli has a unique decomposition across the families.

Write $s_\pm=\log D_\pm/\log z_\pm$. The half-dimensional functions have $F(s_-)=O(1)$ and $f(s_-)\gg\sqrt\eta$, with absolute constants for small $\eta$. Indeed $s_-=1+\eta/(1-2\eta)$, the lower sifting limit is one, and just above one the differential equation for $s^{1/2}f(s)$ has derivative $F(s-1)/(2\sqrt s)$ with $F(t)=A/\sqrt t$ for small $t>0$. Choose $\delta_0$ sufficiently small in terms of $\eta$ to make $F(s_+)-f(s_+)$ less than a small absolute constant times $\sqrt\eta$ for all $\delta<\delta_0$. Both functions tend to one.

In detail, let $U_i,L_i$ denote the pointwise upper and lower sieve divisor sums for each family, and $I_i$ the exact indicator. The elementary vector bound is $I_-I_+\ge L_- U_+-U_-(U_+-L_+)$. Under the multiplicative density model the variables on the two families are independent, and $\mathbb E U_+\ge V_+(z_+)$. The beta-sieve estimates for the other three expectations therefore give a lower bound of order $\sqrt\eta V_-(z_-)V_+(z_+)$ after taking $X$ sufficiently large. With the initial prime count this is at least $c_1\sqrt{\eta/\delta}\,X/L^2$, with absolute $c_1>0$. The errors tend to zero for fixed parameters.

It remains to remove survivors having a minus prime above $z_-$. Their minus factors occur an even number of times, counted with multiplicity. Four such factors exceed $3X$, so there are exactly two, $q\le r$. Write $m=aqr$ where $a\le3X^{2\eta}$ is composed entirely of plus primes above $X^\delta$. For fixed $a,q$, the usual two-form upper sieve on $r,aqr-6$ bounds the count by $O(Xh(a)/(aq L^2))$. Here $q\le\sqrt{3X}$ and $q>X^{1/2-\eta}$, the logarithm of the available range for $r$ is comparable with $L$, and $h(q)$ is bounded. The sum of $1/q$ over this band is $O(\eta)$ in the limit by Mertens' theorem. For the other factor,
$$
 \sum_a\frac{h(a)}a
 \le\prod_{X^\delta<t\le3X^{2\eta},\ t\equiv1\ (3)}
 \left(1+\frac{h(t)}{t-1}\right)
 \ll\sqrt{\eta/\delta},
$$
where the product is over primes. This uses Mertens in the fixed progression and has an absolute limiting constant. The removal costs at most $C_1\eta\sqrt{\eta/\delta}\,X/L^2$ in the limit. First choose $\eta$ small enough that $C_1\eta<c_1/2$, then choose $\delta_0$. This proves the lower bound. For the upper bound, sift the minus primes only to $X^{1/8}$ and plus primes to $X^\delta$ using two upper weights of levels $X^{1/5}$ each. Both upper functions are bounded, and their density products give the stated result.

This lower bound can be supplied by shifts having many prime factors. In fact for each fixed integer $K\ge1$ the part with $\Omega(m)\le K$ has limsup in units $X/L^2$ at most $O_K((1+\log(1/\delta))^{K-1})$. To see this, write $m=ar$ with $r$ its largest prime, so $r>X^{1/K}$ and $a$ has at most $K-1$ prime factors. Sieve $r,ar-6$ as above for each $a$ (also allowing $a=1$). The sum of reciprocals of allowed $a$ is bounded by the stated power using Mertens over $X^\delta<q\le3X$. The singular factor $h(a)$ is bounded in terms of $K$. Thus, for sufficiently small fixed $\delta$ depending on $K$, the full splitting and roughness conditions are achieved with more than $K$ prime factors for $\gg_\delta X/L^2$ actual shifts. This also quantifies why the positive result leaves a further lower-tail question when seeking prime partners.

At $X=2^{21}$ I checked the two-stage removal with $\eta=1/20$. For $\delta=1/8,1/5,1/4$ the rejected counts with exactly two large minus factors were 1494, 1486 and 1486. In the $\delta=1/5$ run the fully split counts with one, two, three and four factors were 12415, 8169, 1221 and 40. These finite examples test the factorization and counting steps, independent of the small-$\delta$ asymptotic.
