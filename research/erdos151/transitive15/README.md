# Vertex-transitive graphs at the H=15 rung

Let G be a vertex-transitive K4-free graph on n vertices with H(n)=15. Write β for the greatest order of a vertex set with no ambient triangle and no ambient bare edge. Then β≥15.

The order-73 triangle-free Ramsey witness with independence at most fourteen gives n≥74. The project has already established the exact comparison at all orders for maximum degree at most eleven, the degree-eight good edge-coloring theorem, and the seven marked eight-vertex links. Every marked eight-vertex link has at most twelve edges. Every edge-minimal triangle-Ramsey core has minimum degree at least eight on its support, its edges belong to at least two core triangles, and the global sum of link edges is at least three times its edge count by the triangle-incidence rank inequality. Thus its total surplus Σ_v(2t_F(v)−3d_F(v)) is nonnegative.

Assume β≤14. Each open neighborhood is free, so the regular degree d is at most fourteen. Its bare degree b is also uniform, since automorphisms preserve ambient triangles and bare edges. If d−b≤8, color the nonbare subgraph well and add all ambient bare edges to one color class. This gives a triangle-free comparison whose independent sets are free. Hence only d−b≥9 need be considered. By the existing exact comparison we can also assume d≥12.

The degree and rank inputs are given in [RegularFourteen](../RegularFourteen.md) and [DegreeNine](../DegreeNine.md). The order-73 matrix is listed among the [Ramsey witnesses](../degree11/README.md).

## Counting around a regular center

For a center v write S=N(v) and X=V(G) minus ({v}∪S). Give each x∈X cost c(x)=|N(x)∩S| plus its number of bare S-spokes. The exact count is
    Σ_X c = (d+b)(d−1)−2t_G(v).
The ordinary crossing count subtracts twice the link edges and the d center spokes. No link edge is bare, so the bare crossing count subtracts only b center spokes.

An outsider is untouched-compatible if adding it to all of S gives a free set. For each other outsider with c≤3, split deficit 4−c among pivots (neighbors s for which x joins S minus s). The exhaustive list is one bare spoke (cost two, one pivot weight two), two nonbare spokes to adjacent link vertices (cost two, two pivots weight one), a bare and a nonbare spoke (cost three, bare endpoint weight one), a three-vertex path trace (cost three, middle vertex weight one), and an edge plus isolated vertex trace (cost three, two pivots weight one half).

For a fixed pivot s, all users see s. Their pair readdition conflicts are witnessed by an ambient edge xy and a common retained S-neighbor z; their edge is nonbare through s. The conflict graph is a triangle-free subgraph of G[N(s)]. Weight-one and weight-two users have no conflicts: in the bare-spoke cases they do not see other users; in the nonbare cases all retained neighbors see s, so a conflict would make a K4. An independent set of users can join S minus s, since they span no triangle and pair compatibility handles all mixed triangles. If r=14−d, their conflict graph therefore has independence number at most r+1. For r=0,1,2 the weight sent to s is at most 2,4,6 respectively. Indeed if k isolated users of weight at least one are present, their total is at most 2k, and all others have weight one half and independence number at most r+1−k. The maximum order of a triangle-free graph with independence number at most 0,1,2,3 is 0,2,5,8, respectively. Applying these cases establishes all three bounds.

The untouched-compatible deficit is zero for d=14, at most eight for d=13, and at most 32 for d=12. At d=13 the untouched group is a clique. With at most two members the loss is at most eight. If there are three, each edge of their triangle is nonbare and each pair must share a retained witness in S. These three witnesses are distinct, or any repeated witness sees the whole triangle and gives K4. Thus each outsider has cost at least two, for deficit at most six altogether. At d=12, any ambient independent three-set of untouched outsiders joins S and would give size fifteen. Their ambient induced graph is K4-free, so by R(4,3)=9 this group has at most eight members.

Consequently the three lower bounds for the weighted sum c are 4n−88, 4n−116 and 4n−156 at d=14,13,12, respectively.

## Boundary cases

At d=13, b≤4 and n≥74, the preceding bounds give
    2t_G(v) ≤ 17·12−(4n−116) ≤ 24.
At d=12, b≤3 and n≥74 they give
    2t_G(v) ≤ 15·11−(4n−156) ≤ 25.
At d=14, b≤4 and n≥74 they give
    2t_G(v) ≤ 18·13−(4n−88) ≤ 26.
In all three cases every core-degree-eight vertex has nonpositive surplus from its marked eight-vertex link. Every higher core degree gives negative surplus even if 2t_F(v) reaches 26. This contradicts nonnegative total surplus unless the entire core has degree eight, which contradicts its colorability.

If d=14 and b=5, the analogous bound is 2t_G(v)≤335−4n. For n≥77 this is at most 27, and the largest even value is 26, so the same surplus argument closes those orders. The nonbare graph has degree nine, so n is even. Thus n=74 and 76 alone remain.

## The uniform nine-regular nonbare graph

Write B for the nonbare subgraph, which is vertex-transitive, K4-free and 9-regular. The triangle count per vertex t of B is constant. The triangles of B are exactly those of G. By the marked degree-eight link bound and degree-eight good coloring, a minimal core must have a degree-nine vertex with at least fourteen link edges. At that vertex all nine B spokes are in the core. Its core link is marked because any extension of the coloring on the link to the deleted spokes would color the entire core. An ambient link containing a marked spanning sublink is marked too: extend a nonextendible precoloring arbitrarily to the extra link edges. Hence every B link is one common marked type on nine vertices with at least fourteen edges and minimum degree at least two.

Counting triangles gives 3|nt. At n=74 or 76 this implies 3|t. The complete marked-link census has 14 types at 14 edges, four at 15, one at 16, and none denser. Thus t=15. To reproduce the counts, generate all triangle-free 9-vertex links of minimum degree at least 2 with the explicit interval using nauty 2.8.8, then check all possible link and spoke precolors via the local verifier:
    geng -qtd2 9 14:20 | python3 verify_links.py

For a B edge its rank is its number of ambient triangles, which is the degree of its position in either endpoint link. Let W(i,j) count the link edges connecting positions of ranks i,j in one link. A triangle of B with edge ranks a,b,c is counted through its three unordered pairs (a,b), (b,c), (c,a) in the global wedge totals nW.

- H?B@xzw has W supported on 24,25,34,35,44. Rank five occurs, but can pair only with rank two or three. None of 22,23,33 is supported, so no full triangle containing five can exist.
- H?bF`xw has W(3,3)=3 and W(3,4)=12 only. Each mixed triangle must have ranks 334. There must be 6n such triangles to cover mixed wedges, and each needs one equal wedge, exceeding the available 3n.
- H?bfBo] has W(2,4)=2, W(3,3)=1, W(3,4)=10, W(4,4)=2. Rank two forces triangles of type 244, consuming n of the 44 wedges. The mixed 34 wedges need 5n triangles of ranks 334/344, but only 2n equal wedges of ranks 33 or 44 remain.
- H?opvbE has W(3,3)=4, W(3,4)=10, W(4,4)=1. There are exactly 5n mixed triangles. Each uses an equal wedge, and together they exhaust all 5n equal wedges. Thus every triangle is mixed 3/4 and coloring by rank gives a good coloring.

The first three cases are impossible. The fourth gives the required comparison. This finishes the H=15 rung.

The same wedge count rejects the only 16-edge marked link H?rF`zo, with W(3,4)=12 and W(4,4)=4. Every mixed triangle would have rank type 344, so 6n mixed triangles would need 6n equal wedges rather than 4n. Therefore the degree-nine nonbare vertex-transitive branch, at any order, could remain an obstruction only at t=14 with 3|n.
