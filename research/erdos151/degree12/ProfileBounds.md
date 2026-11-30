# Outside contacts improve the degree-twelve profile bound

Use the [degree-eleven anchor proof](../degree11/README.md) with ambient degree bound twelve. A minimal uncolorable core F has a vertex of degree q≥9 and nonnegative surplus 2e(F[N_F(v)])−3q. Indeed degree-eight vertices have nonpositive surplus and a core consisting entirely of them would admit a good coloring. The ambient restricted link is triangle-free, has at least ceil(3q/2) edges, and its markedness gives maximum degree q−4. Its minimum degree is at least two. Here q≤12.

In the full-neighborhood deletion, set A=N_F(v), and fix u∈A. There is a vertex y∈A with uy∈E(F), since the core edge vu lies in at least two core triangles. The core edge uy lies in a second core triangle u,y,x other than the one using v. Its witness x is outside A because otherwise u,v,x,y form a K4. Thus x is one of the exterior core neighbors of u, and its contact with A is not unique: it sees both u and y.

In the contact savings formula, z is the number of exterior core neighbors of u, and s counts those with unique ambient contact in A. The preceding observation improves the summand to
```
g(z) = min_{0 ≤ s < z} (z − s + 2H(s)).
```
The function is nondecreasing for z≥1. When moving from z to z+1, every former option increases by one, and the new option has value 1+2H(z), at least the old option 1+2H(z−1). In particular g(3)=3, g(4)=4 and g(5)=5. The remaining profile proof, including the star choices and the core-link marking, transfers unchanged.

Further refinements couple coverage of the h_c core-link neighbors of u to its k nonunique exterior contacts. Give each such contact a share (λ−2)/λ of the doubled overhead, where λ is its total number of ambient contacts in A. For any set of k witnesses whose contact capacities cover h_c neighbors, Σ(λ−2)≥max(0,h_c−k). Concentrating this nonnegative excess on one term minimizes Σ(λ−2)/λ, giving an extra lower bound max(0,h_c−k)/(2+max(0,h_c−k)). One can lower-bound h_c by h minus the number of ambient surplus edges beyond ceil(3q/2), and by two. The full-neighborhood formula with this refinement is in [profiles_newstar_with_graph.cpp](profiles_newstar_with_graph.cpp).

Separately, for a star leaf u choose the retained independent set among all z≥max(3,7−h) core neighbors outside A∪{v}. At most d−h of its vertices can be inside N_G(v) outside A, where d is the ambient codegree of vu. Discard those vertices from the retained set. Its incremental cost is then at most 12−d−(H(z)−d+h)=12−h−H(z). In particular the previous high-rank retention penalty is unnecessary. The finite replay generates its profile table directly from nauty and computes the unconditional recurrence through the two required orders.
