# What large-prime correlations give for the cofactor test

Fix $1/2<\beta<\gamma<1$, put $z=T^\beta$, $L=\log T$, and let $T^\gamma\le N\le T$. For each $n\in(N,2N]$ coprime to six, look for primes $p,q>z$ dividing $n,n+6$, respectively. These primes are unique when they exist. Write $a=n/p$ and $b=(n+6)/q$. For a prime $Q>3$ put

* $D_Q(N)$ equal to the number with $a\equiv b\pmod Q$;
* $D_{Q,1}(N)$ equal to the number with $a\equiv b\equiv1\pmod Q$.

Write $s_N=\sum_{z<p\le 2N}1/p$, which is bounded above and below by positive constants depending on $\beta,\gamma$. The following lower bounds for these actual counts follow from the quantitative correlation theorem of Tao and Teräväinen. There is an absolute $\eta>0$ such that for any choice of prime $5\le Q=Q(T)\le L^\eta$, outside a set of $N$ of relative logarithmic measure $o(1)$,

$$D_Q(N)=(1+o(1))\frac{Q-2}{3Q(Q-1)}s_N^2 N,\qquad
D_{Q,1}(N)=(1+o(1))\frac{Q-2}{3Q(Q-1)^2}s_N^2 N.$$

The set of exceptional scales and the little-oh terms here may depend on the chosen sequence $Q(T)$. [Tao and Teräväinen, Theorem 3.1](https://arxiv.org/html/2512.01739v2#S3)

## Derivation

For a reduced class $j$ modulo $Q$, let $g_j(m)$ be the indicator that no prime greater than $z$ and congruent to $j$ divides $m$. This is a real multiplicative function bounded by one. On our interval $1-g_j$ is the indicator of a large prime in that class.

For $T^{0.4}\le S\le T$ and any progression $m\equiv r\pmod d$, the sum of $g_j$ on $(S,2S]$ is
$$\frac S d(1-s_{S,j})+O(S/L),\qquad s_{S,j}=\sum_{z<p\le2S,\ p\equiv j\ ({\rm mod}\ Q)}\frac1p.$$
For $d\le L$ this follows by counting multiples of each prime in the progression, with an error $O(1)$ per prime. No two such primes divide the same $m$. For $d>L$ the bound follows from interval length alone. Shifting the interval by six changes counts by $O(1)$. Also $g_j$ is one on the intermediate band of primes in condition (3.2) of Tao–Teräväinen. We can therefore apply the equidistributed case of Theorem 3.1 with parameter $L$, shifts zero and six, and the progression modulus $6Q$.

For each pair $(j,k)$, outside an exceptional set of logarithmic measure $O(L^{1-c})$, the normalized count of $p\equiv j,q\equiv k$ on each class modulo $6Q$ is $s_{N,j}s_{N,k}+O(L^{-c}+Q/L)$, where normalization divides by $N/(6Q)$. This follows by expanding $(1-g_j)(1-g_k)$ and using (3.4) for the product. Siegel–Walfisz and partial summation give $s_{N,j}=s_N/(Q-1)+O_A(L^{-A})$ uniformly. Take the union of at most $Q^2$ exceptional sets.

For $a\equiv b$ with $n\equiv r\pmod Q$, we must have $r\not\equiv0,-6$ and $k=(r+6)j/r$ modulo $Q$. There are $Q-1$ allowed pairs of prime classes for each such $r$. For $a\equiv b\equiv1$ there is exactly one pair, $(j,k)=(r,r+6)$. In each case combine with either of the two reduced classes modulo six. This gives the displayed constants. Choosing $\eta<\min(c/4,1/5)$ with room to absorb the fixed modulus factor makes the exceptional fraction and relative errors vanish.

## Size of the composite contribution

Every prime pair is counted by $D_{Q,1}$. The off-diagonal upper sieve in the companion note gives, uniformly for any integer $Q\ge2$ and $M=(2N+6)/z$,

$$0\le D_{Q,1}(N)-P_6(N,2N)\ll_{\beta}
\frac{N(\log\log N)^C}{(\log N)^2}
\left(\frac{1+\log M}{Q}+\frac{(1+\log M)^2}{Q^2}\right).$$

Indeed $a=b$ forces $a=b=1$. The sum of $1/a$ on the rest of the class $a\equiv1\pmod Q$ is at most $(1+\log M)/Q$, and the two terms correspond to one or two cofactors different from one. For fixed $\epsilon>0$ this proves an $o(N/\log^2 N)$ error at $Q\ge(\log N)^{1+\epsilon}$. The lower bound above operates at a smaller modulus, where the unequal cofactors can supply its entire main term. An estimate resolving this cost is still needed. [Complementary divisor argument](ComplementaryDivisors.md)

At $N=10^6$, $z=N^{0.58}$, direct counting gives $D_5=34511$, $D_{17}=19660$ and $D_{101}=13580$. The residue calculation using $k=(r+6)j/r$ reproduced the counts exactly. The corresponding interval contains 13033 genuine prime pairs.

## The transition at modulus comparable to the logarithm

In fact the factor $(\log\log N)^C$ in the bound for $D_{Q,1}-P_6$ can be removed. Put $H(a)=\prod_{p\mid a,\,p>3}(1+1/(p-2))$. The two-dimensional upper sieve at fixed $a,b$ costs at most $C_\beta H(a)H(b)N/(ab\log^2N)$ since precisely the primes dividing $ab$ lose one excluded residue. Write $H(a)=\sum_{d\mid a}c_d$, with nonnegative squarefree coefficients $c_p=1/(p-2)$ for $p>3$. Euler products give $\sum_d c_d/d\ll1$ and $\sum_{d\le A}c_d\ll\log(2A)$. On $(A,2A]$, the conditions $d\mid a$, $a\equiv1\pmod Q$ leave at most $A/(Qd)+1$ choices if $(d,Q)=1$, and none otherwise. Thus the sum of $H(a)$ there is $O(A/Q+\log(2A))$. Summing dyadically starting at $A=Q$ gives

$$\sum_{1<a\le M,\,a\equiv1\pmod Q}\frac{H(a)}a\ll\frac{\log(2M)}{Q}.$$

The sum is empty when $M\le Q$. With $u=\log(2M)/Q$ this gives

$$0\le D_{Q,1}-P_6\le C_\beta\frac{N}{\log^2N}(u+u^2).$$

In the small-modulus range of the asymptotic above, almost all its counted pairs actually have **both** cofactors $>K=\exp((\log N)^{1-\rho})$ for every fixed $0<\rho<1$. Indeed the contribution of $a\le K$ or $b\le K$, including the prime pairs, is at most a constant times $N(1+\log(2K)/Q)(1+\log(2M)/Q)/\log^2N$. Dividing by the main term, which is comparable to $N/Q^2$, makes this $O((Q+\log(2K))/\log N)=o(1)$ on the good scales.

The actual individual endpoint densities can be found even at logarithmic moduli. For $Q$ prime of polylogarithmic size, restrict to $n\equiv i\pmod6$, $n\equiv r\pmod Q$, where $i=1,5$ and $r\not\equiv0,-6\pmod Q$. Write $B(n)$ for the left endpoint event. For a fixed admissible cofactor $a$, the large prime is in a single reduced class modulo $6Q$. Summing Siegel–Walfisz over $a$ gives the density of $B$ conditional on this progression as

$$\frac{3Q}{Q-1}\frac1N\int_N^{2N}\left[\frac1{\log t}+\frac1{3Q}\log\frac{\log t}{\log z}+O\left(\frac{\log(2Q)}{Q\log N}\right)\right]dt+O_A((\log N)^{-A}).$$

For the nonunit cofactors the integral first contains the sum of $1/(a\log(t/a))$ over $1<a\le t/z$, $a\equiv1\pmod Q$ and $(a,6)=1$. The reciprocals are decreasing throughout this range. Starting at $a=Q$, the counting function on any interval has discrepancy $O(1)$ from density $1/(3Q)$, by period $6Q$. Partial summation then costs $O(1/(Q\log N))$. Extending the integral down to $1$ costs $O(\log(2Q)/(Q\log N))$. The Siegel–Walfisz errors before normalization are bounded by $O_A(N/(\log N)^A)$ with powers to spare since all prime arguments are at least $z$ and $\sum_{a\le M}1/a\ll\log N$. The same formula applies at the other endpoint up to an admissible error from the interval translation.

For $Q\sim\tau\log N$ with fixed $\tau>0$, each marginal is therefore $(3+\log(\log N/\log z)/\tau+o(1))/\log N$. Their product, summed over the permitted progressions with their interval lengths, is asymptotic to $N(3+\log(\log N/\log z)/\tau)^2/(3\log^2N)$. For any fixed $\kappa>0$, a joint lower bound of $\kappa$ times this product on unbounded scales, with $\tau$ sufficiently large depending on $\kappa,\beta$, would imply infinitely many prime pairs. The marginal estimates give no such joint bound. For example, at $N=10^6$, $z=\lfloor N^{0.58}\rfloor$ and $Q=101$, the observed two endpoint densities on the union of allowed classes were both about $0.2152$. Multiplying these densities by each other and by the size of the sampling set gives about $15126$, whereas direct joint counting gives $13303$.
