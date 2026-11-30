# Large prime factors on both sides of a gap of six

Let \(L=\log X\), \(z=X\exp(-L^{1-\delta})\), \(w=\exp(L^\sigma)\), and \(y=L^\alpha\). All three exponents are sufficiently small fixed positive constants, chosen below. Consider the interval of scales \(I=[X\exp(-L^{1-\delta}/2),X]\). Count \(N<n\le2N\) with

\[
 P^+(n),P^+(n+6)>z,\qquad P^-(n)>y,\quad P^-(n+6)>w .
\]

Write \(C_N\) for this count. For all but a set of scales of logarithmic measure \(o(\int_I dt/t)\),
\[
 C_N\asymp \frac{N}{L^{2\delta+\sigma}\log y}.
\]
In this family each of the four choices of parity of \(\Omega(a),\Omega(b)\) has count \((1/4+o(1))C_N\), where \(a=n/P^+(n)\), \(b=(n+6)/P^+(n+6)\). The typical counts, divided by \(\log L\), tend in probability to \(1-\delta\) and \(1-\delta-\sigma\) respectively, even after specifying both parities. These are deductions on paper.

## Correlations and the right endpoint

Put \(g(m)=1_{P^+(m)\le z}\), \(U=1-g\), \(h(m)=1_{P^-(m)>w}\). Use the usual empty-factor conventions at one. For any \(X^{0.4}\le S\le X\), write \(s_S=\sum_{z<q\le2S}1/q\) over primes. On one class modulo \(d\le L\), at most one prime \(q>z\) divides each integer in \((S,2S]\). Each such prime is coprime to \(d\), so counting multiples costs at most one rounding error per prime. This proves that the sum of \(g\) is \((S/d)(1-s_S)+O(S/L)\), by the upper bound on the number of primes up to \(2S\). For \(d>L\) the trivial interval count suffices. On the intermediate band of Theorem 3.1, \(g(q)=1\). This gives the equidistributed hypothesis. On \(I\), the prime number theorem gives \(s_N=(1+o(1))\log(N/z)/L\asymp L^{-\delta}\).

Write \(H_N=N^{-1}\sum_{N<m\le2N}h(m)U(m)\), and \(V(w)=\prod_{p\le w}(1-1/p)\). Let \(T=N/z\). For each \(w\)-rough \(b\le T\), the possible largest prime ranges over \((N/b,2N/b]\). This contributes \((1+O(L^{-\delta}))N/(bL)\) by the prime number theorem, uniformly. For \(T<b\le2T\) use an upper bound \(O(N/(bL))\) and lose \(O(N/L)\) in total. The harmonic sum of the rough \(b\le T\) is \((1+o(1))V(w)\log T\). Indeed choose \(\sigma<\rho<1-\delta-\sigma\). Integers below \(\exp(L^\rho)\) contribute at most \(O(L^\rho)\), which is negligible. Above this cutoff the fundamental lemma of the one-dimensional sieve, at level \(t^{1/2}\), gives a uniform relative asymptotic \(t V(w)(1+o(1))\) for the count up to \(t\). The summed rounding errors at that level are \(O(t^{1/2})\). Apply partial summation, using Mertens' theorem. Thus \(H_N=(1+o(1))V(w)s_N\).

For every squarefree \(d\le L^\theta\) coprime to six, the right endpoint with \(d\mid n\) additionally requires the largest prime to lie in the class \(6/b\pmod d\). Every \(b\) under consideration is coprime to \(d\) since \(w>L^\theta\). Siegel–Walfisz, summed over \(b\le 2T+O(1)\), gives right-endpoint count \(N H_N/\phi(d)+O_A(N L^{-A})\) for any fixed \(A\). This uses the same prime intervals, including the partially clipped intervals, for the unrestricted and progression counts. Moving the original interval by six costs \(O(1)\).

Apply Theorem 3.1 to \(g\) on the left and to each of \(h,hg\) on the right. Subtracting gives, on good scales, uniformly for the above moduli below the theorem's level,
\[
 \sum_{N<n\le2N,\ d\mid n} U(n)h(n+6)U(n+6)
 =\frac{Ns_N H_N}{\phi(d)}+O(NL^{-c\nu}/d)+O_A(NL^{-A}).
\]
Here the correlation parameter is \(\mathcal L=L^\nu\); \(c>0\) is the theorem's absolute constant. One exceptional set per pair of functions covers all the progressions. Its logarithmic measure is \(O(L^{1-c\nu})\). [Tao and Teräväinen, Theorem 3.1](https://arxiv.org/html/2512.01739v2#S3)

## A lower bound and the three signed sums

Choose \(\nu=1/10\), decreasing \(c\) if necessary, then \(\theta=c\nu/4\) and \(0<2\delta+\sigma<c\nu/2\), with \(\sigma<1/24\). Sieve the last display over primes \(3<p\le y\) at level \(L^\theta\). The right-endpoint roughness already excludes two and three on the left. The local densities are \(1/(p-1)\), their complementary product is comparable to \(1/\log y\), and they satisfy the dimension-one sieve condition by Mertens' theorem. Choose \(\alpha>0\) so small that the fixed sieve ratio \(\theta/\alpha\) gives a lower model sum at least half the local product by the fundamental lemma. Both upper and lower sieve weights have modulus at most one. The accumulated errors are \(O(NL^{-c\nu}\log L)+O_A(N L^{-A+\theta})\), smaller than the asserted main order. The exceptional fraction in \(I\) is \(O(L^{\delta-c\nu})\).

Use the projector \((1-e\lambda(n))(1-f\lambda(n+6))/4\) to select \(\lambda(a)=e,\lambda(b)=f\). For each of its three nonconstant terms, expand both \(U\)'s into \(1-g\). Choose an endpoint carrying a Liouville factor as the first input in Theorem 3.1(ii). Its prime values coincide with \(\lambda\) except possibly at primes \(\le w\) and \(>z\) where they can be zero. The pretentious distance squared therefore loses at most \(\sum_{p\le w}1/p+\sum_{z<p\le X^2}1/p=\sigma\log L+O(1)\) from the Liouville lower bound \((1/3-o(1))\log L\). This verifies the required parameter even with both endpoint roughness conditions incorporated directly as multiplicative factors. The other input only needs to be one-bounded and multiplicative. Each signed sum is \(O(NL^{-c\nu})=o(C_N)\) outside a finite union of the same size of exceptional sets. [Matomäki, Radziwiłł and Tao, equation (1.12)](https://msp.org/ant/2015/9-9/ant-v9-n9-p04-s.pdf)

## How many factors remain

Every cofactor is at most \(B=3\exp(L^{1-\delta})\). The two cofactors are coprime since their common divisors divide six and both endpoints are coprime to six. At fixed \(a,b\), the upper sieve on the two linear forms counting the large primes bounds the count by \(O(N F(a)F(b)/(abL^2))\), with \(F(a)=\prod_{p\mid a,p>3}(1+1/(p-2))\). Indeed the parameter interval has length \(N/(ab)=N^{1-o(1)}\). For any fixed \(0<t<2\) and cutoff \(v=y\) or \(w\), the Euler product gives
\[
 \sum_{m\le B,\ P^-(m)>v}\frac{F(m)t^{\Omega(m)}}m
 \ll_t \left(\frac{\log B}{\log v}\right)^t .
\]
With \(t=1\) at each endpoint the upper bound has the same order as the proved lower bound. At the left endpoint take \(t\) slightly above or below one and apply the exponential Markov inequality. Relative to \(C_N\) this bounds either tail outside \((1-\delta\pm\epsilon)\log L\) by \(O_\epsilon(L^{-c_\epsilon})\), since its moment ratio is at most a constant times \((\log B/\log y)^{t-1}\). The right endpoint has the same proof with center \((1-\delta-\sigma)\log L\). Conditioning on parity costs a bounded factor. [Fixed-cofactor upper sieve](WeightedCofactors.md)

In particular the usual upper sieve bounds the proportion with \(a=b=1\) by \(O(L^{-2+2\delta+\sigma}\log y)\). A lower bound on these prime pairs requires information about a part of the family that has vanishing relative density. Even on the two-even-parity class, if either cofactor is nonunit then it has at least two prime factors. Once \(y^2,w^2>B\), positivity in that class would force two primes. The exponents allowed in the lower bound above are far below this threshold.

An integer check on \(2^{20}<n\le2^{21}\), with \(z=4096,y=5,w=13\), found 75,539 qualifying pairs. The cofactor-sign counts in the order \((--),(-+),(+-),(++)\) were 19,588, 20,273, 17,896 and 17,782. The three signed sums independently reconstructed all four counts. Of the last group, 13,569 had two unit cofactors. The finite thresholds illustrate the identity only.
