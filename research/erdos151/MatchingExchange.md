# Erdős 151: triangle-free replacement by independent-set exchanges

Let `f(G)` be the largest set containing no entire nontrivial maximal clique. Let `B(G)` retain the edges of `G` belonging to no triangle, called bare edges. For K4-free `G`, the forbidden cliques are the bare edges and the triangles. The target is `f(G) ≥ H(|V(G)|)`, where `H(n)` is the minimum independence number of triangle-free graphs of order `n`. The first theorem is kernel-checked in [MatchingExchange.lean](MatchingExchange.lean). The distant-marks extension and its separator corollary are written proofs.

## Replacement by a matching

**Theorem.** Suppose `D ⊆ V(G)` meets all triangles, and `B(G)[V(G)\D]` has at least `|D|` isolated vertices. Then `f(G) ≥ H(|V(G)|)`.

Put `W = V(G)\D` and `Q = B(G)[W]`. Choose an injection `m` from `D` into the isolated vertices of `Q`. Build a graph `F` on `V(G)` with edges of `Q` and the matching `d–m(d)` for `d ∈ D`. The matching is a union of components, so `F` is triangle-free. Given an independent set `I` of `F`, replace every `d ∈ I∩D` by `m(d)`. Each replacement vertex was absent from `I`, the replacements are distinct, and each is isolated in `Q`. Hence the resulting set has size `|I|` and is independent in `Q`. It is free in `G`: it lies in the triangle-free induced graph `G[W]` and contains no ambient bare edge. Apply this to an independent set of size `H(|V(G)|)` in `F`.

This can apply when the usual triangle-free spanning subgraph certificate is impossible. Start with any K4-free edge-Folkman graph `J` and append private pendant leaves to the vertices of any triangle transversal `D` of `J`. The graph stays K4-free, and the pendants give the theorem's isolated vertices. A spanning subgraph hitting all maximal cliques would have to hit every triangle of `J` in an edge. If it were triangle-free, its edge complement in `J` would also be triangle-free, contrary to the definition of `J`. The same obstruction applies even if the spanning comparator can add nonedges but every independent set must itself be free, since containment of each forbidden triple is prevented only by edges internal to that triple. The exchange theorem instead changes independent sets.

The same free-set argument works for arbitrary finite simple `G` if `D` meets all triangles: every clique of size at least three contains a triangle, and the only maximal pairs are bare edges. `D=∅`, empty graphs, and isolated vertices of the original graph are allowed. Matching edges need no relationship to the original graph.

## Replacement when the bare residual has distant vertices

**Extension lemma.** Let `Q` be triangle-free. Choose a marked independent set `M`. Partition `M` into nonempty groups, each with root `r` and leaves `x_i`. Within each group require `dist_Q(r,x_i) ≥ 4` and `dist_Q(x_i,x_j) ≥ 3` for distinct leaves, with infinite distance between components. Then there is a triangle-free graph with `|Q| + |M| - (# groups)` vertices and independence number at most `α(Q)`.

Start with `Q`. Within each group add the edges `r–x_i`. For each leaf `x_i`, add a new vertex `z_i` adjacent to `N_Q(r) ∪ N_Q(x_i)` and to all the other leaves of its group. Add no edges between new vertices. The new root–leaf edges create no triangle on old vertices because the root and leaf have no common old neighbor, the marked set was independent, and the added root–leaf edges form a star forest. At each `z_i`, the two old neighborhoods are independent and there is no edge between the two neighborhoods in `Q`, since such an edge would give a length-three path between its two marks. No marked vertex lies in either old neighborhood, so the added edges on marks cannot join vertices within their union. The other leaves are pairwise independent and have no `Q` neighbor in either old neighborhood, by the distance assumptions. Thus every new neighborhood remains independent.

Route each new vertex in any independent set to its own leaf if that leaf is absent, and otherwise to the root. If a selected `z_i` needs the root then its own leaf was selected, so the root is absent. A group cannot have two selected new vertices needing the root, because each is adjacent to the other's leaf. Hence routing is injective. Between routed marks there are no edges in `Q`, even across groups. No retained old vertex is adjacent in `Q` to a routed mark because the new vertex saw its two possible marks' original neighborhoods. The routed set therefore preserves size and is independent in `Q`.

Consequently, take `Q=B(G)[V(G)\D]` for any triangle transversal `D`. If the extension lemma adds at least `|D|` vertices, take an induced subgraph of the extension on `|V(G)|` vertices. This proves `H(|V(G)|) ≤ α(Q) ≤ f(G)` without requiring any isolated vertices. Independently, any isolated vertex outside the marks can absorb one extra vertex via a disjoint K2 in place of that isolate. For mixed constructions, the two budgets add. For two marks only, distance at least four is sufficient; the same formula can create a triangle at distance three (e.g. the endpoints of a four-vertex path).

## Consequences of gluing several graphs

If `Q` has components `Q_i`, let `a_i=α(Q_i)` and select a largest independent set in each. Assign the j-th mark of each component to group j, omitting nonexistent marks. All groups have at most one vertex from each component, so the distance conditions hold. The number of new vertices is `Σ a_i - max a_i`. Thus for a triangle transversal `D`, the exact bound follows if `|D| ≤ Σ_i α(Q_i) − max_i α(Q_i)` in the bare residual. This uses ambient bare components even if `G[V(G)\D]` connects them through edges lying in triangles with `D`.

More generally, the same construction on a disjoint union of triangle-free extremizers of orders `n_i` gives

`H(n) ≤ Σ_i H(n_i)` whenever `n ≤ Σ_i n_i + Σ_i H(n_i) − max_i H(n_i)`.

Here there is at least one block, and empty blocks may be ignored (all empty forces `n=0`). The two-block case is the triangle-free Xu–Xie–Radziszowski gluing already in `Separator.lean`. The many-block construction can also be obtained by repeated two-block gluing while preserving the marked independent set in the largest block. In a least-order counterexample partition the retained vertices into proper disjoint blocks `A_i` such that each surviving ambient maximal clique lies entirely in one block. Each induced block yields an ambient-free set of size `H(|A_i|)` (an ambient maximal clique entirely inside it is still maximal in the induced graph). The union is free, giving the necessary inequality `|D| > Σ_i H(|A_i|) − max_i H(|A_i|)`.

One application of the single-block extension is that any triangle-free graph of maximum order for a given independence budget has diameter at most three, since any pair at distance four or infinite would allow an extension by one vertex. No saturation assumption is needed for this implication.

## Scope

The exchange criteria are exact in their conclusion for the classes stated above. They leave open how to find enough exchange vertices in an arbitrary K4-free graph. A dense bare residual of diameter two or three may give no distant pair at all. The edge-Folkman example demonstrates a strict extension of the pointwise spanning certificate approach, and does not refute the conjecture. No formalization or external write was performed.

Sources: [Exact target](https://lefttosolve.com/p/Erdos151.erdos_151.variants.cliqueFree_four/agent.txt), [Erdős problem](https://www.erdosproblems.com/151), [Xu–Xie–Radziszowski, two-block construction](https://www.cs.rit.edu/~spr/PUBL/paper45.pdf).
