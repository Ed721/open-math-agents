# A complementary divisor sum for prime pairs six apart

Let $X\ge5$, $L=\log X$, $I=(X,2X]$, $R=X/L^5$, and $\mathfrak S=4\prod_{p>2}(1-(p-1)^{-2})$. All asymptotic statements concern $X\to\infty$. Define

$$E(X)=\sum_{\substack{au\in I,\ bv-au=6,\ (au,6)=1\\ uv>R}}\mu(u)\mu(v)\log a\log b,$$

with $a,b,u,v$ positive integers. The following is an unconditional reduction on paper:

$$\sum_{\substack{p\in I\ {\rm prime}\\p+6\ {\rm prime}}}\log p\log(p+6)=\mathfrak S X+E(X)+o(X).$$

Hence $E(X)\ge(-\mathfrak S+\epsilon)X$ along any unbounded sequence, for some fixed $\epsilon>0$, would suffice. The estimate for $E$ remains open here. Terms with $a=1$ or $b=1$ vanish identically.

## The part with small divisor product

The exact starting point is $\Lambda(n)=\sum_{u\mid n}\mu(u)\log(n/u)$. Apply it at both endpoints, retaining $(n,6)=1$. Proper prime powers give at most $O(\sqrt X\log^3 X)$ total weighted mass. Split at $uv=R$. Coprimality forces $(u,v)=1$ and $(uv,6)=1$. The constraints $u\mid n$, $v\mid n+6$, $(n,6)=1$ select two classes modulo $6uv$. Partial summation gives the contribution of $uv\le R$ as the following integral plus $O(R L^3)$:

$$\frac13\int_X^{2X}\sum_{\substack{uv\le R,\ (u,v)=1\\(uv,6)=1}}\frac{\mu(u)\mu(v)}{uv}\log(t/u)\log((t+6)/v)\,dt.$$

Each lattice count has bounded discrepancy. The weights are increasing, nonnegative and $O(L^2)$ on the interval for these $u,v$, and $\sum_{uv\le R}1\ll R\log R$.

The inner sum is $3\mathfrak S+o(1)$ uniformly in $t$. Introduce its unweighted bivariate Dirichlet series $H(s,w)/(\zeta(1+s)\zeta(1+w))$. Its local factor is $1-p^{-1-s}-p^{-1-w}$ for $p>3$ and one for $p=2,3$. The coefficients of the correction $H$ are absolutely summable even at $s=w=-\delta$ for fixed $0<\delta<1/2$. With the correction removed, all four needed sums over $uv\le U$ factor up to an arbitrary inverse power of $\log U$. To see this split into $u\le\sqrt U$ and $v\le\sqrt U$, subtract their overlap, and apply the PNT estimates
$\sum_{k\le y}\mu(k)/k=O_A(\log^{-A}y)$ and $\sum_{k\le y}\mu(k)\log k/k=-1+O_A(\log^{-A}y)$ to the long inner interval. The outer sums cost at most fixed logarithmic powers. Inserting the coefficients of $H$ by convolution preserves these errors: their indices of product above $\sqrt R$ have a power-saving absolute tail, and below that cutoff $\log U\asymp L$. Thus terms with fewer than two logarithmic derivatives vanish in the limit, and the two-derivative term gives $H(0,0)$. Finally $H(0,0)/3=3\prod_{p>3}(1-(p-1)^{-2})=\mathfrak S$. This proves the reduction.

## Which part of the signed sum can be removed

For fixed $K$, restrict $E$ to $a,b\le K$. Then $uv=n(n+6)/(ab)>R$ automatically at large $X$. For each compatible $a,b$ we have $(a,b)=(ab,6)=1$. Write $n=n_0+6abj$ in each of the permitted classes. The factors $u,v$ are two affine forms with slopes $6b,6a$, and their determinant is $6(bv-au)=36$. Their coefficients are fixed when $a,b$ are fixed. The logarithmic average of $\mu(u)\mu(v)$ on $X/\log X<n\le X$, with weight $1/n$, is $o_{a,b}(\log\log X)$ by Tao's two-point theorem. The fixed weights $\log a\log b$ do not change the saving. This conclusion applies to all $a,b\le K(X)$ for some sufficiently slowly growing $K(X)$ by diagonalization, without an effective growth rate. [Tao, The logarithmically averaged Chowla and Elliott conjectures](https://arxiv.org/abs/1509.05422)

To combine this with the main term on that logarithmic window, use a smoothly varying cutoff or partition the window into dyadic intervals and apply the short-divisor calculation by partial summation, retaining a constant cutoff on each piece. In the latter version set $R(y)=2^j/(\log 2^j)^5$ for $2^j<y\le2^{j+1}$. The lattice error estimate above applies to every initial subinterval with that same cutoff. The resulting main term is $\mathfrak S\log\log X+o(\log\log X)$. Thus on this average the remaining signed contribution only needs a strict one-sided saving over $-\mathfrak S\log\log X$, and both complementary factors cannot stay bounded. This does not supply the saving when at least one grows.

## Past the square-root cutoff in both variables

Fix a nonnegative $W\in C_c^\infty((1,2))$ of integral one and define $L_Y(n)=\sum_{u\mid n,\ u\le Y}\mu(u)\log(n/u)$. On the basis of Duke–Friedlander–Iwaniec's published Theorem 2 the following estimate holds for every fixed $0<\sigma<48/95$. Pascadi's November 2026 preprint, Theorem 1.1, extends the same argument to $0<\sigma<12/23$. For $Y=X^\sigma$,

$$\sum_{(n,6)=1}W(n/X)L_Y(n)L_Y(n+6)=\mathfrak S X+o(X).$$

In particular, in the smoothed prime-pair formula the missing terms can be restricted to $\max(u,v)>Y$, even with $Y$ strictly above $\sqrt X$. Both factors $\log a$ and $\log b$ remain present there. No squarefree assumptions on either endpoint are needed. [Duke, Friedlander and Iwaniec, Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf) · [Pascadi, Theorem 1.1 and the related determinant estimate in Corollary 1.5](https://arxiv.org/html/2611.34917v1)

Here are the details. Partition $u,v\le Y$ into $O(\log^2 X)$ boxes $u\asymp U,v\asymp V$, including cut boxes. Put $H=UV/X$. Work in residue classes modulo six for each variable, and fix $n\equiv i\pmod6$, $i\in\{1,5\}$. Writing $n=uk$, the value of $k$ lies in the single class $(-6+vj)\bar u\pmod{6v}$ where $j\equiv i\bar v\pmod6$. The Fourier phase in Poisson summation in $k$ is consequently $e(-h\bar u/v)$ times $e(hj\bar u/6)$. The second factor is constant in the two residue classes. The zero frequency is the rectangular analogue of the integral above, with the same $\mathfrak S X+o(X)$ by the one-variable PNT sums in each coordinate and the same absolutely convergent correction. Here the cutoff is the full rectangle before its partition.

For each nonzero frequency extract $X/(6UV)$. The remaining smooth factor in $u/U,v/V$ and its first derivatives, including the mixed derivative, are $O_{W,J}(L^2(1+|h|/H)^{-J})$ for every fixed $J$. This follows by rescaling the Fourier integral in $n/X$ and integrating by parts, also after differentiation. Thus ordinary partial summation permits use of the bilinear theorems with two bounded coefficient sequences, supported in intervals or residue classes. The product of their $\ell^2$ norms is $O(\sqrt{UV})$. In the published bound the remaining factor is $(|h|+UV)^{3/8}(U+V)^{11/48+\epsilon}$. The sum of the rapid-decay weights is $O(H)$ even for $H<1$; the extra $h$-growth is absorbed by increasing $J$. The prefactor $X/(UV)$ cancels $H$. The total nonzero contribution per box is therefore $\ll L^2(UV)^{7/8}(U+V)^{11/48+\epsilon}\ll Y^{95/48+o(1)}$.

For the newer preprint bound replace the bilinear estimate by $\sqrt{UV}\,Y^{11/12+o(1)}$ when $|h|\le (2Y)^{4/3}$. Beyond that range rapid decay permits the trivial bound, since $H\le Y^2/X$ and $(2Y)^{4/3}/H\gg X/Y^{2/3}$. The sum over all boxes is then $\ll Y^{23/12+o(1)}+o(X)$. Each stated exponent makes its respective error $o(X)$. This calculation covers the smoothed interval; it suffices to prove infinitude on any unbounded sequence where its weighted prime-pair count is positive.

For an independent finite check of the underlying unsmoothed split, take $X=12000$ and $R=97$. The small-product and complementary sums are approximately $-51615.463494$ and $84096.356085$. The prime-pair contribution is $32293.280556$ from 338 pairs, with $187.612035$ from other prime powers. The two sides agree within $10^{-9}$. The Poisson residue formula was also checked for all compatible $u,v$ from 2 through 80 and both values of $i$. These finite checks address the identities only.

## Unbalanced variables

An additional family of boxes in the remainder can be removed. Suppose $u\asymp U$, $v\asymp V$, $U\ge X^\epsilon$ and $V\le U^{1/2-\epsilon}$ for fixed $\epsilon>0$. Fix $a\asymp X/U$ first. Eligible $v$ have $(v,6a)=1$; for each $v$ the conditions on $u$ select two reduced classes modulo $6v$, using $au\equiv-6\pmod v$. The Möbius Bombieri–Vinogradov bound on length $O(U)$ makes the sum over these moduli of the maximum progression sums $\ll_A U/(\log U)^A$, with any fixed $A$. The maximal partial-sum version follows also by subdivision and partial summation with logarithmic savings to spare. In the version subtracting the principal-character average, that average is negligible uniformly after summing with $1/\phi(6v)$: remove the Euler factors of the modulus from $1/\zeta$, using the Möbius PNT for cofactors longer than $\sqrt U$ and a Rankin bound for the remaining modulus-supported smooth factors. For the latter one can take exponent $1/\log\log U$; the Euler-product cost is polynomial in $\log U$ even for a primorial modulus in this range. The smooth interval cutoff and the factor $\log b=\log((au+6)/v)$ cost at most $O(L)$ by partial summation. After summing $a$ with $\log a$, the entire box is $O_{A,\epsilon}(X/L^{A-2})$. The same proof applies with $u,v$ interchanged. This leaves boxes with more comparable Möbius arguments, including those where both approach the scale $X$ and at least one complementary divisor grows. [Granville and Shao, Theorem 1.1](https://arxiv.org/abs/1706.05710)

## Requiring a large prime in each complementary factor

There is an exact way to eliminate every summand for which either complementary factor is smooth. Choose fixed $\xi,\sigma>0$, $z=X^\xi$, $Y=X^\sigma$, with $\sigma+\xi<48/95$ (or $<12/23$ using Pascadi). Replace $\log a$ with

$$H_z(a)=\sum_{p^j\mid a,\ p>z}\log p=\log a_{>z}.$$

The full convolution $\mu*H_z$ is exactly $\Lambda(n)1_{P^+(n)>z}$ for $n>1$, since $H_z=1*(\Lambda 1_{P^+>z})$. Thus the target contribution from actual prime pairs is unchanged for large $X$. The new short proxy $L_{Y,z}(n)=\sum_{u\mid n,u\le Y}\mu(u)H_z(n/u)$ still has

$$\sum_{(n,6)=1}W(n/X)L_{Y,z}(n)L_{Y,z}(n+6)=\mathfrak S X+o(X).$$

Consequently the residual fixed-determinant sum can be restricted to $\max(u,v)>Y$, $P^+(a)>z$ and $P^+(b)>z$, with weights $\mu(u)\mu(v)H_z(a)H_z(b)$. Here $u,v\le(2X+6)/z$. This is a family of different reductions indexed by $\xi,\sigma$; the cutoffs must satisfy the stated sum condition.

For the proof subtract from $\log(n/u)$ the contributions of prime powers $p^j\mid n/u$ with $p\le z$. Those with $p^j>z$ have $j\ge2$ and may be discarded at a total cost $o(X)$. Indeed the number of eligible endpoints divisible by any such power is $O(Xz^{-1/2}\log X)$ by summing $1/p^j$, and pointwise the absolute product of divisor weights is $X^{o(1)}$. For the remaining correction aggregate the pair $u,p^j$ into one divisor $d=up^j\le Yz$. Its coefficient in absolute value is at most $\sum_{p^j\mid d}\log p=\log d$. The nonzero Poisson frequencies are therefore $o(X)$ by the same bilinear estimate, now at length $Yz$ in each coordinate.

Each zero-frequency term involving a correction is $o(X)$ as well. Before aggregating, fix the prime power or powers being subtracted. If one occurs on each side their base primes must differ and exceed three, and the left Möbius variable must avoid the base prime on the right, and vice versa. With one subtraction only, there is one such additional coprimality condition. The same Euler correction $H(s,w)$ from the rectangular calculation is modified at at most two primes. Its coefficients retain an absolutely convergent weighted norm uniformly in these primes: the omitted local terms have bounded geometric expansions on $\Re s,\Re w\ge-\delta$ for small fixed $\delta>0$. On a subtracted side the summand has no logarithmic derivative on the Möbius variable, so its limiting coefficient is zero with an arbitrary logarithmic saving by PNT. The outside sums $\sum_{p^j\le z}\log p/p^j=O(\log z)$ cost at most two logarithms. This establishes the main term.

For $1/2<\xi<48/95$ there is only one possible prime $p>z$ on each endpoint, with exponent one. Write $G_Y(m)=\sum_{u\mid m,u\le Y}\mu(u)$. If $n=mp$ with $p>z$ then $L_{Y,z}(n)=\log p\,G_Y(m)$, and otherwise $L_{Y,z}(n)=0$. In particular every nonprime endpoint that contributes must have $Y<m\le 2X/z$: for $1<m\le Y$ Möbius inversion gives $G_Y(m)=0$. The proportional main term still includes the cases with one or two such larger cofactors; there is no bound in this calculation that makes their sum smaller than the main term.

## Testing the equality of the two cofactors

There is another reduction with a nonnegative count and a small modulus. Choose fixed $0<\delta<1/2$, $z=X^{1/2+\delta}$, and an integer $Q\ge(\log X)^3$. Count $n\in(X,2X]$ coprime to six with $n=ap$, $n+6=bq$, both $p,q$ prime and greater than $z$, and $a\equiv b\pmod Q$. Call this number $D_Q(X)$. The larger prime is unique in each endpoint for large $X$. Then uniformly in $Q$,

$$0\le D_Q(X)-P_6(X,2X)\ll_\delta \frac{X(\log\log X)^C}{Q}$$

for an absolute constant $C$. In particular any positive lower bound on $D_Q$ exceeding this explicit error along unbounded scales forces infinitely many prime pairs. A fixed positive multiple of $X/(\log X)^2$ suffices at the stated $Q$. This replaces exact equality by congruence while keeping a nonnegative count.

To prove the bound, note $(a,b)=1$ since both endpoints are coprime to six. Thus $a=b$ is possible only when both equal one, which counts the prime pairs exactly. Let $M=(2X+6)/z$. For fixed compatible $a,b\le M$, each of the two admissible progressions modulo $6ab$ has length $\asymp X/(ab)\gg X^{2\delta}$. In its parameter the two prime cofactors exclude two residues at primes $\ell\ge5$ not dividing $ab$, and one at primes dividing $ab$. An upper-bound sieve with $D=X^\delta$ and sifting limit $X^{\delta/10}$ therefore bounds the number in the two progressions by

$$\ll_\delta \frac{X}{ab(\log X)^2}(\log\log X)^C.$$

For example, the upper-sieve remainder is $O(D\log D)$, negligible uniformly for these progression lengths. The local excess at $\ell\mid ab$ is bounded by $\prod_{5\le\ell\mid ab}(1+1/(\ell-2))\ll(\log\log X)^C$, by taking the smallest prime divisors first and using Mertens' theorem. When $b>a$ and $b\equiv a\pmod Q$, the sum of $1/b$ over such $b\le M$ is at most $(1+\log M)/Q$. Summing over $a$ with weight $1/a$ and interchanging $a,b$ proves the claim. [Ford, Sieve Methods](https://ford126.web.illinois.edu/sieve2023.pdf)

In a check at $X=10^6$, $z=X^{0.56}$, the counts $D_Q$ for $Q=17,101,521$ were 20633, 13770 and 13033. The prime-pair count was 13033. Such agreement at a finite scale supplies no lower bound at unbounded scales.

## A quantitative cancellation at small complementary factors

For the original $\log a\log b$ remainder there is an absolute $\eta>0$ for which $a,b\le (\log T)^\eta$ together contribute $o(N)$ on dyadic intervals $(N,2N]$ at all $\sqrt T\le N\le T$ outside a set of vanishing relative logarithmic measure. In this range $uv>R$ holds automatically. This strengthens the earlier fixed-cofactor cancellation.

Use $\mu(u)=\lambda(u)\mu^2(u)$ and complete multiplicativity to replace $\lambda(u)\lambda(v)$ by $\lambda(a)\lambda(b)\lambda(n)\lambda(n+6)$. Write $K=(\log T)^\eta$ and truncate the two squarefree expansions $\sum_{r^2\mid u}\mu(r)$, $\sum_{s^2\mid v}\mu(s)$ at $K^3$ and $K^6$, respectively. First replace the left expansion keeping the right indicator bounded by one. Ignoring the condition on $b$, the total error is $\ll N K(1+\log K)^3/K^3$, since the total number of multiples $n=ar^2j\le2N$ is at most $2N/(ar^2)$. Next replace the right expansion, bounding the truncated left factor by $K^3$. Its total error is $\ll NK^4(1+\log K)^3/K^6$. Every compatible surviving summand is in one of two classes modulo $6ab r^2s^2\le6K^{20}$. Tao–Teräväinen's Theorem 3.1 and Remark 3.2 for $\lambda$ give a common exceptional set outside which each such progression sum is $O(N(\log T)^{-c}/(6ab r^2s^2))$ for some absolute $c>0$, after choosing $\eta$ sufficiently small. Summing absolute errors costs $O((1+\log K)^4)$ in the stated normalization. [Tao and Teräväinen, Theorem 3.1 and Remark 3.2](https://arxiv.org/html/2512.01739v2#S3)
