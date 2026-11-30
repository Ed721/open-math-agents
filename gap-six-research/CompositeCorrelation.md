# The composite correlation at shift six

Let $I=(X,2X]\cap\mathbb N$, $M=X/(\log X)^2$, and let $P$ be the number of $n\in I$ for which $n$ and $n+6$ are both prime. For $1<R<X$, define

$$T_R(m)=\frac1{\log R}\sum_{d\mid m,\ d\le R}\mu(d)\log(R/d).$$

It is exactly one on every prime in the range of interest. Put $C_R=\sum_{n\in I,\ n,n+6\text{ composite}}T_R(n)T_R(n+6)$. Expanding the product of $T_R-1_{\mathbb P}$ at the two endpoints gives the exact identity

$$P=C_R+\sum_{n\in I}\big[1_{\mathbb P}(n)T_R(n+6)+T_R(n)1_{\mathbb P}(n+6)-T_R(n)T_R(n+6)\big].$$

**Consequence.** For a sufficiently large fixed $B$ and $R=\sqrt X/(\log X)^B$, we have $P=C_R+o(M)$ unconditionally. In particular, a positive lower bound for $C_R/M$ along any unbounded sequence of scales proves infinitely many gap-six prime pairs. This is a sufficient condition stronger than qualitative infinitude. Mere positivity of $C_R$ without control of the error need not suffice.

To prove the estimate put $a=\log R/\log X$ and let $\mathfrak S=4\prod_{p>2}(1-(p-1)^{-2})$. The pure divisor correlation over $I$ is $(\mathfrak S/a^2+o(1))M$. Apply the distinct-shift case of Goldston and Yıldırım's Theorem 5.1 at $X$ and $2X$ with the same $R$. The lattice-count error before normalization is $O(R^2)=o(X)$. Each mixed term is $(\mathfrak S/a+o(1))M$. For the logarithmically close cutoff it is convenient to expand the single divisor sum directly. The residue of $p$ modulo $d$ is either $6$ or $-6$, and only $(d,6)=1$ occurs. Bombieri–Vinogradov for ordinary prime counts controls the remainders summed up to $R$, even after the weight $\log(R/d)\le\log X$, by choosing $B$ large enough. The logarithmic integral for the relevant interval is asymptotic to $X/\log X$. The remaining single divisor sum $\sum_{d\le R,(d,6)=1}\mu(d)\log(R/d)/\phi(d)$ tends to $\mathfrak S$, as in the mixed-correlation calculation of Goldston and Yıldırım. It is the value at zero of the absolutely convergent Euler-product correction to $1/\zeta(1+s)$. The whole bracket therefore contributes $(\mathfrak S(2/a-1/a^2)+o(1))M=o(M)$, since $a\to1/2$. [Goldston and Yıldırım, Theorem 5.1 and equation (5.7)](https://math.colgate.edu/~integers/d5/d5.pdf)

## The sign of the correction

The first term below the scale $M$ matters. Put $L=\log X$ and $b=2\log 2-1$, and choose fixed $B$ sufficiently large for a saving of at least six logarithms in Bombieri–Vinogradov. Theorem 5.1 allows an arbitrarily high fixed logarithmic saving in the Euler-product term, and its $O(R^2)$ remainder is $O(X/L^{2B})$. Equation (5.7) supplies the single-divisor sum with the required precision. Retaining the logarithmic integral in both mixed terms gives

$$\frac{C_R-P}{M}=\mathfrak S\frac{8B\log L+4b}{L}+O_B\!\left(\frac{(\log L)^2}{L^2}\right).$$

Indeed, $\int_X^{2X}dt/\log t=(X/L)(1-b/L+O(L^{-2}))$, shifting the integral by six has negligible effect, and $a=1/2-B\log L/L$. Substitute into $1/a^2-(2/a)(1-b/L+O(L^{-2}))$. Thus positivity of the uncorrected composite sum is actually *guaranteed* for large $X$, even if a particular interval has no prime pairs. A sufficient target weaker than a constant-times-$M$ bound is $C_R>(8B\mathfrak S+\epsilon)M\log L/L$ along unbounded $X$, for some fixed $\epsilon>0$.

## What the remaining sum contains

The terms of $C_R$ can have either sign. A related identity indicates which factorizations are relevant. For squarefree $m$ with at least two prime factors write $F_m(y)=\sum_{d\mid m}\mu(d)(y-\log d)_+$. Divisor complementation gives $F_m(\log m-y)=\mu(m)F_m(y)$, since $\sum\mu(d)=\sum\mu(d)\log d=0$. Hence $F_m(\frac12\log m)=0$ for odd prime-factor count. For $m=pq$ with two distinct primes $p<q$, its value there is $\log p$. The actual cutoff $\log R$ differs from the individual center by $O(\log\log X)$. No estimate here permits discarding that discrepancy after summation.

Even at the individual centers there are negative products on inputs coprime to six. Take $m=18095=5\cdot7\cdot11\cdot47$ and $m+6=18101=23\cdot787$. The exponentials of twice the two centered values are exactly $2209/148225$ and $529$. Thus factor-by-factor positivity would be false. This does not settle the average.

For a finite check, at $X=10^6$ and $R=758$, $P=13033$, $C_R\approx16904.705$, and the three-term correction is about $-3871.705$. At $X=10^5$, $R=251$, the corresponding numbers are $1848$, $2391.635$, and $-543.635$. These use the fixed-power cutoff $R=\lfloor X^{0.48}\rfloor$ to check the exact identity. They do not test the error bound at the moving cutoff.

The outstanding step is a lower estimate for a *signed* correlation at the specific shift six. This note is a paper calculation, without a Lean verification.

## Two cutoffs giving a positive main term

Fix $0<\theta\le 1/32$, put $R=X^\theta$, and set $W=(2-\theta)T_R+(\theta-1)T_{\sqrt R}$. The sum of the coefficients is one, so $W$ is exactly one on the primes in question. Write $C_W$ for its composite-pair sum. Then

$$P=C_W+(\mathfrak S+o_\theta(1))M.$$

Indeed the effective coefficient in a mixed correlation is $c=(2-\theta)/\theta+2(\theta-1)/\theta=1$. The pure correlation has coefficient $c^2$. For the cross term with different cutoffs $R_1=X^\alpha$, $R_2=X^\beta$, the CRT contributes an error $O(R_1R_2)$ before normalization (or with the logarithmic factors bounded, $O(R_1R_2\log^2X)$, which suffices). For the main term the bivariate Euler factor at $q$ is $1-q^{-1-s}-q^{-1-t}+1_{q\mid6}q^{-1-s-t}$. Multiply the Euler product by $\zeta(1+s)\zeta(1+t)$ to get $H(s,t)$. The coefficients $h(a,b)$ of $H$ are absolutely summable, since outside the two exceptional primes the deviation from one is a product of two geometric tails of initial size $O(q^{-2})$. The unnormalized logarithmic main coefficient is $\sum h(a,b)m(R_1/a)m(R_2/b)$ where $m(u)=\sum_{d\le u}\mu(d)\log(u/d)/d$ is bounded and tends to one by the prime number theorem with its classical error term. Dominated convergence gives $H(0,0)=\mathfrak S$. The one-prime terms use the calculation above. Hence a lower bound $C_W\ge-(\mathfrak S-\epsilon)M$ on unbounded scales would suffice.

The positive and negative parts of $C_W$ each have magnitude $\gg M/\theta^2$ with absolute implied constants for each fixed $\theta$ and all sufficiently large $X$. Here are explicit families proving it. In the negative family prescribe $m=pq$ with $R^{0.51}<p<q<R^{0.56}$ and a prime $R<r<R^2$. Impose $n=ma$, $n+6=rb$, $n\equiv1\pmod6$, with both $a,b$ free of prime factors at most $z=R^2$. Then $W(n+6)=1$, whereas $W(n)=1-(2-\theta)(2-\log(pq)/\log R)<-0.7$. In the positive family take distinct primes $R<m,r<R^2$ and the same conditions, giving both weights one. All these endpoints are composite since their cofactors exceed one.

For fixed $m,r$ the progression has length $N=X/(6mr)+O(1)$. In the progression parameter the two cofactor forms exclude at most two residues per prime $\ell\ge5$, one if $\ell\mid mr$, and none at two or three. The dimension-two lower-bound sieve at level $D=z^8$ gives $\gg N/\log^2z$ survivors. Its remainder is $O(\sum_{d\le D}\mu^2(d)2^{\omega(d)})=O(D\log D)$ and $mrD\le R^{20}\le X^{5/8}$. The dimension bound and the lower bound for the local product are uniform by comparison with $\prod_{5\le\ell\le z}(1-2/\ell)$. Each prescribed prime interval has reciprocal sum bounded away from zero by Mertens' theorem, and the contribution of repeated primes in the double sums is negligible. Distinct $m,r$ give disjoint survivors, because they are the entire parts of the two endpoints supported on primes at most $z$. This proves both estimates. Thus when $\theta$ is small, resolving a signed bias on the scale $M$ requires relative precision of order $\theta^2$ or better in these two large contributions. [Ford, Sieve Methods](https://ford126.web.illinois.edu/sieve2023.pdf)

## A reflected weight whose composite correlation does cancel

For fixed $Y>1$, write $\vartheta(n)=1_{\mathbb P}(n)\log n$ and put $V_Y(n)=\mu^2(n)F_n(\log(n/Y))/\log(n/Y)$ for $n>Y$. Divisor complementation as above gives the exact identity

$$\mu^2(n)F_n(\log(n/Y))=\vartheta(n)+\mu(n)F_n(\log Y).$$

It holds on prime inputs by direct evaluation and on nonsquarefree inputs because both sides vanish. Thus $V_Y$ equals one on primes. On composites it has a bounded numerator of the form $\mu(n)$ times a fixed periodic function. Set $L=\log X$ and $J=(X/L,X]$. This yields the unconditional cancellation

$$\sum_{n\in J,\ n,n+6\ {\rm composite}}\frac{V_Y(n)V_Y(n+6)}n
=o_Y\left(\frac{\log L}{L^2}\right).$$

In detail, the product of the two short $F$ factors is periodic with period dividing $Q=\operatorname{lcm}(1,\ldots,\lfloor Y\rfloor)$. On each progression $n=Qk+b$ the two Möbius factors have affine arguments with determinant $6Q\ne0$. Tao's logarithmically averaged Elliott theorem applies to these two multiplicative functions (Möbius is strongly nonpretentious). The weight $1/(Qk+b)$ is $1/(Qk)+O_Q(k^{-2})$. The logarithmic length is $\log L+o(1)$. Removing all prime endpoints costs $O_Y(\log L/L)$ before normalization, by partial summation and the upper bound for prime counts. The two denominators are uniformly $L(1+O_Y(\log L/L))$ throughout $J$. The claimed little-oh follows. [Tao, The logarithmically averaged Chowla and Elliott conjectures for two-point correlations](https://arxiv.org/abs/1509.05422)

The correlation that cancels here uses a divisor cutoff $n/Y$ close to $n$. The calculation giving the positive main term used two short cutoffs. No bound established above transfers either result to the cutoff range of the other.

## A lower bound on the cancellation required by short divisor weights

The large contributions of both signs persist for arbitrary short divisor coefficients with a small mean. Fix $0<\theta\le1/32$ and $A>0$. For each $X$ let $W(m)=\sum_{d\mid m,d\le R}a_d$, where $R=X^\theta$, $a_1=1$, and $|a_d|\le L^A$. Suppose $c_X=(L/3)\sum_{d\le R,(d,6)=1}a_d/d\le1/(3\theta)$. For the shift six, the magnitudes of the positive and negative parts of $C_W$ are then each $\gg M/\theta^2$, with an absolute implied constant for all sufficiently large $X$ depending on $A,\theta$.

To see the negative part, take $R^2\le y\le R^3/2$. On $y<m\le2y$ coprime to six the sum of $W(m)$ is $c_X y/L+O(RL^A)$ by lattice counting. The corresponding sum of $\lambda(m)W(m)$ is $o(y/L)$ uniformly, where $\lambda(m)=(-1)^{\Omega(m)}$. Expand in $d$, apply complete multiplicativity, and use the prime number theorem estimate $\sum_{k\le t,(k,6)=1}\lambda(k)\ll_B t/(\log t)^B$ at $t\ge R$; summing $|a_d|/d$ costs $O(L^{A+1})$. The restriction coprime to six follows by removing two Euler factors from $\zeta(2s)/\zeta(s)$. Put $W_-=\max(-W,0)$. On primes $p$ in this interval, $(1-\lambda(p))W(p)=2$. On the remaining integers the same expression is at least $-2W_-$. Thus

$$\sum_{y<m\le2y,(m,6)=1}W_-(m)\ge\left(\frac{1}{3\theta}-\frac{c_X}{2}+o(1)\right)\frac yL.$$

Summing the reciprocal-weight version over disjoint dyadic intervals between $R^2$ and $R^3$ yields $\sum_{R^2<m\le R^3,(m,6)=1}W_-(m)/m\gg1$. For each such $m$ choose prime $R<r<R^{3/2}$ coprime to $m$. Their reciprocal sum is bounded below uniformly, since $m$ has at most three excluded prime divisors above $R$. Prescribe $n=ma$, $n+6=rb$ and $n\equiv1\pmod6$ with both cofactors free of prime factors at most $z=R^3$. The same lower sieve as above gives $\gg X/(mr\log^2 z)$ solutions per pair, for example at $D=z^8$, as $mrD\le R^{28.5}\le X^{28.5/32}$. For $\ell\mid m$ the cofactor $a$ imposes one residue to avoid, also when $m$ is divisible by $\ell^2$. The two endpoints have weights $W(m)$ and one, and $m,r$ are uniquely recoverable. Summing proves the required negative mass. The positive family with prescribed prime parts above $R$ used earlier works without any hypothesis on $c_X$. This result precludes obtaining a small absolute composite error merely by tuning these coefficients. It leaves open an estimate for their signed sum.

## Exact detection at the middle divisor cutoff

Let $r=\operatorname{rad}(n)$ be the product of the distinct prime factors of $n>1$, and let $G_r(y)=\sum_{d\mid r,\log d<y}\mu(d)$. Then the ordinary von Mangoldt function satisfies the pointwise identity

$$\Lambda(n)=2F_r(\tfrac12\log r)G_r(\tfrac12\log r).$$

Indeed $r$ is squarefree and greater than one, so it is never a square and $F_r'=G_r$ at that point. For composite $r$ the reflection gives $F_r(\log r-y)^2=F_r(y)^2$; its derivative at the midpoint vanishes. For prime $r$ we have $F_r(y)=y$ on $[0,\log r]$, giving $\log r=\Lambda(n)$. For any $0<t<1/2$ this also gives the finite difference

$$F_r((1-t)\log r)^2-F_r(t\log r)^2=(1-2t)(\log r)\Lambda(n).$$

Taking the mixed difference at $n$ and $n+6$ thus isolates $\Lambda(n)\Lambda(n+6)$ exactly. Multiplication by $\mu^2(n)\mu^2(n+6)$ restricts it to prime pairs. A direct arithmetic check covered all $2\le n\le4000$ for the derivative and $t=0.12,0.28,0.43$ for the finite difference. The derivative uses divisor sums of lengths near the square roots at both endpoints, and squaring at each endpoint introduces four divisor variables. CRT estimates for the independent short variables reach a product of lengths smaller than $X$; at four square-root lengths the product can be of order $X^2$. A proof using this identity needs control of the mixed difference of the remainders.

For squarefree $n$, group the product $2FG$ by $k=[d,e]\mid n$ and write $m=n/k$. The exact coefficient of this $k$ is

$$B_n(k)=\mu(k)\sum_{g\mid k,\,g<m}\mu(g)\log(m/g)
\sum_{uv=k/g}1_{|\log(u/v)|<\log(m/g)}.$$

Indeed $d=gu,e=gv$ with $g,u,v,m$ pairwise coprime and $\mu(d)\mu(e)=\mu(k)\mu(g)$. Symmetrizing in $d,e$ gives the factor $\log(n/(de))=\log(m/g)$. For $k<\sqrt n$ all pairs are present and $B_n(k)=\mu(k)\log n$. At each prime of $k$, summing the three assignments to $d,e$ gives $-1$; the signed sum of the multiplicity of that prime in $de$ is zero. For large $k$ the inner sum counts divisors in an interval around $\sqrt{k/g}$. When $m$ is small and fixed the remaining two-endpoint correlation involves four balanced factors and the equation $m' g' u' v'-m g u v=6$. Its signed weights contain Möbius factors at the variable entries.
