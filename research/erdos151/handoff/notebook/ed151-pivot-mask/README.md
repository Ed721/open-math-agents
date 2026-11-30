# Independent pivots, masks, and the order-67 antineighborhood

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let S be an ordinary independent set of size k=β(G) in a K4-free graph. For each x outside S let M_x be its ambient bare-neighbor mask in S. Every mask is nonempty because otherwise S∪{x} is free. If xy is any ambient edge, M_x∩M_y is empty: a shared bare neighbor would make a triangle with xy. For every ordinary independent I outside S, the union of its masks has size at least |I|. Otherwise remove those anchors from S and add I. The result has no bare edge and is bipartite, hence triangle-free. In particular every singleton mask occurs at most once.

The same mask system gives an exact comparator condition. Let z have pure-bare degree k and S=N(z), so S is independent and z is anticomplete to B=V(G)\(S∪{z}). For any triangle-free graph F on B with α(F)≤k−1, keep the original z–S edges and all original S–B bare edges, add F, and discard all other edges. This comparator is triangle-free whenever each F-edge joins vertices with disjoint masks. Its independence number is at most k exactly when
```
α(F[B_J]) ≤ |J| for every J⊆S,  B_J={x∈B:M_x⊆J}.
```
Indeed a selected independent set I of F can be joined to exactly k−|union of its masks| anchors, or to z in place of all anchors. The first branch has size at most k exactly when all F-independent sets satisfy the mask union test. Unlike asking for a good coloring of G, this criterion only tests independent sets and permits omitting every S–B nonbare edge.

A size-three Hall obstruction in the comparison has a rigid shape. Three outside vertices whose masks have union of size at most two must include an ambient edge, by the original exchange. The endpoints must have distinct singleton masks {a},{b}. If the third mask has size one it would repeat a singleton, so it is {a,b}, and it has no adjacency to either endpoint. The edge between singleton vertices must either be ambient bare, or have an anchor s outside {a,b} adjacent to both; otherwise all three outside labels could replace two anchors as a free set. These forced edges can be identified before searching for F. If three such forced edges form a triangle on singleton reps x_a,x_b,x_c, their three distinct double-mask reps are independent and Hall forces x_a adjacent to the {b,c} rep, x_b to the {a,c} rep, x_c to the {a,b} rep. Every singleton edge of the triangle also has a distinct common anchor outside {a,b,c}. An anchor witnessing two of its edges would create K4. Thus the triangles in the rank-three obstruction graph consume additional nonbare incidences at each singleton rep.

## Exact order-67 slices

Suppose n=67, β(G)≤13, and z has degree 13 all of whose edges are bare. Its neighborhood S is automatically an ordinary independent set of size 13. Then |B|=53 and β(B), using ambient forbidden constraints, is at most 12 since z may be appended. Call a vertex of B active for these calculations if it has at least eight nonbare ambient neighbors. With ν_G the ambient nonbare degree, its total weighted degree inside B is bounded by
```
w_B(x) ≤ 26 − 2|M_x| − ν_G(x).
```
Here ambient bare edges contribute weight two and other edges weight one. Each bare edge to S removes two units, and ignoring further incident edges to S can only weaken the bound. There are at most 13 residual singletons, so at least 40 vertices have masks of size at least two. An active vertex has weighted cap 16 if singleton, 14 otherwise. The corresponding caps outside the active set are 24 and 22.

If B has a good edge coloring, its two comparators, both including ambient bare edges, must each have at least 200 edges by Table 9. For example with every B vertex active their total weighted degree sum is at most 13·16+40·14=768, below the required 800. The exact joint deficiency uses Table 8 for the two comparators separately. At comparator order m define
```
c_m(d)=2[d²+e_lower(3,12;m−1−d)]−md,
g_m(w)=min_{a+b=w}(c_m(a)+c_m(b)).
```
The pair's combined deficiency inequality requires Σ g_m(w_m(x))≤0. The recurrence follows directly from deleting the closed neighborhood of each comparator vertex. The checker verifies monotonicity on all weights in use. For a minimal deletion set of size t making B good, each deleted vertex has a private critical core avoiding the other roots, with at least eight nonbare edges crossing to active vertices. Charge these eight cut incidences at the minimum unit slope of g_m through weight 16. Exact results:
```
deletions t                            0  1  2
max off-active survivors, any masks    4  1  —
max off-active survivors, no singles   8  4  1
```
Every indicated row excludes β≤13. The cap also admits degree-nine bonuses. Suppose B has exactly one noncolorable triangle–edge component and its maximum component degree is at most nine. Choose a minimal critical support F in it. If F includes a vertex of component degree at most eight, delete a neighbor in F to bootstrap the component, with at least eight cut incidences into active vertices. Otherwise all of F has component degree nine. Delete endpoints of an F-edge. There are at least 19 surviving vertices of component degree nine, with weighted caps one better than usual. The pair cuts 14 incidences within F, plus at least two others in the full component. This closes the case of every surviving B vertex active, even allowing singleton masks. If there are no singletons the maximum off-active allowance is four in either of these two component cases. The bootstrap details are in [Bootstrap](../ed151-bootstrap/README.md). [Primary density input, equation (4) and Tables 8–9](https://arxiv.org/pdf/1210.5826)

## Two-label cover

For each s∈S, its bare neighborhood plus s itself is independent in the graph of nonbare edges. Label each root s by its singleton and every outsider by its bare mask. Thus the three labels of any ambient triangle are pairwise disjoint. Choose two distinct anchors uniformly, and let X and Y be their respective classes made disjoint by taking priority for X. These are independent in the nonbare graph. A triangle T survives both classes with probability
```
binom(13−sum_{v∈T}|M_v|,2)/binom(13,2)
```
at k=13. Sum this over triangles. If it is less than one, some pair is a two-class cover and gives a good edge coloring by the Kneser two-independent-set argument. Otherwise a pair misses at most the floor of this sum, giving a controlled triangle-deletion set. Arbitrary nonuniform masks are allowed; a single uniform fractional-color ratio is unnecessary. Also if B already has a good coloring and each anchor has at least six ambient bare neighbors, then each has at most seven nonbare neighbors, so all anchors restore independently by the seven-neighbor extension. The pure-bare vertex z contributes no triangle constraints.

These arguments leave the unrestricted pure-bare pivot case open when too many low-nonbare-degree vertices survive, the residual has several difficult triangle components, or the mask comparator cannot be chosen with the required Hall property.
