# When two nearly equal largest factors must be primes six apart

Let \(X<n\le2X\) be coprime to six, let \(p=P^+(n),q=P^+(n+6)\), and write \(n=ap,n+6=bq\). Put \(k=q-p,c=a-b\), allowing both signs. The integers \(a,b,p,q\) are odd and coprime to six. In particular \(p\ne q\). Yilin Liu uses complementary cofactors to study ratios of largest prime factors at shift **one**. At shift six there is an additional contribution from the two endpoints themselves being prime. [Liu, Sections 1 and 3](https://hexagonmath.org/pdf/2611.00914v1)

For odd \(Q\ge7\), take \(d=Q/\sqrt X\). Count those \(n\) for which
\[
 |p-q|\le d\min(p,q),\qquad a\equiv b\equiv1\pmod Q.
\]
For all sufficiently large \(X\), uniformly for \(7\le Q\le\sqrt X\), **every hit gives two primes \(p,q=p+6\)**. Thus a single hit on each of an unbounded sequence of scales with \(Q=o(\sqrt X)\) would prove the requested infinitude. Lean 4.33.1 kernel-checked the integer separation implication and the deduction of the exact infinite-subtype target from arbitrarily large prime labels satisfying it. The inequalities that put the relative window inside that integer bound and the analytic counting estimates below are paper deductions. I have no lower existence proof for these windows. [Checked reduction](GapSixNearEquality.lean)

Indeed \(bk-cp=6\). Multiplying the bound \(|c|\le b|k|/p+6/p\) by \(|k|\) gives
\[
 |ck|\le (2X+6)d^2+6d .
\]
If \(c=0\), the equal cofactor divides six and is coprime to six, hence is one. If \(c\ne0\), it is divisible by \(2Q\), and \(k\equiv6\pmod{2Q}\) by reducing the endpoints first modulo \(Q\), then using parity. For \(k\ne6\) we would have \(|ck|\ge 2Q(2Q-6)\). This exceeds the displayed upper bound uniformly once \(X\) is large, since \(Q\ge7\). Finally \(p\ge6/d\) ensures the primes from unbounded scales cannot repeat a finite list when \(d\to0\).

More explicitly, every hit is
\[
 n=p+t p(p+6),\qquad q=p+6,\qquad t\ge0,\quad 2Q\mid t.
\]
For \(k=6\), we have \(6(b-1)=cp\), so \(b=1+tp\) and \(a=1+tq\). Since \((p,q)=1\), both cofactor congruences give \(Q\mid t\), and oddness gives \(2\mid t\). Conversely the representation gives a hit whenever the prime factors are the largest, the coprimality and interval restrictions hold, and \(6\le dp\). All genuine prime pairs in the interval qualify for large \(X\). The number of additional hits satisfies
\[
 0\le D_Q(X)-P_6(X,2X)
 \ll \frac{Xd}{Q\log^2(2+1/d)}
 =\frac{\sqrt X}{\log^2(2+\sqrt X/Q)}.
\]
In fact each smaller prime pair admits at most \(X/(Qp(p+6))\) positive multiples \(t\) in this range, by simply counting all \(t\le2X/(p(p+6))\) divisible by \(2Q\). Sum over \(p\ge6/d\), using the ordinary two-prime upper sieve on successive dyads. No distribution conjecture enters. For \(Q\le35\) odd there are no additional hits for large \(X\), since \(t\ge2Q\) would imply \(n>2Q(6/d)^2>2X\).

For example \(X=583615,Q=79,n=1167229\) gives primes 83 and 89. Its cofactors are \(14063=7^3\cdot41\) and \(13115=5\cdot43\cdot61\); here \(t=158\). An exhaustive check on \(2^{20}<n\le2^{21}\) at \(Q=7,13,31,101\) found 13,569 hits apiece, each a genuine endpoint pair.

## A bound with the cofactor congruences removed

For \(6/X\le d\le1/4\), the number of hits in the relative window that have \(a\ne b\), without any congruence on the cofactors, is
\[
 \ll dX\min\left\{\frac1{\log(2+1/d)},\ 
 \frac{\log(2+d\sqrt X)}{\log^2(2+1/d)}\right\}.
\]
For a proof, let \(p\asymp P\) be the prime at the left endpoint. Then \(q\asymp P\), \(a,b\asymp X/P\). Also \(2\le|k|\le 2dP\) on a dyad, and since \(p\ge2/d\ge8\), the identity \(cp=bk-6\) and \(|c|\ge1\) give \(|c|\ll |k|X/P^2\). Thus \(1/d\ll P\ll dX\). At fixed signed \(k,c\), \((k,c)\mid6\), and the prime \(p\) lies in a single class modulo \(K=|k|/(k,c)\). Sieve \(p,p+k\) on that progression. Its length is comparable to \(P/K\); primes not dividing \(6k\) supply two roots. Dropping the remaining primes costs at most a constant times \((|k|/\phi(|k|))^2\). With a sufficiently small fixed power of the length as sieve cutoff, the two-dimensional upper sieve bounds this count by
\[
 O\left((|k|/\phi(|k|))^2\,P/(|k|\log^2(2+1/d))\right).
\]
The count of possible **nonzero** \(c\)'s is \(O(|k|X/P^2)\), even when this bound is below one (in which case the count can vanish). Summing uses the bounded mean of \((j/\phi(j))^2\), seen by expanding its squarefree-divisor Euler factors. This costs \(O(dX/\log^2(2+1/d))\) per dyad. The allowed dyads number \(O(\log(2+d\sqrt X))\), proving the second bound.

For the first bound, when \(P\le\sqrt X\), fix \(k\) and count prime pairs \(p,p+k\) by the ordinary upper sieve. Each pair determines one class for \(n\) modulo \(pq\) with \(O(X/P^2)\) representatives. Summing over \(|k|\le 2dP\) as above costs \(O(dX/\log^2(2P))\) per dyad. Summing from \(P\gg1/d\) proves the first bound for these primes.

For \(P>\sqrt X\), fix the two cofactors of size \(A\asymp X/P\). They are coprime and the prime pair is represented by two linear forms on a parameter interval of length \(\asymp X/A^2\). Primes dividing \(6ab\) cost at most a constant times \(W(a)W(b)\) with \(W(m)=(m/\phi(m))^2\); elsewhere there are two roots. At each fixed nonzero \(c=a-b\) Cauchy–Schwarz gives \(\sum_{a\asymp A,b=a-c\asymp A}W(a)W(b)\ll A\), by the bounded mean of \(W^2\). The number of candidate \(c\)'s is \(O(dA)\). Hence the upper sieve gives \(O(dX/\log^2(2+P^2/X))\) per dyad; bounded-length intervals use the trivial bound. Combine this with the previous uniform per-dyad estimate, then sum \(1/\max(\log(2+1/d),1+j)^2\) for \(P\asymp 2^j\sqrt X\). This proves the first bound.

In particular, a relative window of width \((\log X)^{-2}\) around equality of the two largest factors counts the genuine gap-six pairs up to \(O(X/(\log^2 X\log\log X))\) even without a cofactor congruence. The theorem for consecutive integers uses a different shift and does not furnish a prime-scale lower bound for this window at shift six. At width \(d\asymp X^{-1/2}\) its ordinary background allowance is only \(O(\sqrt X/\log^2 X)\); the gap-six prime term, if it has its conjectured size, is much larger.
