# Outside contacts improve the degree-twelve profile bound

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Use the ambient degree-twelve profile argument with an unconditional numeric recurrence. In the full-neighborhood deletion, set A=N_F(v), and fix u∈A. There is a vertex y∈A with uy∈E(F), since the core edge vu lies in at least two core triangles. The core edge uy lies in a second core triangle u,y,x other than the one using v. Its witness x is outside A because otherwise u,v,x,y form a K4. Thus x is one of the exterior core neighbors of u, and its contact with A is not unique: it sees both u and y.

In the contact savings formula, z is the number of exterior core neighbors of u, and s counts those with unique ambient contact in A. The preceding observation improves the summand to
```
g(z) = min_{0 ≤ s < z} (z − s + 2H(s)).
```
The function is nondecreasing for z≥1. When moving from z to z+1, every former option increases by one, and the new option has value 1+2H(z), at least the old option 1+2H(z−1). In particular g(3)=3, g(4)=4 and g(5)=5. The remaining profile proof, including the star choices and the core-link marking, transfers unchanged.

The numeric recurrence does not seed order 68 with a fourteen-set. The order-68 theorem is a comparison with H(n), and only forces a fourteen-set in the nongood-coloring branch. The executable gap list is before other order-specific constraints. The previous C5 proof of 114 is redundant: the only contested equality of the older doubled-savings formula would have required every exterior core neighbor to have unique contact, which is impossible.

## Replay

Compile [profiles_improved_with_graph.cpp](checks/profiles_improved_with_graph.cpp) in C++20. Pipe the complete geng `-qtd2` output on q=9,10,11,12 with explicit edge bounds ceil(3q/2):floor(q²/4) to the binary. Keep its first fourteen whitespace-separated columns (q followed by its 13 deletion costs) and sort unique. Compare against [ed151-d12-allprofiles-improved.dat](checks/ed151-d12-allprofiles-improved.dat), then run [dp_improved.py](checks/dp_improved.py). The improved recurrence uses 52 as the budget-eleven witness order and 97 as the upper bound on R(3,16), following the [Ramsey construction project's transcription of the April 2026 survey](https://fabiofurini.github.io/ramsey-number-lower-bounds/known-numbers.html).

The improved profiles already give the stronger linear bound β≥ceil(10n/71), since the maximum of min(D_r/r) over orders 9,10,11,12 is respectively 7, 71/10, 7 and 85/12. Thus the exact comparison admits an independent tail proof from n=221. For k=ceil(10n/71) and n≥221, k≥32 and n≤floor(71k/10). The order-229 witness for budget 32 and the subsequent budget-33 to 48 witnesses in Coniglio et al. meet this bound. From budget 49 to 63 use the order-410 witness and its C35 gluing extensions as in the [first tail proof](ed151-degree12-profile-tail.md). For k≥64 append a disjoint copy of the budget-32 witness to the inductive witness at k−32, since 229≥ceil(71·32/10).

Further refinements couple coverage of the h_c core-link neighbors of u to its k nonunique exterior contacts. Give each such contact a share (λ−2)/λ of the doubled overhead, where λ is its total number of ambient contacts in A. For any set of k witnesses whose contact capacities cover h_c neighbors, Σ(λ−2)≥max(0,h_c−k). Concentrating this nonnegative excess on one term minimizes Σ(λ−2)/λ, giving an extra lower bound max(0,h_c−k)/(2+max(0,h_c−k)). One can lower-bound h_c by h minus the number of ambient surplus edges beyond ceil(3q/2), and by two. The full-neighborhood formula with this refinement is in [profiles_newstar_with_graph.cpp](checks/profiles_newstar_with_graph.cpp).

Separately, for a star leaf u choose the retained independent set among all z≥max(3,7−h) core neighbors outside A∪{v}. At most d−h of its vertices can be inside N_G(v) outside A, where d is the ambient codegree of vu. Discard those vertices from the retained set. Its incremental cost is then at most 12−d−(H(z)−d+h)=12−h−H(z). In particular the previous high-rank retention penalty is unnecessary. [The combined improved profiles](checks/ed151-d12-allprofiles-newstar.dat) and [the recurrence](checks/dp_newstar.py) produce the unseeded numerical gap list shown by the executable.
