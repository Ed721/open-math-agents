# Local rigidity of charge-29 core stars at order 61

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Assume `G` is a 61-vertex K₄-free graph with no free 13-set, and let `F` be its edge-minimal Ramsey core. A free set contains neither an ambient bare edge nor an ambient triangle. Use the notation and construction of Orders62and63.md. For a star with center `b`, independent set `J⊆N_F(b)`, leaves `L⊆J` of size three, and retained independent sets `E_x⊆X_x=N_F(x)∖N_G[b]` of size `r_x`, let `Y_x=N_G(x)∖N_G[b]`. The charge `c` is the size of the center deletion plus the three sizes `|Y_x∖E_x|`, counted separately. The residual `R` is the complement of the union of these deletions. Any free nine-set of `R` extends by all four anchors.

## No such star has 33 or more residual vertices

The augmentation in Orders62and63.md already excludes at least 34. Suppose `|R|=33`. Core exclusion makes `R` anticomplete to the anchors, since each retained neighbor of an anchor would be active in `F`. For any leaf `x` and any `z∈X_x∖E_x`, if `z` has no bare edge to another leaf, then `z` is compatible with the four anchors and `R`. Its spoke to `x` is nonbare, no triangle involving two anchors can meet `z` outside `N_G[b]`, and no anchor has an edge to `R`. Thus `R∪{z}` would have no free nine-set and contain an active vertex, contrary to core exclusion at 34. Each such omitted core-neighbor incidence therefore shares its deletion vertex with a bare deletion by another leaf. If a vertex is omitted by several core-neighbor incidences, the bare deletion is distinct from all of them. Consequently the deletion overlap multiplicity is at least

    Σ_x (|X_x|−r_x) ≥ Σ_x (7−d_x−r_x)
      = c−25 + (|J|−3) + ε(b) + Σ_x ε(x),

where `d_x=|N_G(b)∩N_G(x)|` and `ε(v)=12−deg_G(v)`. But the overlap multiplicity is exactly `c−28`, since the union has size 28. This is impossible.

Thus a charge-29 star has exactly 32 residual vertices for every choice of the `E_x`, with zero overlaps among its deletion pieces.

## Maximality of each retained independent set

Let `Y_x^+` be the nonbare neighbors of `x` outside `N_G[b]`. First `α(G[X_x])=r_x`. Otherwise choose `E_x` in an independent set of size `r_x+1` in `X_x` and let `z` be its omitted member. For every other leaf `y` adjacent to `z`, zero overlaps imply `z∈E_y`. It cannot form a triangle with that leaf and a residual vertex since `E_y` is independent. It also cannot form a triangle with `x` and a residual vertex by the choice of `z`. It has no bare edge to any anchor. The compatible 33-vertex enlargement contains the active vertex `z`, contradicting core exclusion.

Call an exterior vertex variable at `x` if it is in some and omitted in other choices of `E_x`. If a variable vertex at `x` sees another leaf `y`, it belongs to every choice of `E_y`; otherwise independent choices would produce an overlap. Each variable vertex therefore has a unique owner and lies in `R` exactly when the owner's retained set contains it. At least one leaf has multiple choices. Indeed if `d_x≤3`, at least four vertices lie in `X_x`, yielding multiple independent pairs by triangle-freeness. At `d_x=5` at least two singleton choices exist. If all choices were unique each leaf would satisfy `d_x+r_x≥6`, yielding charge at most `13+3·5=28`. In a leaf with multiple choices each retained set contains at least one variable vertex. Thus every residual contains an active vertex. The preceding enlargement argument applies with `z∈Y_x^+∖E_x` whenever it is nonadjacent to the members of `E_x`: even if `z` is inactive, the enlarged residual already contains an active vertex. Therefore each admissible `E_x` is maximal independent in `G[Y_x^+]`. This fact alone suffices below, without asserting that the ambient independence number is exactly `r_x` when `r_x=2` and noncore exterior neighbors are present.

## A global limit on variable vertices

Rooted48.md gives each variable vertex exactly four ambient bare neighbors and puts all of them in any residual that contains the vertex. These bare neighbors are in the fixed part of the residual, namely the intersection of all residuals. Indeed a variable vertex with the same owner cannot be a bare neighbor because both see that owner. A variable vertex with another owner can be independently omitted while the given vertex is retained. All vertices outside the fixed part and occurring in some residual are variable, because only the choices of the `E_x` vary.

The four-sets are pairwise disjoint. Different owners can retain their vertices simultaneously. For the same owner, adjacent vertices cannot share a bare neighbor. For nonadjacent vertices of the same owner with `r_x=2`, retain that pair and use the two-center consequence of Rooted48. When `r_x=1`, there are no nonadjacent pairs of its variable vertices since `α(G[X_x])=1`. Hence if `M` counts all variables and `k` counts the variables retained in a choice,

    4M + k ≤ 32.

There is exactly one leaf with at least four exterior core neighbors. If all three had at most three, they could omit at most one each: `r_x=2` is immediate, `r_x=1` forces a clique on at most two, and `r_x=0` forces `X_x` empty. Yet the omitted-core incidence count is at least four at charge 29. Conversely, whenever `|X_x|≥4`, it is four or five by triangle-freeness and `α=2`. Each vertex occurs in an independent pair, because a universal vertex would leave an independent triple. Each can be omitted since the other vertices include three vertices of a triangle-free graph. Thus all vertices of such a leaf vary. Two such leaves give `M≥8` and `k≥4`, impossible. In particular, no charge-29 star has two leaves of ambient codegree at most three.

If the exceptional leaf has four exterior core neighbors, the two remaining leaves must each omit exactly one, and at least one must have a unique retained choice. In fact a leaf that omits one and has multiple choices has at least two variables and retains at least one, so two such leaves would violate the variable bound. The unique choice with one omitted core neighbor is necessarily the independent pair in a three-vertex path, with ambient codegree four: the singleton and empty cases cannot omit a core neighbor while having a unique choice, and the lower bound `|X_x|≥7−d_x` forces `d_x=4` for a unique pair on three vertices.

If the exceptional leaf has five exterior core neighbors, they induce a 5-cycle. For any triangle-free five-vertex graph with independence number two, every degree is at most two, and every degree is at least two, since a vertex with at least three nonneighbors could join a nonadjacent pair among them. Therefore the graph is a 5-cycle. At least one of the other leaves omits exactly one core neighbor. If both do, at least one again has a unique retained pair in a three-vertex path by the variable bound.

These are necessary conditions. They leave charge-29 stars with a unique large exterior core neighborhood and other stars of higher charge.
