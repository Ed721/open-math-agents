# A limitation of two lower bounds for prime pairs at distance six

Let $P(X)$ count primes $X<p\le 2X$ with $p+6$ prime. Set $M=X/(\log X)^2$. For $n>1$ let $h(n)=\lceil\tau(n)/2\rceil$, the number of positive divisors at most $\sqrt n$. A prime has $h=1$, and a composite has $h\ge2$. With $s>0$ define

$$S_s(X)=\sum_{X<p\le2X}\frac{2-h(p+6)}{h(p+6)^s}.$$

Then $S_s\le P$. The following deduction from classical sieve theorems explains why a positive value in a finite interval does not extrapolate.

**Result.** For each fixed $s>0$, $S_s(X)/M\to-\infty$. The conclusion still holds if we discard all terms for which $p+6$ has a prime factor at most $w$, for any $3\le w=X^{o(1)}$. For $X>3$, choosing $w=3$ gives the original sum. The same conclusions hold for the score with summand $(2-2^{\Omega(p+6)-1})t^{\Omega(p+6)-1}$ for each fixed $t>0$, where $\Omega$ counts prime factors with multiplicity.

## Counting the composites that give a penalty

Put $Y=2X+6$, $z=Y^{1/5}$, $D=z^{9/4}$, and $L=\log(\log X/\log w)$. Then $L\to\infty$. Fix an integer $j\ge2$. Choose $b$ to be a product of $j$ distinct primes in $(w,X^{1/(100j)}]$. Thus $b\le X^{1/100}$ and all its prime divisors are below $z$. Count primes $X<p\le 2X$ such that $b\mid p+6$ and $m=(p+6)/b$ has no prime divisor below $z$.

For a squarefree sieve modulus $d$ coprime to six, the condition $d\mid m$ singles out the reduced residue class $-6\pmod{bd}$, including when $b$ and $d$ share a factor. Its expected count is $A_b g_b(d)$, with

$$A_b=\frac{\operatorname{Li}(2X)-\operatorname{Li}(X)}{\phi(b)},\qquad
g_b(d)=\frac{\phi(b)}{\phi(bd)}.$$

On squarefree integers this density is multiplicative. At primes $q\ge5$ it is $1/(q-1)$ when $q\nmid b$ and $1/q$ when $q\mid b$. Take the densities at 2 and 3 to be zero, since neither divides $p+6$. Uniformly in $b$, $g_b(q)=1/q+O(1/q^2)$ and $g_b(q)\le1/4$. The product $V_b(z)=\prod_{q<z}(1-g_b(q))$ is at least $V_1(z)\gg1/\log z$ by Mertens' theorem.

Apply the lower linear sieve at $\log D/\log z=9/4>2$. Its lower coefficient is positive, with uniform constants for these densities. For each $b$ the count is at least $cM/\phi(b)$ minus a constant times $\sum_{d\le D}|R_{bd}|$, summing over eligible squarefree $d$. Here $R_q$ is the error in the prime count in $-6\pmod q$ on $(X,2X]$, measured from the logarithmic-integral main term. The lower bound is used **after summing over $b$**. [Linear sieve, Theorem 2 and equation (13), with the author's reference to Friedlander–Iwaniec, Theorem 11.12](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)

Every modulus $q=bd$ is at most $X^{0.47}$ for large $X$ and occurs at most $O_j((\log X)^j)$ times, since each $b$ chooses $j$ prime divisors of $q$, and then $d=q/b$ is determined. Bombieri–Vinogradov with an arbitrarily large fixed logarithmic saving gives aggregate error $o(M)$. Mertens' theorem gives $\sum_{w<r\le X^{1/(100j)}}1/(r-1)=L+O_j(1)$ over primes $r$. In the $j$th power of this sum, tuples with a repeated prime contribute $O_j((1+L)^{j-2})$, by convergence of $\sum_r(r-1)^{-2}$. Consequently $\sum_b1/\phi(b)\gg_j L^j$.

The sifted classes for different $b$ are disjoint. The factor $b$ is exactly the part of $p+6$ supported on primes below $z$. Also $1<m<z^5$, so $m$ has between one and four prime factors counted with multiplicity. We have therefore counted at least $c_j M L^j$ distinct primes $p$ with

$$\omega(p+6)\ge j+1,\qquad j+1\le\Omega(p+6)\le j+4,\qquad P^-(p+6)>w.$$

Here $P^-$ denotes the least prime factor and $\omega$ counts distinct prime factors. The bounds concern a range of possible factor counts jointly.

## Consequence for the scores

Take $j=2$. Each constructed composite has $4\le h\le32$, by $2^{\omega(n)}\le\tau(n)\le2^{\Omega(n)}$. Its negative contribution to the divisor score has absolute value at least $2/32^s$. Every other composite contributes at most zero. The positive contribution is $P(X)\ll M$ by the standard sieve upper bound for prime pairs, also an immediate application of Ford's Corollary 1 at $a=6,k=1$. Thus $S_s/M\le C-c_s L^2$, proving the result. For the other score, the absolute penalty has a positive minimum over $3\le\Omega\le6$ for any fixed $t>0$. [Kevin Ford, Corollary 1](https://arxiv.org/html/2101.03440v3)

There is a quantitative version for weights that vary with $X$. Put $t=2^{-s}$. On the class constructed for general $j$, $4\le h\le2^{j+3}$. The loss per composite in either score is at least $t^{j+3}$ for $0<t<1$. Hence each normalized score is at most $C-c_j L^j t^{j+3}$. For any fixed $0<\epsilon<1$, if $t\ge L^{-1+\epsilon}$ on a sequence of intervals tending to infinity, choose fixed $j>3/\epsilon$. Both normalized scores tend to minus infinity on that sequence.

## What smaller weights achieve

Let $S_s^{(w)}$ denote the divisor score restricted by $P^-(p+6)>w$. For $s>1$ put $t=2^{-s}$. Use Ford's Corollary 3 with shift six, $x=2X$, and the set of primes greater than $w$. For $k\ge1$, the count of eligible $p$ with $\omega(p+6)=k$ is at most

$$CM\frac{(L+C')^{k-1}}{(k-1)!}.$$

For $k\ge3$ the loss per composite is at most $h^{1-s}\le(2t)^{k-1}$. For $k=2$, a nonzero loss requires $h\ge3$ and is at most $3^{1-s}$. For $k=1$, the composites are proper prime powers, of which at most $O(\sqrt X\log X)$ lie below $2X+6$. Each costs at most one. Every prime right endpoint survives the cutoff. With $u=2t(L+C')$, summing gives

$$0\le P(X)-S_s^{(w)}(X)\ll M\big(e^u-1-u+(L+C')3^{1-s}\big)+\sqrt X\log X.$$

In particular the difference is $o(M)$ if $tL\to0$, since $3^{1-s}=3t^{\log_2 3}$. At $t=c/L$ with $0<c\le1$ fixed it is $O(c^2 M)+o(M)$, with an absolute implied constant in the first term. The estimate controls the penalty. A proof of infinitude would still require a positive lower bound for the score, or an independent argument forcing a prime right endpoint. No such lower bound is obtained here. [Kevin Ford, Corollary 3](https://arxiv.org/html/2101.03440v3)

This is a paper derivation. The analytic deductions in this note have not been checked in Lean.
