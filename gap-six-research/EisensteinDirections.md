# Detecting one prime factor in primitive Eisenstein norms

Write $P_6^+(X)$ for the number of primes $X<p\le2X$ with $p+6$ prime and $p\equiv1\pmod3$. This counts one residue class of the target. The form $N(a,b)=a^2+ab+b^2$ satisfies Theorem 1.1 with $A=-6$, $B=1$, and modulus one. Consequently $\asymp Y/(\log Y)^{3/2}$ primes $p\le Y$ have $p+6$ primitively represented. The theorem counts each eligible $p$ once, whatever the number of representations. [Fuchs, Hsu, Rickards, Schindler and Stange](https://www.math.ucdavis.edu/~efuchs/PrimitiveShiftedPrimes.pdf)

Put $m=p+6$, $p>3$. Let $Z(m)$ contain the primitive Eisenstein integers of norm $m$ modulo the six units. Write $r=|Z(m)|$ and
$$B_j(m)=\sum_{z\in Z(m)}e^{6ij\arg z}.$$
The Eisenstein integers form a Euclidean domain. An inert rational prime dividing $m$ would divide both coordinates of each representation. For each split prime power $q^v\Vert m$, a primitive generator assigns all $v$ copies to one of the two conjugate prime ideals over $q$. It follows that $r=0$ if any prime factor of $m$ is $2\bmod3$. Otherwise $r=2^{\omega(m)}$, including when rational primes occur with multiplicity. The ramified prime 3 is absent.

For an integer $H\ge2$ define
$$E_H(m)=\sum_{|j|<H}\frac{H-|j|}{H^2}|B_j(m)|^2.$$
For $2\le H\le\sqrt X$, the following positive-part sum counts the desired prime pairs up to an explicit error:
$$\sum_{X<p\le2X}\big(E_H(p+6)-r(p+6)^2/4\big)_+
 =P_6^+(X)+O\!\left(\sqrt X\log X+\frac{X\log X}{H}\right).$$
Here $u_+=\max(0,u)$. In particular $H=\lceil(\log X)^4\rceil$ makes the additive error $o(X/(\log X)^2)$. This is an approximation at the conjectured counting scale. It does not establish a lower bound of that size or detect every possible sparser infinite sequence.

To prove the estimate, expand $E_H$ over ordered pairs $z,w\in Z(m)$. Each diagonal contributes one. For an off-diagonal pair with circular separation $t=\|6(\arg z-\arg w)/(2\pi)\|$, the contribution is the nonnegative kernel $|H^{-1}\sum_{j=0}^{H-1} e^{2\pi ijt}|^2\ll\min(1,(Ht)^{-2})$.

For $0<u\le1/2$, count off-diagonal pairs with $t\le u$ over *all* $X<m\le2X+6$. Rotate $w$ by a nearest unit, so $d=z-w$ has $0<|d|\ll\sqrt X u=:D$ (absorbing an absolute constant into $D$). Write $d=k d_0$, where $k\ge1$ and $d_0$ has relatively prime coordinates $s,t_0$ in the Eisenstein basis $1,e^{i\pi/3}$. The equality of norms puts $z$ on the line $2\operatorname{Re}(z\overline{d_0})=kN(d_0)$. Its integer coefficients are $2s+t_0,s+2t_0$, whose greatest common divisor divides 3. Points on that line are spaced by $\gg|d_0|$. There are $O(1+\sqrt X/|d_0|)$ possibilities for $z$. Summing gives $O(D^2+\sqrt X D\log(2+D))\ll Xu\log(2X)$ pairs. In this sum one uses $\sum_{0<|d_0|\le T}|d_0|^{-1}\ll T$ and $\sum_{k\le D}1/k\ll\log(2+D)$. If $D<1$ there are no pairs. Choices of units cost an absolute factor. Dyadically summing the kernel over separations above $1/H$ and treating the closer pairs directly gives $\sum_m(E_H(m)-r(m))\ll X\log X/H$. Each summand is nonnegative, so this also holds over the shifted primes.

Finally $(r-r^2/4)_+$ equals one for $r=2$ and zero for $r=0,4,8,\ldots$. The positive-part function is 1-Lipschitz. Removing proper prime powers costs $O(\sqrt X\log X)$, since each exponent $v\ge2$ admits at most $(2X+6)^{1/v}$ bases. This proves the estimate.

There is also a pointwise distinction using individual positive frequencies. If $m$ is split with $k$ distinct prime divisors, write $\theta_i=6v_i\arg z_i$ for chosen generators of the split factors. Then $B_j(m)=\prod_i 2\cos(j\theta_i)$. For $k=1$, every $|B_j|\le2$. For $k\ge2$, divide the unit cube into $4^k$ boxes of side $1/4$ and apply the pigeonhole principle to the $4^k+1$ multiples of $(\theta_i/\pi)_i$. Their difference yields some $1\le j\le4^k$ with each $|2\cos(j\theta_i)|>\sqrt2$, hence $|B_j|>2$. In particular, the first sixteen harmonics already distinguish every split number with exactly two distinct factors from a split prime power.

The analytic difficulty is the lower tail of the multiplicity on shifted primes. Even exact cancellation of every nonconstant linear angular trace would be compatible with a distribution supported entirely on split semiprimes. In the model of two independent uniform angles, $4\cos(j\theta_1)\cos(j\theta_2)$ has mean zero for every $j\ne0$, just as $2\cos(j\theta)$ does for one uniform angle. The positive part in the displayed formula retains information about their joint size. Existing shifted-prime estimates, such as Theorem 1.3 for a single cuspidal eigenvalue, bound a linear statistic. [Assing, Blomer and Li](https://arxiv.org/abs/2005.13915)

Enumeration through $p=100000$ verified the representation formula for each prime $p>3$. Among the represented shifts, 1221 had one distinct factor, 1010 had two, 145 had three and one had four. The first group includes proper prime powers. A separate direct Fourier sum for norms $7,49,91,1729,53599$ agreed with the geometric kernel expansion at $H=41$ to within $10^{-10}$.

## Counting both residue classes with a single lattice

The Gaussian lattice gives the analogous formula for the full gap-six count. Every odd pair six apart has one member congruent to 1 modulo 4 and one congruent to 3. Use the latter as the source prime $q$ and test both $m=q+6$ and $m=q-6$. For odd $m>1$ let $Z_G(m)$ be the primitive Gaussian integers of norm $m$ modulo the four units. Its size $r_G$ equals $2^{\omega(m)}$ if all factors are $1\bmod4$ and zero otherwise. Define $B_{G,j}$ and $E_{G,H}$ as above, replacing the exponent $6ij\arg z$ by $4ij\arg z$. The same lattice count applies. In the square lattice the bisector has primitive normal $(s,t)$ itself. Write $G_H(m)=(E_{G,H}(m)-r_G(m)^2/4)_+$.

For the number $P_6(X)$ of primes $X<p\le2X$ with $p+6$ prime, this gives
$$P_6(X)=\sum_{X<q\le2X\atop q\ {\rm prime}}\left(G_H(q+6)+G_H(q-6)\right)
  +O\!\left(\sqrt X\log X+X\log X/H\right).$$
In every actual pair exactly one source can contribute, since the tested endpoint must be the prime congruent to 1 modulo 4. Moving the dyadic cutoff by six on the reverse branch costs $O(1)$ actual pairs. The primitive-representation theorem applies individually to the two shifts for $a^2+b^2$ since both constants are even. The missing lower bound is now a symmetric sum over both neighbors of the same prime $q$.

For $30000<q\le60000$, direct enumeration gave 678 prime pairs and 681 Gaussian shifts of a single prime-power norm, including three proper powers. The signed endpoint correction was zero in this interval. The two-neighbor angular sums at $H=32,128,512$ were approximately 855.6331, 697.5927 and 681.7930 respectively.
