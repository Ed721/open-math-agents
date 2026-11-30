# Counting prime factors modulo a fixed integer at gap six

Write $P^-(n)$ for the smallest prime factor, $\Omega(n)$ for the number of prime factors with multiplicity, and $\lambda(n)=(-1)^{\Omega(n)}$. In an interval $X<n\le 2X$ write $P_6(X)$ for the number of prime pairs $(n,n+6)$. There are two different ranges in which the count of prime factors gives information about this problem.

## The range where the signs can be estimated

Let $L=\log T$, $z=\exp(L^\eta)$, and $R_z(n)=1_{P^-(n)>z}$. For a sufficiently small absolute constant $\eta>0$, there exists $c_0>2\eta$ such that on $\sqrt T\le N\le T$ outside a set of logarithmic measure $O(L^{1-c_0})$, each prescribed pair of signs $e,f\in\{1,-1\}$ occurs among $z$-rough pairs with count

$$\frac N4\prod_{p\le z}\left(1-\frac{\nu_6(p)}p\right)(1+o(1)),\qquad \nu_6(p)=\#\{0,-6\}\pmod p.$$

Here $N<n\le2N$. To see this, write the sign projector as $(1+e\lambda(n))(1+f\lambda(n+6))/4$ on the sifted set. Each of its three signed sums has at least one endpoint with multiplicative weight $g=\lambda R_z$. In the definition of $M$ as the infimum of squared pretentious distances, $M(g;T^2,L^{1/125})\ge M(\lambda;T^2,L^{1/125})-\sum_{p\le z}1/p$. Equation (1.12) of Matomäki, Radziwiłł and Tao gives the latter unmodified distance at least $(1/3-o(1))\log L$. Thus for $\eta<1/24$ we may take $\mathcal L=L^{1/4}$ in Tao and Teräväinen's Theorem 3.1(ii). It bounds each signed sum by $O(NL^{-c/4})$ off an exceptional set of logarithmic measure $O(L^{1-c/4})$, including when the signed factor is at the shifted endpoint. Take $c_0=c/4$ and choose $2\eta<c_0$. [Matomäki, Radziwiłł and Tao, equation (1.12)](https://msp.org/ant/2015/9-9/ant-v9-n9-p04-s.pdf) [Tao and Teräväinen, Theorem 3.1](https://arxiv.org/html/2512.01739v2#S3)

The unsigned count has main term $N\prod(1-\nu_6(p)/p)\asymp N L^{-2\eta}$ uniformly throughout the interval of scales. For squarefree $d$ the remainder in the count of $d\mid n(n+6)$ is $O(\prod_{p\mid d}\nu_6(p))$. Summing to $D=N^{1/4}$ costs $O(D\log(2D))$ and $\log D/\log z\to\infty$, giving the relative asymptotic by the fundamental lemma of the dimension-two sieve. At either endpoint all primes in the original interval together number $O(N/L)$. Consequently almost every pair counted for any one of the four signs consists of two composites.

## The range where the signs detect primes

For fixed $m\ge2$, define $B_m(X,z)$ to count those $X<n\le2X$ with $P^-(n),P^-(n+6)>z$ and $\Omega(n)\equiv\Omega(n+6)\equiv1\pmod m$. If $z=(2X+6)^{1/(m+1)}$, then $B_m(X,z)=P_6(X)$ for all sufficiently large $X$. An integer with $m+1$ factors greater than $z$ would exceed the allowed size, and the only admissible count remaining is one. In particular odd parity suffices at the cube root.

This detection is stable a little below the cutoff. Put $L_X=\log X$, $0\le\epsilon\le1/(4m(m+1)^2)$ and $z=X^{1/(m+1)-\epsilon}$. Uniformly in this range,

$$0\le B_m(X,z)-P_6(X)\ll_m(\epsilon+1/L_X)^m X/L_X^2.$$

Indeed, $z^{2m+1}>2X+6$ for large $X$, so a composite endpoint has exactly $m+1$ prime factors. Every one lies in $(z,U]$ with $U=(2X+6)/z^m$. Freeze any $m$ of them, with product $d$. The last factor $r$ is prime, and its partner $dr\pm6$ has no prime factor at most $z$. Here $r$ ranges in an interval of length $Y=X/d\gg_m X^{3/(4(m+1))}$, since $d\le U^m$. Sieve the two forms $r,dr\pm6$ up to $w=X^{1/(100(m+1))}$. For primes $p>3$ there are two forbidden residue classes except at $p\mid d$, where there is one. Their total singular correction is bounded uniformly since $d$ has at most $m$ distinct prime factors, all greater than $z$. Small primes cost an absolute factor. The elementary upper-bound sieve gives $O_m(Y/L_X^2)$ candidates. For instance one may take level $Y^{1/2}$, with total remainder $O(Y^{1/2}(\log Y)^{O(1)})$. Repeated factors are permitted and ordering can only overcount. The prime harmonic sum on $(z,U]$ is $O_m(\epsilon+1/L_X)$ by partial summation and the classical prime number theorem with logarithmic remainder. Sum $1/d$ over the $m$ frozen factors and apply the same bound to the opposite endpoint.

For $m=2$ this bounds the contribution of pairs with an odd composite endpoint by $O((\epsilon+1/L_X)^2 X/L_X^2)$. A lower bound for $B_2(X,X^{1/3-\epsilon})$ along unbounded $X$ that exceeds this error would prove infinitude. The sign estimate above reaches $\exp((\log T)^\eta)$, whereas the cube-root cutoff grows as a power of $X$. Direct use of the same correlation theorem at a fixed power cutoff only supplies an absolute error larger than the entire sifted count, which the upper-bound sieve bounds by $O_\epsilon(X/L_X^2)$.

The finite criterion is kernel-checked in `GapSixRoughParity.lean`. Independent enumeration for $X=10^6$ found 13,033 prime pairs. Odd counts after removing primes up to 82 admitted 284 additional pairs. Removing primes up to 125 gave precisely the 13,033 pairs. The sieve estimates in this note are paper deductions.
