# H14 residual comparisons and degree bounds

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

- [Degree at most twelve at order 68 and above on H14](ed151-degree12-H14.md) uses the 38 two-root argument and the 39 common-base switching lemma.
- [Reciprocal pivot inequalities](ed151-n71-reciprocal.md) cover the whole H14 rung under ambient bare degree at most four, and give weaker neighborhood weight conditions at orders 70 and 71.
- [Degree-twelve profiles](ed151-degree12-profile-tail.md) give the comparison at every order from 238 onward. The small-order gap list still uses provisional metadata for some inherited witnesses.
- [Order 67 partial reduction at degree twelve](ed151-degree12-n67.md) records the ideal-star exclusion and the remaining marked links.
- [Two-variable exclusion at order 67](ed151-degree12-n67-two-low.md) reduces the positive links to three old degree-nine types.
- [Complete order-67 proof](Order67Degree12.md) closes the H14 rung at ambient degree twelve using simultaneous coloring across rank-four edges and a joint discharge.
- [Orders 75 and 76](Orders75and76Degree12.md) close two further degree-twelve orders via five-anchor stars.
- [Orders 74 and 82 partial](Orders74and82Partial.md) records stronger residual and rank-six restrictions.
- [Four additional exact orders](ed151-degree12-three-orders.md) gives the degree-twelve comparison at n=114,123,137,167 by marking the few profiles remaining.
- [Improved profiles](ed151-degree12-improved-profiles.md) reduce the provisional small-order gaps by accounting for a compulsory repeated outside contact.
- [Dependencies](../../..) includes the threshold and rooted proofs, 39 and 40 residual notes, and the degree-eleven profile argument.

Run the compact main census with `bash checks/replay.sh`. It needs a C++20 compiler, Python 3 and nauty geng. Set GENG to the path of geng or nauty-geng when necessary. The script uses explicit edge intervals and does not modify the package. A reference run is in [checks/replay.log](checks/replay.log).

The C35 residual nonextension certificate can also be generated independently with `c++ -O3 -std=c++20 checks/c35extra.cpp -o /tmp/ed151-c35-check && /tmp/ed151-c35-check`. The expected output includes 3,365 maximal independent sets, 191,100 admissible pairs and zero triangles. The [rooted maximum-degree-nine certificate](../../../rooted64/README.md) has its own replay instructions.
