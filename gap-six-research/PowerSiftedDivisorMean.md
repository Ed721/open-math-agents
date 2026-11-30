# The size of the distinguished prime factor of a shifted prime

Write $m=p+6$, where $X<p\le2X$ is a prime congruent to $2$ modulo three. Let $L=\log X$, let $\chi$ be the nonprincipal character modulo three, and let $D(m)$ be its signed divisor sum with weight $1-2\log j/\log m$ on divisors $j<\sqrt m$. This sum is nonnegative. When it is positive there is a unique prime $R$ with $\chi(R)=-1$ occurring to odd exponent in $m$. Write $\mathcal R_z$ for the indicated primes $p$ with no prime divisor of $p+6$ up to $z$. [Divisor identity and earlier estimates](SignedDivisorMoment.md)

I obtain the following paper deductions using Theorem 2.1 of Assing, Blomer and Li with Dirichlet GRH. The latter now has independent Lean verification. The deductions below have been checked algebraically and have not undergone formal verification. [Assing, Blomer and Li, pp. 3–4](https://arxiv.org/pdf/2005.13915#page=3) · [Waterloo verification of Dirichlet GRH](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)

For some absolute $\eta>0$, whenever $z\to\infty$ and $\log z=o(L)$,
$$
 \frac{\sum_{p\in\mathcal R_z}D(m)}{|\mathcal R_z|}\longrightarrow1,\qquad
 \frac{\sum_{p\in\mathcal R_z,\ D(m)>0,\ X^a<R\le X^b}D(m)}
 {\sum_{p\in\mathcal R_z}D(m)}\longrightarrow b-a
 \quad(0<a<b<\eta/4).
$$
The first approximation remains accurate to $O(E_{\eta/(16d)})+o_X(1)$ at $z=X^d$, for sufficiently small fixed $d>0$, where $E_v=\exp[-c v\log(2+v)]$ with an absolute positive $c$. The relative error in the second approximation has the same form with $\theta=(\eta-b)/3$ replacing $\eta$, provided $d<a$. In particular for suitable fixed $d,a,b$ there are $\gg_{d,a,b}X/L^2$ primes in this latter family with $m$ squarefree and all its prime divisors other than $R$ congruent to one modulo three. Every such $m$ is composite because $R\le X^b$.

## Uniform progression sums

Put $P_0=\tfrac12\int_X^{2X}dt/\log t$ and $P_{-1}=\tfrac12\int_X^{2X}dt/[\log t\log(t+6)]$. For $q>3$ prime put $u=\chi(q)q^{-s}$ and set
$$
 K_q(s)=\frac{q(q-1)+u}{(q-1)(q-u)},\qquad
 g_q(s)=\frac{q+(q-1)u}{q(q-1)+u},\qquad
 K(s)=\prod_{q>3}K_q(s).
$$
Write $K=K(0)$, $g_q=g_q(0)$. For squarefree $h\le X^\eta$ with $(h,6)=1$,
$$
 \sum_{h\mid m}D(m)=P_0 T_h(0)+2P_{-1}T'_h(0)+O(X^{1-5\eta}),\qquad
 T_h(s)=K(s)\prod_{q\mid h}g_q(s).
$$
Here and below sums over $m$ retain the original primality and progression conditions on $p$. The Euler series is $\sum_{(j,6)=1}\chi(j)j^{-s}/\varphi([h,j])$. Its unmarked product factors as $L^{(6)}(1+s,\chi)$ times an absolutely convergent product near zero.

A second application gives, for any $H\le X^\eta$ coprime to six with $\chi(H)=-1$, and $\lambda=1*\chi$,
$$
 B(H)=\sum_{H\mid m}\lambda(m/H)=2P_0 K w(H)+O(X^{1-5\eta}),\qquad
 w(H)=\frac1{\varphi(H)}\prod_{q\mid H}\left(1+\frac{\chi(q)}{q(q-1)}\right)^{-1}.
$$
Indeed $\chi(m/H)=1$. Complementing divisors of $m/H$ doubles the half sum and adds the middle divisor on squares. The square contribution is $O(\sqrt X)$. The modulus here is $Hj$. At $q\mid H$ the local factor after extracting $1/\varphi(H)$ is $(1-\chi(q)/q)^{-1}$, whose ratio to $K_q(0)$ is the stated correction.

Here is a uniformity check for the two uses of Theorem 2.1. Choose $\eta<\min(\delta,\delta',1/50)/1000$, where the deltas are the two constants in that theorem. In the first application factor $j=kq$ with $k\mid h^\infty$ and $(q,h)=1$. In this paragraph $q$ can be composite. Put $F=[h,k]$. For the second application use $k\mid H^\infty$ and $F=Hk$. For $k>X^{20\eta}$ even counting integers instead of primes costs $O((X\log X+\sqrt X)\sum_k1/k)=X^{1-10\eta+o(1)}$ over the indicated exceptional $k$. This follows by summing $X/(Fq)+1$ for $q\ll\sqrt X/k$ and using Rankin's bound with exponent $1/2$ on $k$, since $\prod_{t\mid h}(1-t^{-1/2})^{-1}=X^{o(1)}$, also for $H$. For the corresponding main terms the same bounds with logarithmic losses follow from the reciprocal totient.

For each remaining $k$ impose a reduced class on $q$ modulo $3F$ and one on $p$ modulo $3F$ by the Chinese remainder theorem. The latter class is two modulo three and $-6$ modulo $F$. The class of $q$ fixes $\chi(q)$. Apply Theorem 2.1 with $c=d=3F$, $a_1=-6$, $a_2=1$, summing over $(q,6)=1$. This uses cancellation over the moduli within a class. All modulus cutoffs are at most $\sqrt{2X+6}$. Divide the $p$ range into $J\asymp X^{10\eta}$ intervals and freeze the moving divisor cutoff at one endpoint in each interval. The affected $j$ in a bin are within $O(\sqrt X/J+1)$ of the cutoff. Each such $j$ costs at most $O(X/(Jj)+1)$ in the first case. The second case has cutoff $\asymp\sqrt{X/H}$ and denominator $Hj$ in the progression estimate. In total the bin edges cost $O((X/J+\sqrt X+J)\log^{O(1)}X)$ for both the count and its main-term integral. Partial summation in $q$ and in $p$ accommodates $\log j$, $1/\log p$ and $1/\log(p+6)$ without replacing the last factor by a constant. For each bin, cutoff and class the theorem has error $O(X^{1-\delta'})$. There are $O(X^{20\eta})$ values of $k$ and $O(X^{21\eta})$ classes per value. Removing higher prime powers costs $O(X^{1/2+o(1)})$ overall, by the divisor bound on each shifted prime power. The coprime von Mangoldt main sum in the theorem differs from its length by $O(\sqrt X\log^2 X+\log^2 X)$ under RH, with harmonic weights $1/\varphi(3Fq)$. All these errors fit $O(X^{1-5\eta})$.

Extending the resulting main divisor series beyond its cutoff costs only $O(X^{1/2+O(\eta)})$ with logarithmic factors. For the first series use $\varphi([h,j])\varphi((h,j))=\varphi(h)\varphi(j)$ and expand $\varphi((h,j))$ as a nonnegative divisor sum of total coefficient $\varphi(h)$. In the second series use $\varphi(H)/\varphi(Hj)=j^{-1}\prod_{t\mid j,t\nmid H}(1-1/t)^{-1}$. In both expansions periodic cancellation of $\chi(j)1_{(j,6)=1}$ bounds the reciprocal tail over multiples of $n$ by $O(1/\max(n,Y))$ beyond $Y$. The expansion of $j/\varphi(j)$ has coefficients $\mu^2(e)/\varphi(e)$, whose sum up to $Y$ is $O(\log(2Y))$ and whose reciprocal tail costs $O(\log(2Y)/Y)$. One logarithmic derivative adds logarithms only.

## Sieving the value and its derivative

A pointwise upper and lower Brun sieve proves the relative error including the derivative. Partition the primes $3<q\le z$ into the blocks with exponent endpoints $2^{-i-1},2^{-i}$ relative to $z$. Their local mass $\sum g_q$ is bounded, and each block survival product is bounded away from zero. Both statements remain valid if any single $g_q$ is changed to zero or $1/2$. Use even cutoff $k_i=2(B+i+1)$ for upper inclusion-exclusion $U_i$, and cutoff $k_i-1$ for lower $L_i$. An upper bound is $\prod U_i$. A lower bound is this product minus $\sum_i(U_i-L_i)\prod_{j\ne i}U_j$, by the product telescoping identity and $U_i\ge0$. The weights have coefficients $O(1+\log\log(3z))$ and support up to $z^{4B+8}$. Take $B=\lfloor\eta L/(16\log z)\rfloor$. For a fixed power take $d$ sufficiently small that $B$ is large.

For either sieve weight let $W(\mathbf g)$ be its expectation in the independent Bernoulli divisor model, and $V=\prod_{3<q\le z}(1-g_q)$. The probability-model expectation of the block difference is at most $C^{k_i}/k_i!$, by its elementary symmetric polynomial. Summing relative block errors gives $|W-V|\ll E_B V$, including the two single-coordinate replacements. Both sides inside the difference $W-V$ are multiaffine polynomials. Taking twice their difference of values at $g_q=1/2$ and $g_q=0$ therefore bounds $|\partial_q(W-V)|\ll E_B V$. From the displayed rational formula $\sum_{q\le z}|g_q'(0)|\ll\log z$, so the error in the directional derivative is $O(E_B V\log z)$.

The local identity $K_q(s)(1-g_q(s))=(q-2)/(q-1)$ is independent of $s$. Consequently $KV=(1+o(1))\prod_{3<q\le z}(1-1/(q-1))$ and $(KV)'/(KV)=o(1)$, since the remaining Euler product over $q>z$ and its logarithmic derivative converge at zero by the prime number theorem in the two fixed progressions. Sum the progression estimate using the sieve weights and $D\ge0$. This gives main term $P_0 KV$, relative error $O(E_B)+o(1)$, since $P_{-1}/P_0=O(1/L)$, and the summed power errors are negligible. Applying the same weights with ordinary prime densities $1/(q-1)$ to the unweighted rough count gives its main term with the same precision by Bombieri–Vinogradov. Their ratio proves the first result. The ordinary prime-pair upper sieve gives $O(X/L^2)$ pairs, whereas the rough count is $\gg X/(dL^2)$ at sufficiently small fixed $d$. Thus a mean arbitrarily close to one is compatible with at most an $O(d)$ fraction of actual pairs.

## Locating the inert prime

Mark an inert prime $X^a<r\le X^b$. For a squarefree product $h$ of sieving primes, coprime to $r$, the prime-power recurrence for $1*\chi$ gives exactly
$$
 \sum_{rh\mid m}\lambda(m/r)
 =\sum_{s\mid h}\mu(s)\chi(s)\lambda(h/s)B(rhs).
$$
Here terms with zero coefficient are omitted. The identity at a single marked $q\mid h$ is $\lambda(q^v)=(1+\chi(q))\lambda(q^{v-1})-\chi(q)\lambda(q^{v-2})$ for $v\ge1$, with $\lambda(q^{-1})=0$. Every omitted inert prime in $h/s$ would make the coefficient zero. Thus $\chi(rhs)=-1$ for surviving terms. For $h\le X^\theta$ we have $rh^2\le X^\eta$. Substitution gives main term $2P_0 K w(r)\prod_{q\mid h}g_q$, because $w(q^2)=w(q)/q$ and $w(q)(1+\chi(q)-\chi(q)/q)=g_q$. The error is $X^{1-5\eta+o(1)}$ for each $r,h$.

Sieve this nonnegative count with the preceding weights at level $X^\theta$ and multiply by $\log r/L$. The sum of the power errors over $r,h$ remains negligible. In the nonnegative count one may replace $L$ by $\log m$ at relative error $O(1/L)$. If $r\parallel m$ and $\lambda(m/r)>0$, then $r$ is the distinguished inert factor and $D(m)=\lambda(m/r)\log r/\log m$. Conversely, every positive $D$ in the specified band gives this identity if $r\parallel m$. The total contribution of $r^2\mid m$ in the band is $O(X^{1-a+o(1)}+X^{b+o(1)})$ by the divisor bound. Finally $\sum w(r)\log r/L\to(b-a)/2$ over the inert primes in the band by the prime number theorem. Division by the first result yields the second. For fixed $d$ the repeated factors on the rough support can all be discarded at cost $O(X^{1-d+o(1)}+X^{1/2+o(1)})$. There $D\le2^{O(1/d)}$, giving the stated lower bound on the number of squarefree partners.

## A test on the large-factor candidates

In the earlier set $C$ the distinguished factor instead satisfies $r>X^\beta$, $\beta=0.505$, and its cofactor has at most five split prime factors above $X^d$, $d=0.005$. Write $N=X/L^2$ and $S=4\prod_{q>2}(1-(q-1)^{-2})$. The previous sieve calculation gives $\liminf |C|/(SN)>0.0935$. Consider $D^{-s}$ on $C$. A prime has weight one. The squareful cases contribute $o(N)$ for fixed $s$. With $k\ge1$ split factors and $t=\log r/L$, its value is $(2^k t)^{-s}(1+o(1))$ uniformly for fixed $s$. The earlier switched upper sieve can be applied on exponent boxes and then integrated with this weight. It bounds the composite contribution in units $SN$ by
$$
 4\sum_{k=1}^5\int_\beta^{1-kd}(2^k t)^{-s}
             \frac{A^{=k}(1-t)}{2t}\,dt+o(1),
$$
where $A^{=k}$ is the ordinary split-prime product density for exactly $k$ factors. For $k=1$ the integrand including the outer four is $(2t)^{-s}/[t(1-t)]$. Up to $t=0.6$ integrate $(2t)^{-s}dt/t$ with $1/(1-t)\le2.5$; above it use $(1.2)^{-s}$ and $\int_{0.6}^{0.995}dt/[t(1-t)]<7$. The sum of all unweighted densities of split products at a given log-size is at most $1/(2d)$, by induction over intervals of length $d$ in the recurrence $2vA(v)=1+\int_0^{v-d}A(t)dt$ for $v\ge d$. The total $k\ge2$ term is therefore at most $200(4\beta)^{-s}$. At $s=200$ the composite upper coefficient is bounded by
$$
   (1.01)^{-200}/80+7(1.2)^{-200}+200(2.02)^{-200}<0.00172.
$$
Thus proving a mean of at least $0.02$ for $D^{-200}$ on $C$ along an unbounded sequence would imply infinitely many gap-six pairs. This lower bound on the inverse moment remains open. The small-factor distribution above covers $b<\eta/4$ and does not reach $\beta$.

For a finite diagnostic the capped weight $\min(1,D^{-200})$ gives the same sufficient criterion and controls finite-scale excursions when $X^{0.505}<r<\sqrt m$. Direct enumeration gives the following values.

| $X$ | candidates | prime partners | mean $D$ | mean capped inverse |
|---:|---:|---:|---:|---:|
| $2^{17}$ | 2,344 | 1,156 | 1.25947 | 0.50574 |
| $2^{19}$ | 7,937 | 3,818 | 1.29669 | 0.49097 |
| $2^{21}$ | 27,493 | 12,409 | 1.33927 | 0.46067 |
| $2^{23}$ | 95,364 | 41,048 | 1.37951 | 0.43873 |

The uncapped inverse mean in the first interval is 9.11458, which illustrates why these computations alone cannot justify taking an asymptotic lower bound. Direct evaluation using fractions gives 0.00170857975652436 for the composite upper coefficient above.

One limitation on extending the marked-prime calculation comes from the hyperbola cutoff. If $r\asymp X^t$ and $j\asymp\sqrt{X/r}$, then $Q_1\asymp X^{(1-t)/2}$ and $Q_2\asymp X^t$ satisfy $Q_1^2Q_2\asymp X$. In particular the strict power margin in the bilinear distribution theorem announced in November 2026 is absent on this boundary. Its other improvements to the range of moduli do not remove this equality. [Li, Theorem 1.1](https://arxiv.org/html/2611.29075v1#S1.SS2)
