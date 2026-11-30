# How close can the two labelled prime factors be?

Write \(n=ap,\ n+6=bq\), with \(p,q\) prime and \(a,b\equiv1\pmod M\). Put \(k=q-p\), \(c=a-b\). The determinant equation is \(bk-cp=6\). For \(M>12\), the first possible value of \(|ck|\) for a non-target pair is \(M(M-6)\). Below it the labels must have \(q=p+6\). Here are two results toward understanding whether that smaller window is populated. Lean 4.33.1 also kernel-checked the full classification at equality, with only the standard axioms. The analytic and bounded-gap deductions in this note are paper arguments. [Checked equality classification](GapSixWindowBoundary.lean) [Kernel-checked strict implication](GapSixNearEquality.lean)

## The first larger value is attained infinitely often

For arbitrarily large **fixed** even moduli \(M\equiv6\pmod{12}\), infinitely many \(n\) coprime to six have \(p=P^+(n)\), \(q=P^+(n+6)\), \(a,b\equiv1\pmod M\), and
\[
 |ck|=M(M-6),\qquad p-q=M-6>6 .
\]
Moreover, for any prescribed integer \(s\), both cofactors can be required to contain at least \(s\) distinct prime divisors. These examples exclude replacing the strict inequality by a weak inequality in the prime-factor conclusion even with this extra compositeness constraint. The modulus obtained from the bounded-gaps theorem is existential.

To classify equality, \(c\equiv0\pmod M\) and \(k\equiv6\pmod M\). For \(k\ne6\), equal cofactors would divide six and equal one, hence are impossible. Thus \(|c|\ge M\) and \(|k|\ge M-6\). Equality in their product forces \(k=6-M=-\ell\), \(|c|=M\). Since \(bk-cp=6\) and \(k<0\), we have \(c=-M\). Temporarily call the **smaller** prime \(u=q\). Then \(p=u+\ell\) and \(M u-a\ell=6\), whence
\[
 u=1+\ell t,\quad p=1+\ell(t+1),\qquad a=1+Mt,\quad b=1+M(t+1).
\]
Indeed \(a-1=M(u-1)/\ell\) and \(M\mid a-1\). Conversely these formulas always give \(bu-ap=6\) when \(M=\ell+6\). Once \(\ell>6\) is fixed and \(t\) large, \(p<a,b<2u\). In that range, both labels are the largest prime factors exactly when both cofactors are composite.

To produce simultaneously prime labels, first build a set of 50 distinct nonnegative integers \(s_i\) such that each positive difference divides both of its endpoints. Start with \(\{0,1\}\). Shift every element by a positive multiple of all its pairwise differences, then adjoin zero. This preserves the property and increases the size by one. Multiply the set by an arbitrarily large multiple \(D\) of 12, of the primes at most 50, and of every prime dividing any nonzero difference in the original set. Set \(h_i=D s_i\). Choose \(L\) as the least common multiple of the positive differences \(h_j-h_i\). Every prime dividing \(L\) divides \(D\). The prime candidates are \(u_i=1+h_i+Lx\). For each pair with \(h_j>h_i\), put \(\ell=h_j-h_i\), \(M=\ell+6\). Then \(u_i\equiv1\pmod\ell\), \(u_j=u_i+\ell\), and both candidate cofactors are integral affine functions of \(x\).

Impose a separate auxiliary prime divisor on each of the two cofactors for every pair (or \(\max(1,s)\) different ones on each). For the first, prescribe \(u_i\equiv6/M\pmod r\). For the second, prescribe \(u_j\equiv6/M\pmod r\). Each condition specifies one class for \(x\) when \(r\nmid L\ell M\). It leaves every candidate label a unit by avoiding the finitely many prime divisors of \(6+M(h_v-h_i)\) or \(6+M(h_v-h_j)\), respectively. These integers cannot vanish since \(M>6\). Use fresh, sufficiently large auxiliary primes and the Chinese remainder theorem. On the resulting progression the 50 distinct linear forms are admissible. At primes dividing \(L\) all constants are one, at auxiliary primes all are units by construction, and every other prime is greater than 50 and excludes at most 50 classes.

Ford's Lemma 2 gives an index pair that is simultaneously prime infinitely often. For that pair the modulus \(M\) is fixed. The forced prime divisors make the growing cofactors composite, so the two labels indeed are the largest. All four numbers are one modulo six. Increasing the initial lower bound on \(D\) gives unbounded choices of the fixed modulus. [Kevin Ford, Lemma 2 and Appendix A](https://www.ford126.web.illinois.edu/wwwpapers/phink.pdf)

At \(M=18,t=19\) the labels in descending order are 241 and 229, while the cofactors are \(343=7^3\) and \(361=19^2\). Their products are 82,663 and 82,669. At \(M=30,t=3\) the corresponding labels are 97 and 73 and the cofactors 91 and 121. These check individual instances only.

## A positive lower bound for each prescribed modulus in a wider window

Take \(P\to\infty\), \(6\mid M\le(\log P)^B\), \(X=10MP^2\) and \(H=C M\log^2 P\) for a sufficiently large absolute constant \(C\). In \((X,2X]\) there are \(\gg_B P H/(M\log^2 P)\) distinct \(n\) with largest prime factors \(p,q\in[P,2P]\), cofactors both one modulo \(M\), and \(H<q-p\le3H\). The following deduction uses the Selberg integral in arithmetic progressions under Dirichlet GRH. The difference range excludes gap six and so measures an actual background population at a wider tolerance. [Goldston and Yıldırım, equation (1.4)](https://doi.org/10.4153/CJM-1998-031-9) · [Dirichlet GRH verification](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)

Let \(\nu=\#\{r\pmod M:(r(r+6),M)=1\}\). The Euler factors give \(\nu/\phi(M)^2\asymp 1/M\): relative to \(1/M\) the factor at \(l>3\) dividing \(M\) is \(1-1/(l-1)^2\), and the factors at two and three are constant. For \(P<v<3P/2\) use intervals \((v,v+H]\) and \((v+2H,v+3H]\). Sum over the \(\nu\) eligible classes, using \(r\) in the first interval and \(r+6\) in the second. Prachar's mean-square bound summed over reduced classes is \(O(PH\log^2(MP))\) for each interval. Thus the measure of the bad class/start pairs for which either von Mangoldt sum is below half its mean \(H/\phi(M)\) is \(O(P\phi(M)^2\log^2(MP)/H)\). Take \(C\) large to leave \(\gg P\nu\) good pairs. Removing prime powers costs \(o(P\nu)\) further bad class/start pairs, by Markov at threshold \(H/(4\phi(M))\): their integrated total weight is \(O(H\sqrt P\log^2 P)\). Each remaining pair of intervals supplies \(\gg H^2/(\phi(M)^2\log^2 P)\) ordinary prime pairs. Each labelled pair is counted for at most \(H\) possible starts. Hence there are \(\gg PH/(M\log^2 P)\) such pairs with \(q-p\equiv6\pmod M\).

For each, place \(n\equiv0\pmod p,\ n\equiv-6\pmod q,\ n\equiv p\pmod M\). The modulus \(Mpq<X\) guarantees a solution in the required dyad and gives the cofactor congruences. There are only \(O(1)\) possible solutions per label pair. Multiple prime labels per endpoint also have bounded multiplicity since \(P^3>2X+6\). It remains to remove solutions where a chosen label is smaller than the largest prime factor.

Write \(k=q-p\) so \(H<k\le3H\), and put \(c=a-b\). We have \(0<c\ll Mk\), \(M\mid c\),
\[
  kb=cp+6,\qquad ka=c(p+k)+6.
\]
There are \(O(k)\) possible \(c\)'s per \(k\), and \((k,c)\mid6\). At fixed \(k,c\), the prime \(p\) runs on one progression modulo \(k/(k,c)\). If \(a\) has a prime factor exceeding \(p\), the rest of \(a\) is at most \(50M\), since \(a\le2X/P\). For \(b\) the same bound holds when a prime factor exceeds \(q\). Sieve the progression for \(p,p+k\) and the bad cofactor using, for the latter, the form \(cp+6\) or \(c(p+k)+6\). Up to a small fixed power of \(P\), this removes two residue classes at primes \(r\le50M\) and three above \(50M\), except for primes dividing \(6kc(ck-6)(ck+6)\), which can be omitted. Indeed away from this product the three roots are distinct, and the small remaining factor of a bad cofactor cannot supply a prime above \(50M\). All omitted factors are nonzero since \(k>H\) and \(c\ge1\).

For clarity, an upper-bound beta sieve of dimension three at level \(P^{1/4}\) and cutoff \(P^{1/100}\) bounds the count per \(k,c\) by
\[
 \ll_B \frac{P}{k}\frac{\log(2M)(\log\log P)^{O(1)}}{\log^3 P}
       + O(P^{1/4}\log^2 P).
\]
Here the dimension bound is uniform since at most three roots are removed, with two and three omitted as exceptional primes. Mertens' product gives the \(\log(2M)\) factor for the missing third root at small primes, and the primes dividing the exceptional product cost at most a power of \(\log\log P\) by the usual maximal-order bound for \(v/\phi(v)\). Summed rounding errors at the sieve level are bounded using \(\sum_{d\le D}3^{\omega(d)}\ll D\log^2(2D)\). The \(O(H/M)\) possible values of \(k\) and the \(O(k)\) choices of \(c\) per \(k\) therefore lose \(o_B(PH/(M\log^2 P))\) solutions. Each surviving \(n\) has unique largest labels. This proves the stated lower bound.

The proved relative tolerance is \(O(M^{3/2}\log^2 X/\sqrt X)\); the factor extraction argument applies for a sufficiently small constant times \(M/\sqrt X\) when \(M\) grows. In the CRT construction \(n\asymp MP^2\), a relative tolerance at the latter scale permits \(|k|\ll\sqrt M\). The congruence \(k\equiv6\pmod M\) then forces exactly six for large \(M\). On the constructed positive-orientation label bank itself, the first possible non-target difference is exactly \(M+6\). Thus the bank is populated within a factor \(O(\log^2 P)\) of that first non-target difference. The variance bound above needs interval length at least a constant times \(M\log^2 P\) for its positivity argument.

A finite check used \(P=10000,M=18,H=100\) and restricted \(p\le12000\), with inclusive separation endpoints. It found 726 prime label pairs, 5,952 CRT representatives and 1,011 representatives for which both labels were the largest prime factors. These smaller bounds test the CRT and largest-factor bookkeeping independently of the asymptotic argument.

## Subtracting the other gaps using reversed prime labels at shifts \(6j\)

There is a comparison that uses the whole bank of prime labels and cancels the other even gaps to an error tending to zero in the **unnormalized** count. For \(12\le M\le P/2\) a multiple of six, set \(X=20MP^2\). All label pairs below are primes \(P<u<v\le2P\). Keep all positive cofactors, including those with a larger prime divisor than the label. Define \(D=1-\exp(-Muv/X)\) separately for each pair.

* In \(A\), sum \(D\exp((u-n)/X)\) over \(n=au,\ n+6=bv\) with \(a,b\equiv1\pmod M\).
* In \(B\), sum over \(j\ge1\), putting \(T=Mj+12\). Use the label window \(|v-u-(Mj+6)|<T/12\). Sum \(D\exp((u-Mm/T)/X)\) over \(m=rv,\ m+6j=su\), with \(r,s\equiv j\pmod T\).

With \(C_6(P)=\#\{P<u<u+6\le2P:u,u+6\text{ prime}\}\), these positive convergent sums obey
\[
 A-B=C_6(P)-E,\qquad
 0\le E\ll\frac{\log\log(3P)\log(2P/M)}{M^2\log^2P}.
\]
For fixed \(M\), \(E>0\) for all sufficiently large \(P\). Consequently even the **weak** inequality \(A\ge B\) on unbounded scales for one fixed \(M\) would prove the problem. The roundoff-size analytic error here is unconditional. I have no proof of the sign comparison on such scales.

Indeed in \(A\), \(k=v-u=6+Mj\) with \(j\ge0\). Write \(b=1+Mz\), \(a=b+Mi\). The determinant identity reads \(iu=j+kz\). For \(j=0\) the representatives are exactly \(n=u+tMuv\), \(t\ge0\); the geometric series sums to one for each genuine pair.

For \(j\ge1\) set \(r=j+Tz,\ s=j+T(z+i)\). Then \(su-rv=6j\). Conversely a term of \(B\) has \(T\mid j(k+6)\). The spacing of such differences is \(T/(j,12)\ge T/12\), so the label window forces \(k=Mj+6\). Write \(z=(r-j)/T\), \(i=(s-r)/T\). Both \(z,z+i\) are nonnegative because \(0<j<T\) and the cofactors are positive. Recovering \(b,a\) as above inverts the map. The two interval positions satisfy the exact affine identity
\[
 \frac{Mm}{T}=n+6-\frac{12v}{T}.
\]
Thus at each non-target pair, the entire geometric sum in \(B\) is its mate in \(A\) times \(\exp((12v/T-6)/X)>1\). The \(A\)-sum is at most one because its first \(n\) is at least \(u\) and its period is \(Muv\). The excess costs \(O(P/(X M j))\) per pair. For each fixed \(k\), the elementary prime-pair upper sieve counts \(O(P\log\log(3P)/\log^2P)\) possible labels, uniformly since the singular multiplier is \(O(k/\phi(k))\). Summing over \(j\le P/M\) gives the stated error. For fixed \(M\), choose any residues \(a,a+6\) both units modulo \(M\) (the Euler product for \(\nu\) above is positive); the prime number theorem in progressions, on two widely separated subintervals of the label range, gives a non-target pair with strictly positive excess.

For \(P=2000,M=18\), independent enumeration of the two sums used the least CRT representative and the geometric-series formula for each label pair. The control loop tested its wider interval and its own divisibility condition. There were 5,085 ordinary label pairs and 5,012 control pairs. The weighted totals were \(4815.550147676\) and \(4742.550568012\). Their difference was \(72.999579664\), against 73 actual gap-six pairs. The independently accumulated excess was \(0.000420336\).
