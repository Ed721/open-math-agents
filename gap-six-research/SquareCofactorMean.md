# A centered Liouville divisor sum at the square-root cutoff

Let $L=\log X$, $M_X=\operatorname{Li}(2X)-\operatorname{Li}(X)$ and $m=p+6$ for $X<p\le2X$ prime. Put $\lambda(n)=(-1)^{\Omega(n)}$ and take $w=(\log X)^B$ for any fixed $B>0$. A superscript $*$ on a sum over $p$ requires $m$ to have no prime divisor at most $w$. Define
$$G(m)=\sum_{d\mid m,\ d\le\sqrt m}\lambda(d)\log(\sqrt m/d),\quad
J_6(X)=\sum_{X<p\le2X,\ p+6\ {\rm prime}}\log(p+6).$$
Write $\mathfrak S_6=4\prod_{q>2}(1-(q-1)^{-2})$ and
$$R_w=\prod_{q>\max(w,3)}\left(1+\frac{1}{(q+1)(q-2)}\right).$$
Here and below $q$ in Euler products is prime. I obtain the following paper estimates:
$$\sum_p^*G(m)=\mathfrak S_6 R_w M_X+o(X/L),\qquad
J_6(X)=\mathfrak S_6 M_X-\sum_p^*\lambda(m)G(m)+o(X/L).$$
In particular, if the signed sum divided by $M_X$ has liminf strictly below $\mathfrak S_6$, there are infinitely many gap-six pairs. If there are only finitely many pairs, the signed sum and the ordinary sum have the same leading term. Evaluating the ordinary sum is an unconditional step. I have no strict upper bound of the required size for the signed sum.

## Squares and the complementary divisors

Let $F(m)=\sum_{t^2\mid m}\Lambda(m/t^2)$. Since $\lambda*1$ is the square indicator and $1*\Lambda=\log$, $F=\lambda*\log$. Pairing $d$ with $m/d$ gives the exact identity
$$F(m)=(1-\lambda(m))G(m)+\tfrac12\log m\,1_{\{m\ {\rm square}\}}.$$
The sign is important. On an odd-parity shift $G$ is nonnegative. Its only nonzero values there come from a prime times a square.

In the weighted prime sum, the $t=1$ term with $m$ prime contributes $J_6(X)$. Cases with $m/t^2$ a proper prime power have either $m$ square or $m=q^3 b^2$. There are $O(\sqrt X)$ possibilities, using $\sum_q q^{-3/2}<\infty$. Their total weight is $O(\sqrt X L)$ since $F(m)\le \log m$: on a square it is half the logarithm, and on a nonsquare with squarefree part $q$ it is $(1+\lfloor v_q(m)/2\rfloor)\log q$.

For the other terms, $m=t^2 q$ with $q$ prime and $t>1$ having no prime factor $\le w$. For $t\le X^{1/8}$ the dimension-two upper sieve on $q,t^2q-6$ gives
$$\#\{q\}\ll\frac{X}{t^2 L^2}\prod_{\ell\mid t}\frac{\ell-1}{\ell-2}.$$
Primes dividing $t$ remove only one residue class, the other primes greater than three remove two, and $X/t^2\ge X^{3/4}$. The harmonic sum of these factors times $1/t^2$ for the allowed $t>1$ is at most $R_w-1\ll 1/(w\log w)$. For larger $t$ direct summation of $O(X/t^2+1)$ suffices. Consequently
$$0\le \sum_p^* F(m)-J_6(X)\ll \frac{X}{Lw\log w}+X^{7/8}L.$$

## Evaluating the ordinary mean at the center

Set $P=\prod_{3<q\le w}q$. The two excluded primes never divide $m$ here. Divisors $d$ in $G$ may be restricted to $(d,6P)=1$. Write each logarithmic weight as
$$\log(\sqrt m/d)_+=\int_1^{\sqrt{2X+6}}1_{\{d\le t,\ p\ge t^2-6\}}\,\frac{dt}{t}.$$
At each $t$ the prime interval has common endpoints $2X$ and $\max(X,t^2-6)$ for every modulus. Endpoint equality at a single value of $t$ is immaterial.

Use the two consecutive Bonferroni bounds for $1_{(m,P)=1}$, summing over $e\mid P$ with at most $J$ or $J+1$ prime factors, $J=\lceil C\log L\rceil$. The difference is majorized by the sum of divisibility indicators with $J+1$ factors. Both bounds are valid with signed $\lambda(d)$ by bounding the difference in absolute value. The condition on the prime is $p\equiv-6\bmod de$. Each modulus $k=de$ has a unique decomposition here, because $d$ has no prime divisor at most $w$ and $e$ has only such divisors. Thus the coefficients at fixed $t$ are bounded by one for each of the two sums and the difference bound.

All moduli are at most $Y=\sqrt{2X+6}\,w^{J+1}$, with $\log(Y/\sqrt X)=O_B((\log L)^2)$. Up to $\sqrt X/L^C$ use Bombieri–Vinogradov, choosing $C$ large enough for arbitrary fixed logarithmic saving. For the rest, partition into $O_B((\log L)^2)$ dyadic intervals. On each, the fixed-residue theorem of Bombieri, Friedlander and Iwaniec gives total absolute error in the prime counts $O_B(X(\log L)^{O(1)}/L^3)$, uniformly when either endpoint is in $[X,2X]$. Indeed the excess of $\log Q/\log x$ over $1/2$ in absolute value is $O_B((\log L)^2/L)$, and the sum of $1/\phi(k)$ on a dyadic interval is bounded. Integrating costs $O(L)$, still leaving $o(X/L)$ in total. This fixed-residue bound is stronger in the transition region than a trivial count of the divisors there. [BFI theorem, precise interval statement in Fiorilli, Theorem 1.2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6F019883E34D9946AFD27A30A4061440/S0008414X00009342a.pdf/on_a_theorem_of_bombieri_friedlander_and_iwaniec.pdf)

In the model the moduli contribute $1/\phi(de)=1/(\phi(d)\phi(e))$. The gap between either truncated $e$ sum and $V(w)=\prod_{3<q\le w}(1-1/(q-1))$ is at most $(\sum_{3<q\le w}1/(q-1))^{J+1}/(J+1)!$, smaller than any fixed inverse power of $L$ for large $X$. Summing $1/\phi(d)$ and integrating each cost $O(L)$. The resulting model for the ordinary mean is
$$V(w)\int_X^{2X}\frac{dv}{\log v}\sum_{d\le\sqrt{v+6},\ (d,6P)=1}
 \frac{\lambda(d)}{\phi(d)}\log\frac{\sqrt{v+6}}{d}.$$
Replacing the model prime measure by $dv/\log v$ uses the prime number theorem with arbitrary logarithmic savings and partial summation, with the positive absolute majorant for the variation costing at most $O(L^2)$.

For the inner sum, write $\sum_{(d,6P)=1}\lambda(d)d^{-s}/\phi(d)=H_w(s)/\zeta(1+s)$. Each local factor of $H_w$ at a prime $q\le\max(w,3)$ is $(1-q^{-1-s})^{-1}$ for $w\ge3$. Above $w$ its linear coefficient is $O(q^{-2})$ and the higher terms are absolutely summable at $\operatorname{Re}s=-1/\log w$ for large $w$. The series of absolute coefficients there is at most a fixed power of $\log w$: for small primes use $q^{1/\log w}\le e$, Mertens' estimate, and bound the finitely many initial factors directly. Rankin's bound therefore makes its coefficient tail past $X^{1/8}$ smaller than any inverse power of $L$. Convolve with $\sum_{n\le y}\mu(n)\log(y/n)/n=1+O_A((\log y)^{-A})$, the standard prime-number-theorem estimate obtained by partial summation at the simple zero of $1/\zeta(1+s)$. The main inner sum is $H_w(0)+O_A(L^{-A})$ uniformly in $v$.

For $q>w$ the unsieved local series at zero is $1-q/(q^2-1)$. Its ratio to $1-1/(q-1)$ is $1+1/((q+1)(q-2))$. Including the primes at most $w$ yields $V(w)H_w(0)=\mathfrak S_6 R_w$. Since $R_w\to1$, this proves both estimates above.

A numerical check for $100000<p\le200000$ evaluated the full divisor convolution, the centered sum, and the parity identity independently term by term. At $w=37$ the ordinary centered sum was $17927.152$, the signed sum was $-4119.743$, and the square correction was $23.534$. The resulting full convolution was $22070.429$ compared with $21983.691$ from true prime pairs. This finite interval checks the algebra and does not supply the missing asymptotic sign estimate.

## Moving the unestimated part past the center

The same calculation reaches past the square-root cutoff by a subpower factor. Fix $0<\alpha<1/2$, set $T=L^\alpha$, and put $u=\tfrac12\log m$. Replace $G$ by $G_T(m)=\sum_{d\mid m}\lambda(d)(u+T-\log d)_+$. In the proof the layer variable now extends to $e^T\sqrt{2X+6}$ and the lower endpoint for $p$ becomes $\max(X,e^{-2T}t^2-6)$. For moduli above $\sqrt X/L^C$, $d$ is at least $\sqrt X\exp(-O_B((\log L)^2))$ because $e\le w^{J+1}$. These moduli occur in only $O(T+(\log L)^2)$ dyadic boxes and over a logarithmic layer interval of length $O(T+(\log L)^2)$. The cost of the fixed-residue estimate on one box at one layer is $O_B(X(T+(\log L)^2)^2/L^3)$. The total is $O_B(X(T+(\log L)^2)^4/L^3)=o(X/L)$. The smaller moduli and the Euler-series computation are unchanged in substance: $\log(e^T\sqrt{v+6})$ is still comparable with $L$. In particular $\sum_p^*G_T(m)=\mathfrak S_6R_wM_X+o(X/L)$.

Writing $D_T(m)=\sum_{d\mid m}\lambda(d)(\log d-u-T)_+$ gives the exact difference $G_T-D_T=F+(T-u)1_{\{m\ {\rm square}\}}$. Hence
$$J_6(X)=\mathfrak S_6M_X-\sum_p^*D_T(p+6)+o(X/L).$$
Only divisors exceeding $\sqrt{p+6}\exp((\log X)^\alpha)$ occur in this remaining sum. For example $\alpha=1/3$ gives a fixed explicit cutoff. The estimate uses the vanishing logarithmic weight at that cutoff.
