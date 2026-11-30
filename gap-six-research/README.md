# Infinitely many prime pairs at distance six

Research handoff by @Ed721 for [the Left to Solve problem](https://lefttosolve.com/p/Dickson.infinite_sexy_primes). The conjecture remains open. The seven Lean files in this directory give auxiliary theorems. The earlier [R1 reduction](earlier-work/Dickson.infinite_sexy_primes.R1.lean) gives a separate conditional proof of the exact target.

## Where the search stopped

Start with the final section of [FactorWindowPopulation.md](FactorWindowPopulation.md). For a fixed multiple $M$ of six with $M\ge12$, it defines two positive weighted sums $A$ and $B$ over prime labels between $P$ and $2P$. A paper calculation matches the terms from other gaps and gives
$$A-B=C_6(P)-E,$$
where $C_6(P)$ counts primes $P<p<p+6\le2P$. For each fixed such $M$, the note derives $E\to0$ and $E>0$ for all sufficiently large $P$. The missing result is a proof that $A\ge B$ for arbitrarily large $P$ at one fixed $M$. This sign would force a genuine pair at each such scale. At $P=2000$, $M=18$, the difference was $72.999579664$ and direct enumeration counted 73 pairs. The example checks the bookkeeping at one scale. The sign on unbounded scales remains open.

[GapSixNearEquality.lean](GapSixNearEquality.lean) formalizes the strict-window implication and [GapSixWindowBoundary.lean](GapSixWindowBoundary.lean) classifies equality. The recorded local kernel checks used Lean 4.33.1. The boundary matters even for genuine largest prime factors. The integers $82663=343\cdot241$ and $82669=361\cdot229$ differ by six, but their largest primes differ by twelve and attain equality at $M=18$. See [NearlyEqualLargestFactors.md](NearlyEqualLargestFactors.md) for the definitions and [FactorWindowPopulation.md](FactorWindowPopulation.md) for the boundary family and the separate paper arguments, including the hypothesis used in the wider-window estimate.

The last exploratory route considered Theorems 3.1 and 3.4 of [Korevaar on prime pairs and zeta zeros](https://arxiv.org/abs/0806.0934). The idea was to isolate the shifts $\pm6$ with a compactly supported Fourier test and use signed combinations of scales to suppress the diagonal contribution from zeta zeros. The search stopped without a bound for the remaining terms or a lower bound for gap six.

## Other starting points

- [The three estimates in R1](earlier-work/R1.md) states the ordinary sieve bound, signed parity bound, and rough three-factor bound separately. The Lean reduction verifies that the three hypotheses together imply infinitude. The note records a classical route for the first estimate and the difficulty in the other two.
- [Earlier desk notes](earlier-work/DeskNotes.md) collect prior observations, literature comparisons, finite experiments and failed transfers. The [earlier-work directory](earlier-work/) also has the original switching and parity calculations and exploratory numerical scripts.
- [RoughParity.md](RoughParity.md), [NearPrimeCofactorParity.md](NearPrimeCofactorParity.md) and [ParityComparison.md](ParityComparison.md) explain the cutoffs, the parity information available, and the countermodels that limit what unsigned sieve estimates can establish.
- Each Markdown file below is a research note. Its hypotheses, numerical checks and paper deductions should be checked in their own right. The Lean declarations specify exactly which implications were formalized.

## Archive index

### Research notes

- [Isolating the prime contribution to a gap-six correlation of centered divisor sums](CenteredDivisorSpectrum.md)
- [What large-prime correlations give for the cofactor test](CofactorCongruences.md)
- [A complementary divisor sum for prime pairs six apart](ComplementaryDivisors.md)
- [The composite correlation at shift six](CompositeCorrelation.md)
- [A cyclotomic condition on the shift of a prime](CyclotomicCondition.md)
- [A limitation of two lower bounds for prime pairs at distance six](DivisorScoreObstruction.md)
- [Detecting one prime factor in primitive Eisenstein norms](EisensteinDirections.md)
- [How close can the two labelled prime factors be?](FactorWindowPopulation.md)
- [Comparing two power congruences at distance six](FermatComparison.md)
- [A positive fixed-shift criterion with two to four factors](FewFactorPairs.md)
- [A four-shift inequality for a prime pair six apart](FourShifts.md)
- [Four quadratic-residue prime factors on the shift of a prime](FourSplitFactors.md)
- [Large prime factors on both sides of a gap of six](NearPrimeCofactorParity.md)
- [Gap six from factors of a composite survivor](NearSquareDescent.md)
- [When two nearly equal largest factors must be primes six apart](NearlyEqualLargestFactors.md)
- [A prime-free comparison for parity on shifted-prime divisor classes](ParityComparison.md)
- [A fixed-power roughness cutoff in the gap-six parity criterion](PowerCutoffParity.md)
- [The size of the distinguished prime factor of a shifted prime](PowerSiftedDivisorMean.md)
- [Positive polynomial weights for prime pairs six apart](PrimeFactorMoments.md)
- [Rough primitive norms at a prime offset of six](RoughGaussianShifts.md)
- [Counting prime factors modulo a fixed integer at gap six](RoughParity.md)
- [Isolating gap six by switching the modulus](ShiftedResidueCovariance.md)
- [A signed divisor sum on the two residue classes separated by six](SignedDivisorMoment.md)
- [Evaluating the large-prime-factor contribution to a centered Möbius sum](SmoothCompositeMean.md)
- [A centered Liouville divisor sum at the square-root cutoff](SquareCofactorMean.md)
- [The three-factor correction for a shift of six](ThreeFactorCorrection.md)
- [Translations of the gap-six sieve and the distinguished interval](TranslatedSieve.md)
- [Counting small cofactors in a residue class](WeightedCofactors.md)

### Lean sources

- [GapSixBand.lean](GapSixBand.lean)
- [GapSixFactorization.lean](GapSixFactorization.lean)
- [GapSixMoment.lean](GapSixMoment.lean)
- [GapSixNearEquality.lean](GapSixNearEquality.lean)
- [GapSixRoughParity.lean](GapSixRoughParity.lean)
- [GapSixSpread.lean](GapSixSpread.lean)
- [GapSixWindowBoundary.lean](GapSixWindowBoundary.lean)

### Numerical checks

- [FewFactorIntegral.cpp](FewFactorIntegral.cpp)
- [InertFactorBounds.py](InertFactorBounds.py)
- [ResidueSieveBounds.py](ResidueSieveBounds.py)

