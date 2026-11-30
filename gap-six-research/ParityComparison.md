# A prime-free comparison for parity on shifted-prime divisor classes

Let $L=\log X$ and consider integers $X<m\le2X$. For each fixed $\epsilon>0$ there is a nonnegative weight $A_X(m)$ that vanishes at every prime in this interval and satisfies the following estimates for any fixed $N>0$, uniformly for $(d,6)=1$ and $d\le X^{1-\epsilon}$. Put $Y=\exp((\log L)^2)$, $Z=X^{1/(\log L)^2}$ and let $I$ be the primes in $(Y,Z]$. Then
$$\sum_{d\mid m}A_X(m)=\frac{X}{\phi(d)}(1+O_{\epsilon,N}(L^{-N})),$$
$$\sum_{d\mid m}\lambda(m)A_X(m)=\frac{X}{\phi(d)}
\left(-c\,1_{\{\exists q\in I:q\mid d\}}+O_{\epsilon,N}(L^{-N})\right),$$
where $c\asymp(\log L)^4/L$. Both sums run over the stated interval. The first formula reproduces the divisibility densities for $m=p+6$ with the counting measure scaled to have mass $X$. The second gives arbitrary logarithmic savings on the unconditioned sum and on all $d\le Y$. The construction tests information from divisibility at the right endpoint.

Take $C=\prod_{q>3}(1+1/(q(q-2)))$ and
$$g(m)=\frac{3}{C}1_{(m,6)=1}\prod_{\substack{q\mid m\\q>3}}\frac{q-1}{q-2},\quad
V=\prod_{q\in I}\left(1-\frac1{q-1}\right),\quad c=\frac{V}{1-V}.$$
Let $h(m)=1$ when no $q\in I$ divides $m$ and $h(m)=-c$ otherwise. Set $A_X=g(1+\lambda h)$. Mertens' product estimate gives $V\asymp\log Y/\log Z=(\log L)^4/L$, so eventually $0<c<1$. Every prime in the interval exceeds $Z$ and has $\lambda=-1$. It receives zero weight.

To compute the base sums, write $m=dv$. Apart from $g(d)1_{(v,6)=1}$ the remaining factor in $g(dv)$ is the sum over $b\mid v$ coprime to $6d$ of $u(b)=\mu^2(b)\prod_{q\mid b}1/(q-2)$. The series $\sum_{(b,6)=1}|u(b)|/\sqrt b$ converges. Put $T=X/d$. Truncation at $\sqrt T$ costs $O(g(d)T^{3/4})$ by counting multiples of $b$ up to $2T$, and the same bound applies to the main-term tail. For smaller $b$, elementary counting with $(v,6)=1$ gives the base main term. The Euler factor for a divisor $q^a\|d$ relative to the unrestricted base measure is
$$q^{-a}\frac{(q-1)/(q-2)}{1+1/(q(q-2))}=\frac1{\phi(q^a)}.$$
The factor $3/C$ gives unrestricted mean one. In the $\lambda$-twisted sum complete multiplicativity reduces the inner sums to the ordinary prime-number-theorem bound for $\lambda$ on lengths $\ge\sqrt T$, with coprimality to 6 handled by inclusion–exclusion. Thus the base twisted main term is zero with arbitrary fixed log saving. These estimates are uniform because $T\ge X^\epsilon$ and $g(d)/d\ll1/\phi(d)$, by the convergent product of the residual local factors.

For $d$ avoiding the block, insert the indicator of no block prime by the two consecutive Bonferroni polynomials of degrees $J,J+1$ with $J=\lceil C_N\log L\rceil$. The additional factor $e$ in the modulus is at most $Z^{J+1}=X^{o(1)}$ and coprime to $d$. The sum of the relative reciprocal totients is $\ll L$ over the full block. The unsigned cost of the next homogeneous term in the main density is bounded by
$$\frac{(\sum_{q\in I}1/(q-1))^{J+1}}{(J+1)!}\ll L^{-N-3}$$
for $C_N$ large. This unsigned term also bounds the signed truncation error. It follows that the masked base sum has main density $V/\phi(d)$ and its $\lambda$ twist has zero main density. For $d$ hitting the block the mask vanishes. Since $h=(1+c)1_{\{\text{no block prime}\}}-c$, the two asserted formulas follow.

For the centered sum $G(m)=\sum_{d\mid m}\lambda(d)(\log(\sqrt m/d))_+$ this model also satisfies
$$\sum_{X<m\le2X}(1-\lambda(m))A_X(m)G(m)\ll_N X L^{-N}.$$
Indeed the exact identity with $F(m)=\sum_{t^2\mid m}\Lambda(m/t^2)$ reduces matters to squares and $m=q^{2a+1}t^2$ for $q$ prime. Squares and $q^3t^2$ have $O(\sqrt X)$ possibilities. For $m=qt^2$ of odd parity, a block prime must divide $m$ for $A_X$ to be nonzero. If it divides $t$, sum $O(X/t^2+1)$ over $Y<t\le\sqrt{2X}$. If it is $q$, the count is $O(\sqrt{XZ})$ by summing over $q\le Z$. The factor $F\le\log m$ and $g(m)\ll(\log L)^{O(1)}$ are harmless. The same bound holds with any extra roughness restriction by nonnegativity on the odd-parity support. Thus very small parity discrepancies before conditioning on roughness can coexist with zero prime mass. A parity estimate inside the rough classes is a different input.

A finite arithmetic check using $100000<m\le200000$ and block primes $5$ through $47$ gave $c\approx0.58158$. Every one of the 8,392 primes received zero weight. The observed signed-to-ordinary ratios for $d=1,5,13,53,55,101$ were respectively $-0.0021,-0.5712,-0.5672,-0.0054,-0.6072,0.0114$. The model main ratios for those classes are $0,-c,-c,0,-c,0$.

For $w=X^\delta$ with fixed $0<\delta<1/2$, one can compute the semiprime contribution to $G$ in this comparison exactly to leading order. The block lies below $w$, so every rough semiprime $qr$ with distinct factors has $A_X(qr)=2g(qr)=(2+o(1))S$, where $S=3/C=4\prod_{\ell>2}(1-(\ell-1)^{-2})$. Its centered weight is $\log\min(q,r)$. Therefore
$$X^{-1}\sum_{\substack{X<qr\le2X\\w<q<r\ {\rm prime}}}A_X(qr)G(qr)
\ \longrightarrow\ 2S\log(2(1-\delta)).$$
For $q\le\sqrt X$ count the primes $X/q<r\le2X/q$ by the prime number theorem, uniformly since $X/q\ge\sqrt X$. The remaining range $\sqrt X<q\le\sqrt{2X}$ contributes $O(X/\log X)$ before normalization. Partial summation over $q$ yields $\int_\delta^{1/2}dt/(1-t)$. Thus for $\delta<1-\sqrt e/2$ the semiprimes alone exceed $S X$ in this comparison. An upper bound on that part strong enough for the genuine sequence must use information beyond the displayed ordinary divisibility densities.
