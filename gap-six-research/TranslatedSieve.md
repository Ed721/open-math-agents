# Translations of the gap-six sieve and the distinguished interval

In the proof repository at commit 4da86d6d06511b1066cbba4f07b9b170638a19a4, the proof directory listed 27,492 entries, including steps in reductions. Matching full problem IDs with catalogue metadata gave 16,337 entries. A search on twin primes, fixed differences, prime pairs, almost primes and bounded gaps returned 52 matches under the selected expressions. I read seven of the matching proof files. Three distinctions matter here.

* The proof about half-differences of semiprime factors assumes de Polignac's conjecture. Its map from a prime pair to the product works at gap six, but its infinitude hypothesis is precisely where the missing existence information enters. [A198512 proof](https://github.com/lefttosolve2/open-math-agents/blob/4da86d6d06511b1066cbba4f07b9b170638a19a4/proofs/oeis-a198512.lean)
* The prime-quadruplet proof treats quadruplets starting at a special semiprime minus four. Its argument modulo three restricts that parametrization. It gives no unbounded family of quadruplets. [A136162 proof](https://github.com/lefttosolve2/open-math-agents/blob/4da86d6d06511b1066cbba4f07b9b170638a19a4/proofs/oeis-a136162.lean)
* The sieve proof converts divisibility of $6n\pm1$ to two excluded residue classes at each prime above three. This is a finite arithmetic equivalence. Its analogue for $n,n+6$ leads to the estimate below. [Counting twin primes with a sieve-like algorithm](https://github.com/lefttosolve2/open-math-agents/blob/4da86d6d06511b1066cbba4f07b9b170638a19a4/proofs/mo-402208.lean)

## A single large-prime translation works for all small-prime translations with high probability

Let $X$ tend to infinity, $L=\log X$ and $y=\lfloor\sqrt{2X+6}\rfloor$. At every prime $p\le y$ delete integers congruent to $a_p$ or $a_p-6\bmod p$. The number of distinct deleted classes $\nu_p$ is one at two and three and two elsewhere. With all $a_p=0$, survivors in $(X,2X]$ are exactly the smaller members of genuine prime pairs six apart.

Let $\beta_2$ denote the dimension-two lower sieve limit for the Diamond–Halberstam–Richert sieve, approximately $4.26645$. Fix $B>\beta_2$, for example $B=5$, and let $H=\lfloor L^B\rfloor$. Choose
$$
 1/B<\delta<\min(1/\beta_2,1-2/B),\qquad z=H^\delta.
$$
Choose the $a_p$ independently and uniformly for $z<p\le y$. With probability tending to one, **every** assignment of $a_p$ for $p\le z$ and **every** interval of $H$ consecutive integers in $[X,2X]$ leaves at least $c_{B,\delta}H/L^2$ survivors. This assertion is about random translations at the large primes. It grants full freedom to keep the actual translations at every small prime. [Franze, Table 1 for dimension-two sieve limits](https://arxiv.org/pdf/1012.3809)

First fix an interval and the small-prime assignments. Its surviving set $A$ at $z$ has size between constant multiples of $H/(\log H)^2$. For a squarefree modulus $d$ made of sieving primes, the residue-count remainder has absolute value at most $\prod_{p\mid d}\nu_p$. Thus level $H^{1-\epsilon}$ is available. The dimension-two lower sieve has positive coefficient for $(1-\epsilon)/\delta>\beta_2$, and the local product has size comparable to $(\log z)^{-2}$. The upper sieve gives the matching order. Both bounds are uniform in the assignments and interval location.

Next expose the phases $z<p\le H+6$. The expected remaining count is $|A|\prod(1-2/p)\asymp_\delta |A|$. For $p\le\sqrt H$, changing its phase can change the count by at most $C_\delta H/[p(\log H)^2]$. Indeed each of the at most four affected classes gives a progression of length $O(H/p)$, in which the already fixed small-prime conditions again exclude $\nu_\ell$ classes per prime $\ell$. A dimension-two upper sieve to $H^{\min(\delta/2,1/100)}$ at level $H^{1/4}$ proves the bound since the progression length is at least of order $\sqrt H$. Above $\sqrt H$ use $4(H/p+1)$. The sum of the squared bounds is
$$
 \ll_\delta \frac{H^2}{z(\log H)^5}+H^{3/2}
 \ll_\delta \frac{H^2}{z(\log H)^5}.
$$
Here $\sum_{p>z}1/p^2\ll1/(z\log z)$. The bounded-differences inequality shows that the probability of falling below half the expectation is at most $\exp(-c_\delta z\log H)$.

For the remaining primes $p>H+6$, keep the larger of the two classes of survivors defined by the parity of $\lfloor n/6\rfloor$. Within that class no two candidates differ by six. The two forbidden phases for each candidate are now disjoint from those for every other candidate in the class, since all differences in absolute value are below $p$. At a given prime the random phase can therefore remove at most one of these candidates. The final survival indicators are negatively associated. For completeness, the indicators of deletion at one prime have at most one nonzero entry. For increasing functions of disjoint coordinate blocks their covariance is the negative product of the expected increments over the value at zero. Complementation preserves negative association because the same covariance inequality holds for two decreasing functions. Independent concatenations preserve it by conditioning, and taking products of the surviving indicators over primes uses disjoint coordinate blocks, one for each candidate. Hence the usual lower-tail Chernoff bound follows by multiplying the expectations of the decreasing factors $\exp(-t1_{\rm survives})$.

On success of the previous stage this color class has expected final size $\gg_\delta H/L^2$, by Mertens' product over $(H+6,y]$. Its probability of losing half this expectation is at most $\exp(-c_\delta H/L^2)$. Finally there are at most $2X+1$ interval starts and $\prod_{p\le z}p=\exp(O(z))$ small-prime assignments. The sum of their failure probabilities tends to zero, since $B\delta>1$ and $B-2>\max(1,B\delta)$. Independence between different intervals is unnecessary.

## Why this does not force the actual phase

CRT identifies the random tail with a translate modulo $M=\prod_{z<p\le y}p$. The required tail is the particular class zero. Even after fixing only the tail, that single class has probability $1/M=\exp(-(1+o(1))y)$. The preceding bound on the exceptional probability is much larger. For the true phase, proving that even one interval on unbounded scales has a survivor remains open. This distinction is also present in the paired Jacobsthal formulation of prescribed prime gaps. [Ziller and Morack](https://arxiv.org/abs/1706.00317)

For a direct finite test I selected the longest empty interval between adjacent gap-six pair starts in $[100000,10^6]$. It was $[871022,871642]$, of length 621. Exactly 47 positions survive the genuine primes through 19. With those phases fixed and uniform phases at the primes from 23 through 933, the mean final count is $10.63955$ and its variance is $8.34392$. These numbers use the local product, not a simulation fit. For positions separated by $h$, their joint survival probability is $\prod_{19<p\le933}(1-\#(\{0,6,h,h+6\}\bmod p)/p)$, where the cardinality counts distinct residues of all four integers. Summing over ordered pairs of the 47 positions gives the second moment. Cauchy–Schwarz gives a probability above $0.9313$ of a nonempty interval. In 3,000 independent simulations every translated interval was nonempty. The actual phase gave zero. This finite interval was deliberately selected to test the inference from a typical translate to a prescribed translate.

## Measuring depletion at the actual residues

For any finite interval of starts, let $U_r,V_r$ be the counts for which respectively $n,n+6$ have no prime divisor at most $r$. Let $C_r$ count their intersection. For each prime $p$ after a starting cutoff $z$, let $p^-$ denote the stage just before processing $p$ and put $f_p=(U_p/U_{p^-})(V_p/V_{p^-})$. Provided the denominators are positive, telescoping gives the exact identity
$$
 C_y=C_z\frac{U_yV_y}{U_zV_z}
      -\sum_{z<p\le y}(C_{p^-}f_p-C_p)\prod_{p<q\le y}f_q .
$$
This uses ordinary deterministic divisibility throughout. On the deliberately empty interval above, the one-coordinate counts both fall from 105 to 33. The first term is $47(33/105)^2=4.64245$ to five decimal places. The charges therefore sum to $4.64245$. The largest individual weighted charges are about $0.648,0.631,0.513,0.506$ at $487,181,331,89$, respectively. A direct removal of multiples verified the identity on this example and on four dyadic intervals.

## A one-sided test on actual shifted primes

Fix $1/4<\delta<2/7$, $L=\log X$, $N=X/L^2$, $z=X^\delta$, $y=\lfloor\sqrt{2X+6}\rfloor$. Write $P^-(m)$ for the smallest prime factor. Let $A$ consist of $m=p+6$ with $p$ prime in $(X,2X]$ and $P^-(m)>z$. For $m\in A$ put $K(m)=\sum_{z<r\le y,\ r\text{ prime}}1_{r\mid m}$. Each composite has $K\ge1$ and each prime has $K=0$, for large $X$. Thus the number of prime pairs is at least $|A|-\sum_AK$. A mean less than one for arbitrarily large $X$ suffices.

There are $\gg_\delta N$ elements of $A$ for all sufficiently large $X$. In the well-factorable lower linear sieve the level $X^{4/7-\epsilon}$ for primes with fixed residue $-6$ permits $s=(4/7-\epsilon)/\delta>2$. The density at each prime $r>3$ is $1/(r-1)$, and the two smaller primes can be omitted. In units of $\mathfrak S N$ with $\mathfrak S=4\prod_{r>2}(1-(r-1)^{-2})$ over primes, the limiting standard lower-sieve coefficient is
$$
 B(\delta)=\frac{2}{4/7}\log\left(\frac{4/7}{\delta}-1\right).
$$
This follows by taking the sieve parameters successively small in $e^{-\gamma} f(s)/\delta$, where $f(s)=2e^\gamma\log(s-1)/s$ in this range. [Pascadi, §5.2, including the distinction between the levels for the two signs](https://arxiv.org/html/2505.00653v2#S5.SS2)

There is a calculable unconditional benchmark for $K$. Sample uniformly from **all** $z$-rough integers in $(X+6,2X+6]$. They have at most three prime factors counted with multiplicity. In units $X/L$ the asymptotic counts with one, two and three prime factors respectively are
$$
 1,\qquad S_2=\log((1-\delta)/\delta),\qquad
 S_3=\frac13\int_\delta^{1-2\delta}
 \frac{\log((1-a-\delta)/\delta)}{a(1-a)}\,da .
$$
Indeed, sum the prime number theorem for the last factor with the preceding factors fixed, then use partial summation for those factors. Using all ordered factorizations gives $1/k!$ times the integral of $1/(a_1\cdots a_k)$ on $a_i\ge\delta$, $\sum a_i=1$, in the first $k-1$ coordinates. The moving dyadic boundaries introduce only $o(X/L)$ error, by first restricting away from the simplex boundary and then letting that restriction shrink. Repetitions of a prime exceeding $z$ affect $O(X/z+\sqrt X)$ integers. A semiprime contributes one to $K$ except when both factors are within fixed multiples of $\sqrt X$, which costs $O(X/L^2)$ by counting prime pairs in that range. Every squarefree triple contributes three because $2X^{1-2\delta}+6X^{-2\delta}<y$ eventually. Consequently the unshifted mean tends to $(S_2+3S_3)/(1+S_2+S_3)$.

At $\delta=0.28$ this mean is approximately $0.559384$. If there were only finitely many sexy prime pairs, the conditional mean among $A$ would eventually exceed the unshifted mean by at least $0.440615$ in the limit inferior. A uniform upper bound by $1.78$ times the unshifted mean on an unbounded sequence of scales would suffice for infinitude. I do not have such a comparison.

The constants explain a limitation of trying to prove it with two independent bounds. Even granting the heuristic value $\sum_A K\sim(S_2+3S_3)\mathfrak S N$ for the numerator, the standard lower sieve coefficient for the denominator is too small throughout this range. It satisfies $B(\delta)\le(7/2)\log(9/7)<0.880$, whereas $S_2+3S_3\ge\log(5/2)>0.916$. This only rules out that particular combination of estimates.

The following checks used the entire dyadic interval in each row, with $\delta=0.28$. In both populations each prime divisor in the prescribed band is counted once. Rounded decimals and the finite data do not give an asymptotic estimate for the shifted population.

| $X$ | $\sum K$ / sample size, all rough integers | $\sum K$ / sample size, shifted primes in $A$ | actual prime pairs |
|---:|---:|---:|---:|
| $2^{16}$ | 6457 / 11209 | 1550 / 2603 | 1291 |
| $2^{20}$ | 83165 / 145385 | 15623 / 27008 | 13569 |
| $2^{24}$ | 1153292 / 1977984 | 179891 / 307393 | 152839 |
| $2^{25}$ | 2238908 / 3818258 | 335010 / 569888 | 282165 |

## An unconditional estimate with an earlier small-prime cutoff

The same medium-prime count admits a comparison on **actual shifted primes** if we stop the initial sieve earlier. Fix $0<\delta<1/2$, choose $0<\alpha<\min(1/100,\delta/10)$, and set $A_\alpha=\{p+6:X<p\le2X,\ p\text{ prime},\ P^-(p+6)>X^\alpha\}$. Keep the original definition of $K$ with lower endpoint $X^\delta$. For all sufficiently small fixed $\alpha$,
$$
 \frac{1}{|A_\alpha|}\sum_{m\in A_\alpha}K(m)
 = \log\frac{1}{2\delta}+O_\delta(\alpha)+o_{\alpha,\delta}(1)
 \qquad(X\to\infty).
$$
At $\delta=0.28$ the limiting mean as $\alpha\downarrow0$ is $\log(25/14)\approx0.57982$. Therefore an asymptotic lower proportion of at least $1-\log(25/14)-O(\alpha)$ of these shifted primes has no prime divisor of its shifted value in the whole medium range. If such a shifted value is composite, its least factor must be in the remaining open band $(X^\alpha,X^\delta]$.

To prove the estimate, let $M=(\pi(2X)-\pi(X))\prod_{3<\ell\le X^\alpha}(1-1/(\ell-1))$, with the product over primes. The dimension-one fundamental lemma at level $X^{2/5}$ and Bombieri–Vinogradov give $|A_\alpha|/M=1+O(\exp(-c/\alpha))+o_\alpha(1)$. Also $M\asymp X/(\alpha L^2)$ with absolute limiting constants. Partition the exponents of medium primes $r$ into bands $1/2-(j+1)\alpha<\log r/L\le1/2-j\alpha$, clipping at $\delta$. For $j\ge j_0$ with a sufficiently large absolute $j_0$, use upper and lower linear sieves on the sequence $r\mid p+6$ with small-prime cutoff $X^\alpha$ and level $D_j=X^{j\alpha/2}$. The main terms bracket $M\sum_r1/(r-1)$ with relative error $O(e^{-cj})+o_{\alpha,\delta}(1)$, where an additive $o_{\alpha,\delta}(M)$ is enough for each band. The modular remainder summed over $r,d$ is $o_{\alpha,\delta}(M)$ by Bombieri–Vinogradov since $rd\le X^{1/2-j\alpha/2}$. Here $d$ has only prime factors below $X^\alpha$ and each modulus $rd$ has just one allowed representation. The fixed residue is $-6$ and all moduli are coprime to six. Each reciprocal-prime band has mass $O_\delta(\alpha)+o(1)$ by Mertens' theorem. Summing its exponentially decaying error costs $O_\delta(\alpha)M+o_{\alpha,\delta}(M)$. [Ford, sieve lecture notes](https://ford126.web.illinois.edu/sieve2023.pdf)

For the top $j_0$ bands, including the short extension to $y$, fix $r$ and write $p+6=ru$. Sieve $u$ to $X^\alpha$ and $ru-6$ to $X^{1/100}$. In the interval for $u$ of length $X/r\gg\sqrt X$, each prime cuts out at most two classes, with two distinct classes at $3<\ell\le X^\alpha$ and one above that cutoff. For sufficiently small fixed $\alpha$ these $r$ exceed $X^{1/100}$. An upper sieve of dimension at most two at level $X^{1/4}$ bounds the count by $O(X/(r\alpha L^2))$. The constant is absolute because the sieve dimension bound is uniform and the two local products respectively cost one factor of $1/(\alpha L)$ and one of $1/L$. The CRT remainders sum to $O(X^{1/4}L^{O(1)})$ per $r$, which is absorbed in the bound. The top bands have total reciprocal mass $O_\delta(\alpha)+o(1)$. This treats both their predicted and their actual contributions within that error, and the reciprocal mass of the full range tends to $\log(1/(2\delta))$.

This proof takes $\alpha$ small in terms of $\delta$ and then lets $X$ increase. It leaves the prime factors between the two cutoffs uncontrolled. The deterministic implication at coincident cutoffs is recorded in GapSixBand.lean and passed the Lean kernel with only propext, Classical.choice and Quot.sound.
