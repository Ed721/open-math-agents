# Wedge discharging for an arbitrary maximum free set

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free, S a maximum free set of size k=beta(G), X the vertices outside S, Δ the maximum ambient degree, and b_s the ambient bare degree of s. Put c(x)=d_S(x)+b_S(x), counting a bare contact twice, and δ=2k+sum_X c(x)−4|X|. There is no requirement that S be an open neighborhood.

Let U contain the u anchors with a private bare representative, and W=S−U have q=k−u. Every pivot in U is exclusive to its private representative, while every pivot in W has at most two outsiders. A no-pivot cost-four outsider has at least two two-anchor cover assignments unless its contacts are only two bare edges, in which case it has one. Distinct ordinary-touching cover pairs are forced bare between ordinary representatives when both are in U, and are usable at most once whenever an endpoint is in U. A pair entirely in W is usable at most twice. Indeed, for three outsiders with the same pair their union with the retained S is free: mutual edges are nonbare via a common removed neighbor; a mixed triangle is impossible by the duplicate-pair K4 argument; a triangle consisting of three outsiders gives K4 with a removed anchor. Both exclusions use the four-nonbare trace having no isolates if the profile has no pivot, or that any bare spoke to a shared removed anchor prevents the mutual edge.

Thus the total assignment capacity is C=floor(u²/4)+u q+q(q−1). Let z count pure no-pivot cost-four outsiders, meaning exactly two S contacts, both bare. The pure graph on U has wedge bound
  sum_{s in U} binom(d_P(s),2)+2e(P) ≤ u(Δ−1).
Indeed each length-two path s–t–r with distinct endpoints needs an off-diagonal bare contact from p_s to the tr cell or from p_r to the st cell. Otherwise the two endpoint private representatives and the two pure outsiders can replace their three anchors. A contact can serve at most one wedge since P is triangle-free. Capacity is Δ−1−d_P at each private representative. Consequently e(P)≤floor[u(sqrt(8Δ−7)−1)/4] when Δ≥1.

Every other pure outsider uses at least one bare incidence at W. Every pure outsider uses two bare incidences at S, and the u private representatives use u more. Therefore take
  Z=min(C, floor[u(sqrt(8Δ−7)−1)/4]+sum_{W} b_s, floor[(sum_{S} b_s−u)/2]).
The number of no-pivot cost-four outsiders is at most M=floor[(C+Z)/2]. The other low-cost or cost-four outsiders consist of u private representatives and at most 2q other pivot-equipped vertices. All additional vertices have cost at least five. Since δ≥q plus the total excess above four, δ≥n−2k−M. Using sum_X c(x)=sum_{S}(d_s+b_s)−2e(G[S]) gives the order cap
  5n ≤ 8k+sum_{S}(d_s+b_s)−2e(G[S])+M.
One can combine this with the always-valid ordinary deficit cap 4n≤6k+sum_S(d_s+b_s)−2e(G[S])−q. If q=0 then M≤k²/8+O(k sqrt(Δ)), and the new cap genuinely improves the leading quadratic coefficient. It remains a quadratic bound, so does not alone capture the logarithmic improvement in Ramsey comparison.

## A general row obstruction at maximum-degree bare vertices

Keep arbitrary S as above. Let A consist of vertices in S all of whose ambient incident edges are bare and whose ambient degree is k. Let T⊂S−A be labels with ordinary private representatives p_t, and write m=|T|, a=|A|. For each a_0∈A and t∈T, there exists a vertex outside S adjacent bare to both a_0 and t. Indeed N(a_0) is an independent k-set, and t could join it unless it had a bare edge into it. The common witness is outside S because S has no bare internal edges.

Call an outsider a ready cell for (a_0,t) if it has exactly the two bare S contacts a_0,t and its other S neighbors are independent. It can then join S after deleting these two anchors. A cost-four or cost-five outsider with both bare contacts is automatically ready. Distinct cells are uniquely indexed by their two bare contacts; select one representative if necessary. Let T_i⊂T be the labels with a ready cell in row i∈A and let r_i=|T_i|.

For every pair t,u∈T_i whose p_t p_u is not bare, at least one off-diagonal bare contact from p_t to the (i,u) cell or p_u to the (i,t) cell is forced. Otherwise those two cells and both private reps can replace i,t,u. The two cells miss each other via their bare i-spokes, and each misses its own rep via its bare t-spoke. The reps have no retained S contacts. These facts exclude all mixed triangles relevant to the augmentation, even if the reps have a nonbare mutual edge. Each charged bare incidence is unique to its row and unordered label pair. Thus, with B the ambient bare graph on the m column representatives,
  sum_i [binom(r_i,2)−e(B[T_i])] ≤ m(Δ−1)−2e(B),
where B[T_i] denotes the induced graph on reps corresponding to labels T_i. In particular
  sum_i [binom(r_i,2)−floor(r_i²/4)] ≤ m(Δ−1).
If all rows are complete and a≥2, then
  a binom(m,2) ≤ m(Δ−1) + (a−2)floor(m²/4),
so for a,m linear in k and Δ≤k there is a contradiction for all large k.

Write σ as the sum over cost≥6 outsiders of floor(floor(c(x)/2)^2/4). A nonready witness of a missing label pair needs cost≥6 and can serve at most this many labels, so sum_i r_i≥am−σ. In particular if a,m are linear in k and σ=o(k²), the row demand is Ω(k³) whereas its capacity is O(k²). Thus no such maximum S exists. This extends the grid obstruction to unbounded degrees and unlimited costs on some outsiders, provided the weighted exceptional cost is controlled.

## One cell covering several columns

Suppose an outsider x has its bare S-neighbors exactly {i}∪J for one row i and several column labels J, and the remaining S-neighbors are independent. Suppose all relevant ordinary column representatives are mutually nonadjacent, for instance because there is a complete represented row forcing each to be a bare neighbor of one common row representative. For each simple ready cell (i,t) with t∉J, try removing {i,t}∪J and adding x, the simple cell, and all |J|+1 column representatives. The cells miss each other via their common bare i-contact, and each misses the representatives matching its own labels. The reps have no retained contacts and no mutual edges. Thus some off-diagonal bare edge is forced, either from x to p_t or from the simple cell to some p_j with j∈J. Distinct t force distinct edges, which can augment the simple-cell row demand without duplication.

A tight row capacity can also be impossible. If every available edge at an ordinary column representative is used by its own anchor, forced bare row representative edges, and the off-diagonal demands, then that vertex has degree k and all its incident edges are bare. If an unselected anchor has no bare adjacency to those prescribed neighbors, it joins the representative's independent k-neighborhood. In particular this happens when the row representatives have bare contacts only to their own row anchors and all the counted cells are ready on selected columns.

## Limitation

These inequalities record actual constraints on maximum free sets and do not rely on regularity or on an ambient link. They do not force a linear number of full-degree, entirely bare anchors or private representatives in a general counterexample. In the bare-free case the representative graph is empty. The unrestricted degree-13 order problem still needs a separate treatment of centers and residuals where these local configurations do not occur.
