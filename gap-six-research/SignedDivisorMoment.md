# A signed divisor sum on the two residue classes separated by six

For a real quadratic character $\chi$, on integers $m>1$ with $\chi(m)=-1$ put
$$
 D(m)=\sum_{d\mid m,\ d<\sqrt m}\chi(d)
             \frac{\log(m/d^2)}{\log m}.
$$
Then $D(m)\ge0$, and **$D(m)=1$ if and only if $m$ is prime**, including on nonsquarefree inputs. To see this, differentiate $\prod_{q^a\Vert m}\sum_{j=0}^a\chi(q)^j q^{js}$ at $s=0$. By complementing divisors the negative derivative is exactly $D(m)\log m$. If more than one prime with $\chi(q)=-1$ has odd exponent, the derivative is zero. Otherwise write $r$ for the unique such prime, $v$ for its exponent and $b$ for the part of $m$ supported on primes with $\chi(q)=1$. The result is
$$
 D(m)=c\frac{\log r}{\log m},\qquad c=\frac{v+1}{2}\tau(b).
$$
If $D=1$ then $m=r^c$, hence $b=1$ and $v=c=(v+1)/2$, giving $v=1$.

For $0<\epsilon\le1/(10\log X)$ the number of **all composite integers** $X<m\le 2X$ with $0<|D(m)-1|\le\epsilon$ (where $D$ is defined) is $O(\epsilon X\log X\log\log(3X))$. Indeed $r^c\asymp X$ and the integer $m/r$ differs from the integer $r^{c-1}$ by at most $C\epsilon X\log X/r$. There are at most twice this bound possible nonzero differences, even when the bound is less than one. For any $r$ only $O(1)$ choices of $c$ put $r^c$ in this fixed-ratio dyad. The prime reciprocal sum proves the estimate. Thus the window $|D-1|\le(\log X)^{-4}$ has $o(X/\log^2 X)$ composite leakage without any roughness requirement. Taking $\chi$ modulo four, every gap-six pair has exactly one endpoint $m\equiv3\pmod4$. Testing both $p+6$ and $p-6$ from primes $p\equiv1\pmod4$ gives the full pair count at this additive precision, up to a bounded endpoint correction.

## Positive density on the scale of prime pairs with one large nonresidue factor

Now take $\chi$ modulo three. Put $L=\log X$, $N=X/L^2$, $S=4\prod_{q>2}(1-(q-1)^{-2})$. Call class $1$ split and class $2$ inert. Let $C$ count primes $X<p\le2X$, $p\equiv2\pmod3$, with
$$
 p+6=r a,\qquad r>X^{0.505}\text{ an inert prime},
 \qquad \Omega(a)\le5,\qquad
 q\mid a\ \Longrightarrow\ q>X^{0.005},\quad q\text{ split}
$$
in the last implication for prime $q$. My paper bound is $\liminf C/(SN)>0.0935$. It includes $a=1$. On this set $r>\sqrt m$ for large $X$, every divisor below $\sqrt m$ is a divisor of $a$, and
$$
 D(m)=\tau(a)\log r/\log m.
$$
A composite has $D(m)\ge1.01-o(1)$. Every divisor needed in this formula is below $X^{0.496}$ for sufficiently large $X$, because $a\le(2X+6)/X^{0.505}$. In particular an average $D$ on $C$ below $1.01$ by a fixed margin along unbounded scales would force infinitely many prime pairs. No such bound for this conditional average has been obtained.

**Partial sift.** First sift the inert primes to $X^u$, $u=0.45$, and split primes to $X^d$, $d=0.005$, with respective levels $X^{0.484}$ and $X^{0.015}$. The initial primes are in the progression $2\pmod3$, and the sets of sieving primes are disjoint. Bombieri–Vinogradov applies at the product level $X^{0.499}$ including the harmless factor three. The two dimension-one-half sieve densities have product $\sim Se^{-\gamma}/(L\sqrt{ud})$. This follows from Mertens in the two fixed progressions and the ordinary combined Euler product. In units $SN$, the vector lower coefficient is
$$
 \frac{f_-(s_-)F_+(s_+)+f_+(s_+)F_-(s_-)-F_+(s_+)F_-(s_-)}{2\sqrt{ud}},
 \qquad s_-=242/225,\quad s_+=3,
$$
where all four functions have been divided by $e^{\gamma/2}$. This is the pointwise vector inequality for the two upper and two lower divisor sums followed by their independent Euler densities. The expression decreases in either upper estimate and increases in either lower estimate. For these arguments the normalized lower function is $2\log(\sqrt s+\sqrt{s-1})/\sqrt{\pi s}$. The normalized upper function is $2/\sqrt{\pi s}$ up to two and obeys $(\sqrt{s}F(s))'= f(s-1)/(2\sqrt s)$ up to three. [Semi-linear sieve functions and vector inequality, §§3 and 5](https://arxiv.org/html/2501.16723v1#S5)

**Switching.** Every member of this partial sift has exactly one inert prime factor with multiplicity, since its number of inert factors is odd and three would exceed $2X+6$. Remove members whose inert factor is at most $X^{0.505}$, and those with a larger inert factor but at least six split factors. The latter two sets are disjoint. The ordinary product densities at total log-size $v$ for at least one or at least $k$ split factors, all above $X^d$, are denoted $A_1(v),A_k(v)$. Writing $I_k(v)=\int_0^v A_k(t)dt$ and using zero for negative arguments, the prime-factor integration gives
$$
 A_1(v)=\frac{1+I_1(v-d)}{2v}\ (v\ge d),\qquad
 A_k(v)=\frac{I_{k-1}(v-d)}{2v}\ (k\ge2).
$$
Each vanishes below $kd$. These follow by distributing total log-size among the factors of the corresponding convolution. Thus the two removal densities in units $X/L$ are
$$
 B=\int_u^{0.505}\frac{A_1(1-t)}{2t}\,dt,\qquad
 E=\int_{0.505}^1\frac{A_6(1-t)}{2t}\,dt.
$$
The case of a single prime has no density in either removed set. Apply the upper linear sieve to $m-6$ on each removed prime-product source. Boxes of prime factors have classical level $X^{1/2-\eta}$ by the large sieve for the bilinear convolution, with all factors bounded below by a fixed power and sieve moduli coprime to six. Taking $\eta$ to zero gives the upper coefficient $4(B+E)$ in units $SN$. The factor-class restrictions and treatment of the coprime main term are detailed in the earlier calculation. [Switched prime-product estimate](FourSplitFactors.md)

With fixed-point and rational enclosures the partial-sift coefficient is at least $2.280010127085$, while $B\le0.475895324432$ and $E\le0.070724556578$. Subtraction gives $0.093530603045$. The calculation brackets square roots with integer squares, logarithms with an explicit positive series tail, and the switched integrals with one-sided panel sums. [Numerical certificate](InertFactorBounds.py)

## The first moment on shifted primes

For $p\equiv2\pmod3$ and the same character define
$$
 K=\sum_{(j,6)=1}\frac{\chi(j)}{\varphi(j)}
 =L^{(6)}(1,\chi)\prod_{q>3}\left(1+\frac{\chi(q)}{q(q-1)}\right).
$$
Here $L^{(6)}$ omits the Euler factors at two and three. On all primes of this class in the dyad the average of $D(p+6)$ tends to $K$ (about $0.8771$). The following stronger first moment illustrates the effect of excluding small factors. Fix $0<\alpha<1/5$ and set $z=\exp(L^\alpha)$. Then
$$
 \sum_{X<p\le2X,\ p\equiv2\ (3),\ P^-(p+6)>z}D(p+6)
 \sim \frac{K X}{2L}\prod_{3<q\le z}(1-g(q)),
$$
where $g(q)=(2q-1)/(q^2-q+1)$ for split primes and $g(q)=1/(q^2-q-1)$ for inert primes. The product is of order $1/\log z$. The corresponding sum without the small-factor exclusion has the same formula with product one. These are linear averages of the statistic over actual shifted primes.

Here are details of the error at the intermediate divisor cutoff. Choose $\alpha<\kappa<(1-\alpha)/4$ and set $H=\exp(L^\kappa)$. For each squarefree $h\le H$ coprime to six let $D_h$ be the total $D(m)$ on $h\mid m$ among the specified primes. With $P_0=(\operatorname{li}(2X)-\operatorname{li}(X))/2$, one has
$$
 \sum_h |D_h-P_0 K g(h)| \ll P_0\frac{(\log H)^4}{L}+O_A(X/L^A)
$$
with $g$ extended multiplicatively. Truncate the divisor sum at $Y=\sqrt X/(H L^J)$ with $J$ sufficiently large. For smaller divisors $j$ the combined modulus $3[h,j]$ is within the Bombieri–Vinogradov level. The divisor multiplicity of each modulus is bounded by a fixed power of its divisor function; weighted Bombieri–Vinogradov follows by Cauchy–Schwarz with the trivial progression upper bound at these moduli and standard divisor moments, taking the log saving with room to spare. Partial summation accommodates the weight $1-2\log j/\log(p+6)$ with bounded variation. [Bombieri–Vinogradov and sieve theory, Koukoulopoulos](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

In the remaining band $Y<j\le\sqrt{2X+6}$ the absolute normalized weight is $O(\log H/L)$ when $j<\sqrt m$. Brun–Titchmarsh bounds the count by $O(P_0/\varphi([h,j]))$. Even with absolute signs, the sum over $j$ of $1/\varphi([h,j])$ in the band is $O(\tau(h)\log H/\varphi(h))$. Indeed expand $\varphi((h,j))\le(h,j)=\sum_{k\mid(h,j)}\varphi(k)$ and use $\varphi(kn)\ge\varphi(k)\varphi(n)$ with the dyadic reciprocal-totient bound on the interval for $n$. Summing $\tau(h)/\varphi(h)$ to $H$ costs $O((\log H)^2)$.

The extended main divisor series at zero is $K_h=\sum_{(j,6)=1}\chi(j)\varphi((h,j))/\varphi(j)$ and $K_h/\varphi(h)=K g(h)$. At $q\mid h$ its local factor equals $1+\chi(q)+\sum_{a\ge2}\chi(q)^a/q^{a-1}$. Dividing by the unmarked factor and $q-1$ gives the two displayed $g(q)$. The same series with a factor $j^{-s}$ near $s=0$ handles the term involving $\log j$. Truncation at $Y$ costs $O(\varphi(h)\log^{O(1)} Y/Y)$ for the constant and first logarithmic moment: expand $\varphi((h,j))$ as a nonnegative divisor sum over $k\mid(h,j)$ of total coefficient $\varphi(h)$, and $j/\varphi(j)=\sum_{e\mid j}\mu^2(e)/\varphi(e)$. On multiples of $[e,k]$ the tail of $\chi(j)1_{(j,6)=1}/j$ is $O(1/\max(Y,[e,k]))$ by periodic cancellation. Partial summation adds at most logarithms for the first logarithmic moment.

The total absolute contribution from the first derivatives of the Euler series, divided by $\varphi(h)$ and summed over $h\le H$, is $O((\log H)^2)$. The unmarked Euler product and its first derivative are bounded at zero by the fixed nonprincipal Dirichlet $L$-function and an absolutely convergent product. For a marked prime $q$ the derivative of its local-factor ratio divided by $q-1$ is $O(\log q/q)$ by the geometric series. Differentiate one marked factor at a time and bound all others by $g(t)$, using $\prod_{t\le H}(1+g(t))\ll\log H$. The first-derivative term in $D_h$ also has the denominator $\log(p+6)\asymp L$, giving the required saving.

Finally $D(m)$ is nonnegative and the Euler densities $g$ have sieve dimension one. The fundamental lemma at level $H$ has parameter $\log H/\log z\to\infty$, and $4\kappa+\alpha<1$ makes the accumulated errors negligible relative to $P_0/\log z$. The squareful shifts on the sifted support have negligible weight: $D(m)\le\tau(m)$ and summing $\tau(q^2 n)\le3\tau(n)$ over $q>z$ costs $O(X\log X/z)$. Thus almost the entire weighted main term comes from shifts with exactly one inert prime and all other factors split. On this subpower sift the main term is still larger than the maximum contribution $O(X/L^2)$ of genuine prime partners given by the ordinary upper-bound pair sieve.

At $X=2^{22}$, enumeration gave 134151 primes in the indicated class, an empirical unrestricted $D$ mean of $0.89785$, and 22680 partners in the $L^{-4}$ window, all prime. The large-inert-factor set above had counts 22680, 22588, 5316, 463, 18 and 0 with respectively one through six total factors. These finite tests and the certified partial bounds leave the infinitude assertion open.
