# Four quadratic-residue prime factors on the shift of a prime

Let $L=\log X$, $N=X/L^2$ and $S=4\prod_{q>2}(1-(q-1)^{-2})$, with products over primes. Fix $B>0$. Take any modulus $M\le L^B$, nonprincipal quadratic character $\chi$ on its units, and residue $b$ with $(b(b-6),M)=1$ and $\chi(b)=1$. Set
$$
 S_M=\frac{S}{\varphi(M)}\prod_{q\mid M,\ q>3}\frac{q-1}{q-2}.
$$
Write $A_d$ for the number of primes $X<p\le2X$ with $m=p+6\equiv b\pmod M$, $\Omega(m)\le4$, and **every** prime factor $t$ of $m$ satisfying $t>X^d$ and $\chi(t)=1$. My paper deduction is
$$
 \liminf_{X\to\infty} A_{0.032}/(2S_M N)>0.2107,\qquad
 \liminf_{X\to\infty} A_{0.066}/(2S_M N)>0.0105.
$$
Here $M,\chi,b$ may vary in the indicated ranges. For $M=3,b=1$ the factors are all $1\pmod3$ and $2S_M=S$. In particular the third cyclotomic polynomial has a root modulo every counted shift. The count includes two-, three- and four-prime products.

## Raising the cutoff only for the nonresidues

Call primes with $\chi=1$ plus and those with $\chi=-1$ minus. First sift both to $X^d$. Keep the plus cutoff there and raise the minus cutoff to $X^u$. Buchstab's identity removes integers in order of their least remaining minus prime. For a fixed ordered list of marked minus primes, the source is still the original prime $p$, and its congruence modulo their product $a$ is $p\equiv-6\pmod a$. Include $p\equiv b-6\pmod M$ by CRT. Prime factors of $M$ never divide $m$. All marked primes exceed $X^d$. Shifts divisible by the square of a prime above that bound contribute $O(X^{1-d}+\sqrt X)$ and can be discarded, also in the expansions, since the number of large factors is bounded in terms of $d$.

Normalize the constants by $2S_MN$, with an extra $1/\varphi(a)$ for a marked prefix. At the diagonal cutoff $X^d$ the ordinary dimension-one linear sieve with remaining level $X^\theta$ gives lower and upper coefficients $e^{-\gamma}f(\theta/d)/(2d)$ and $e^{-\gamma}F(\theta/d)/(2d)$. The prime source in the fixed progression has main term $X/[\varphi(M)L]$. The primes above three outside $M$ have local density $1/(q-1)$, giving exactly the displayed normalization by Mertens' theorem. Marked primes do not affect this initial Euler product. For an upper bound with $0<\theta/d<1$, sift to a smaller cutoff first, obtaining the same coefficient $1/\theta$. [Linear sieve bounds, Matomäki and Zuniga-Alterman](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C)

Use a grid of exponents with denominator $H=2000$, $D=dH$, starting budget $998/H=0.499$. Denote lower and upper coefficients at minus cutoff $X^{i/H}$ and remaining budget $j/H$ by $l_{i,j},h_{i,j}$. For the next bin set $w_i=\tfrac12\log((i+1)/i)$ and $r=j-i-1$. For $r>0$ take
$$
 l_{i+1,j}=\max(0,l_{i,j}-w_i h_{i,r}),\qquad
 h_{i+1,j}=h_{i,j}-w_i l_{i+1,r}.
$$
For $r\le0$ use $l_{i+1,j}=0$ and $h_{i+1,j}=h_{i,j}$. Indeed the exact residual cutoff is the marked prime in the bin. The lower endpoint of the bin gives an upper estimate on survivors and the upper endpoint gives a lower estimate. Charging the entire upper endpoint against the budget is valid throughout. Prime harmonic measure on the minus class gives $w_i+o(1)$ by Siegel–Walfisz, uniformly for $M\le L^B$. The integers $j$ in each new row are evaluated in increasing order.

These estimates are used after summing the marked primes in their given bins. At each leaf the fixed progression modulus times the marked product times the sieve modulus is at most $M X^{0.499}$. Each combined modulus can arise with bounded multiplicity for fixed $d$ and grid, since all marked primes exceed $X^d$. Bombieri–Vinogradov with its maximum over reduced residues bounds the total absolute errors with arbitrary logarithmic saving. Prescribing a prefix in bins does not require an individual error estimate for that prefix. There are finitely many bins and levels. This justifies iterating the bounds, including when a lower bound is replaced by zero. [Bombieri–Vinogradov and sieve theory, Koukoulopoulos](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

## Removing the unwanted prime products

A survivor with $j$ minus prime factors and $k$ plus prime factors has even $j$, since $\chi(m)=1$. For our choices $u\ge0.35$, there are at most two minus factors. Remove $j=2$ and remove $j=0,k\ge5$. To estimate the ordinary count of such prime products, let $A_{j,k}(v)$ be the density at total normalized logarithmic size $v$, where the minus factors have size at least $u$ and plus factors at least $d$. It is the convolution of $j$ copies of $1_{t>u}/(2t)$ and $k$ copies of $1_{t>d}/(2t)$, divided by $j!k!$. Write $I_{j,k}(v)=\int_0^v A_{j,k}(t)dt$, with $I_{0,0}(v)=1_{v\ge0}$ and negative subscripts or arguments contributing zero. Then
$$
 v A_{j,k}(v)=\tfrac12 I_{j-1,k}(v-u)+\tfrac12 I_{j,k-1}(v-d).
$$
The identity distributes the sum $v$ among the factors of the convolution. The density at one gives the count in units $X/L$ by the prime number theorem on the last factor and prime reciprocal sums on the other factors. Subdividing into fixed log-exponent boxes and then refining the mesh handles ordering and dyadic boundaries. For an admissible choice of signs, the product of the unit residue classes is uniform in its coset. Imposing the single residue $b$ therefore multiplies the count by $2/\varphi(M)$. All progression prime counts used here have uniform Siegel–Walfisz estimates since every factor exceeds a fixed power of $X$.

On each such prime-product source upper-sieve $m-6$ at level $X^{1/2-\epsilon}$ and cutoff $X^{1/5}$, skipping primes dividing $6M$. Sending $\epsilon$ to zero gives the upper coefficient $4 A_{j,k}(1)$ in units $2S_M N$, since $e^{-\gamma}F(s)=2/s$ for $s$ near $5/2$. Replacing the coprime main term by the full box count divided by $\varphi(h)$ for sieve modulus $h$ costs $O(X^{1-d}\log^{O(1)}X)$ summed over $h$. Indeed a prime $t$ dividing both $m$ and $h$ exceeds $X^d$, and $\sum_{h\le X, t\mid h}1/\varphi(h)\ll (\log X)/t$. Multiplicities in the fixed-factor boxes are bounded.

For clarity, the required convolution distribution with progression restrictions follows from the multiplicative large sieve. Every removed product has at least two factors. Split them into two nonempty groups of respective sizes $Y,Z$ with $YZ\asymp X$ in dyadic boxes. Factors may be restricted to individual residue classes modulo $M$ and short multiplicative intervals. The group coefficients have divisor-function bounds and squared sums $\ll Y\log^{O(1)}X$ and $\ll Z\log^{O(1)}X$. On expanding the discrepancy by characters modulo $h$ coprime to $M$, write $h=cs$ for primitive conductor $c$. Insert the restrictions of coprimality to $s$ into the two coefficients. For conductors $c\asymp R$ the large sieve and Cauchy–Schwarz give
$$
 \ll \frac{\log^{O(1)}X}{\varphi(s)}
 \left( X/R+\sqrt{X\max(Y,Z)}+\sqrt X R\right).
$$
Here $1/\varphi(cs)\le1/[\varphi(c)\varphi(s)]$. Both groups exceed a fixed power of $X$, and $R\le X^{1/2-\epsilon}$, so this has arbitrary logarithmic saving when $R$ exceeds a sufficiently large fixed logarithmic power. Sum $1/\varphi(s)$ harmonically. For smaller nonprincipal primitive conductors use Siegel–Walfisz on one prime variable with modulus $cM$. Since $(c,M)=1$, restricting the prime to its class modulo $M$ preserves cancellation of the character modulo $c$. Primes dividing $s$ remove at most $O(\log X)$ possible values of that variable. The other factors can be summed trivially. Summing over the fixed number of factor variables, logarithmically short boxes and at most $M^{j+k}$ choices of classes costs only fixed powers of $\log X$. Products close to exponent-region boundaries can be covered from above using the corresponding ordinary density. This argument uses a classical level below one half. [Convolution distribution in the Bombieri–Vinogradov theorem, Motohashi](https://www.jstage.jst.go.jp/article/pjab1945/52/6/52_6_273/_article)

## Integer enclosures and finite check

The accompanying Python calculation uses integer floors and ceilings. On the initial linear-sieve grid it encloses the differential equations $(sF)'=f(s-1)$ above three and $(sf)'=F(s-1)$ above two, using monotonicity on each panel and normalizing both functions by $e^{-\gamma}$. The starting data are $sF(s)e^{-\gamma}=2$ up to three and $f(s)=0$ up to two. The Buchstab bin weights are bracketed by the two- and three-term alternating sums for the logarithm. In the profile integrals, an upper panel sum uses the right endpoint for the increasing numerator and the left endpoint for the denominator. [Reproducible integer certificate](ResidueSieveBounds.py)

| $d,u$ | lower for partial sift | upper ordinary density of two minus | upper ordinary density of five or more plus only | lower after subtracting four times both costs |
|---|---:|---:|---:|---:|
| $0.032,0.385$ | 1.4326049568 | 0.2108071624 | 0.0946505037 | 0.2107742924 |
| $0.060,0.360$ | 1.0322344271 | 0.2204736095 | 0.0221188365 | 0.0618646431 |
| $0.066,0.350$ | 1.0224688034 | 0.2363185940 | 0.0166544333 | 0.0105766942 |

At $X=2^{22}$, $M=3$, $d=0.066$, the counts with one, two, three and four plus factors were 22583, 22296, 7923 and 1495. An additional 199 fully split shifts had five or more factors. The partial sift admitted 9622 shifts with exactly two minus factors. Factoring the shifts in the three quadratic-residue classes $1,2,4$ modulo seven also gave exactly two minus factors on every rejected shift with a minus factor.

The same certificate, with the four-plus-factor cases also removed, gives $-0.3671122078$ in the last row. The now positive four-factor estimate leaves room for all its survivors to be composite. No verified proof of infinitude at gap six follows.
