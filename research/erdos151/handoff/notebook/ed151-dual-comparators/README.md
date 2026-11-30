# Two simultaneous Ramsey-extremal comparators

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free, k=β(G), b(x) the ambient bare degree, and M(k)=R(3,k+1)−1. Suppose G−a admits an edge two-coloring with no monochromatic triangle. Form R and B using the two respective color classes of nonbare edges and putting every retained original bare edge into both. Both graphs are triangle-free because an ambient bare edge lies in no ambient triangle. Their independent sets are ambient free. This applies if a is an endpoint of an edge whose deletion admits a good coloring.

If G fails the Erdős 151 comparison, then n>M(k), whereas the existence of either residual comparator gives n−1≤M(k). Thus m=n−1=M(k), and both residual independence numbers are exactly k. This does not need an independent counterexample minimality hypothesis.

## Exact finite consequences

Put w(x)=d_G(x)+b(x), and W=Σ_x w(x)−2w(a). The sums of degrees in R and B total W, so one has at most floor(W/4) edges. Shearer's discrete bound for a triangle-free graph states alpha≥Σ f(d(v)), where f(0)=1 and
  f(j)=[1+j(j−1)f(j−1)]/(j²+1).
At the finite degrees in use the sequence is decreasing and discretely convex (the included checker verifies it). Use linear interpolation F. Thus a sufficient exact contradiction is
  m F(2 floor(W/4)/m) > k.

If G is bare-free, W≤km−d_G(a). The archived Ramsey witnesses checked in check.py rule out k=2..30 and 32..33 using even W≤km. For k=31 and m≥219 the same applies; at m=218 the extra loss d_G(a)≥8 suffices, giving the exact rational result slightly above 31.0128. Such a degree holds automatically if G is not good-colorable but G−a is: every edge-minimal triangle-Ramsey subgraph contains a, with active degree at least eight. The case k≤1 is immediate because any triangle has a free pair, whereas triangle-free graphs satisfy the comparison by definition. Thus all bare-free counterexample budgets through 33 are excluded under the single-deletion condition, including every bare-free edge- or vertex-minimal triangle-Ramsey graph in that range.

At k=13, suppose a noncolorable G has a spanning minimal triangle-Ramsey subgraph F. Every vertex in it has at least eight core neighbors, so w(x)≤18. With m≥66 and d_G(a)≥8 the same calculation excludes β≤13. Thus for the H(n)=14 threshold, *any vertex-minimal noncolorable G* satisfies the comparison without regularity or bare-degree assumptions. A vertex-minimal graph has a spanning edge-minimal core because deleting any vertex destroys the obstruction. More generally with r outside a chosen core containing a, use W≤18m+8r−8, or improve it by replacing the floor rate 8 per active vertex by the actual core degrees. The check permits up to respectively 0,4,8,13,17 outside vertices at orders 67,68,69,70,71.

## Asymptotic degree rigidity

Suppose such failures occur along k→∞ with mean bare degree o(k). Hefty–Horn–King–Pfender give M(k)≥(1/2−o(1))k²/log k. Each comparator must have mean degree at least (1/2−o(1))k, or Shearer gives alpha>k. The sum of the two means is at most k+o(k), so both means are (1/2+o(1))k, and M(k)=(1/2+o(1))k²/log k. A bare-free hypothesis therefore forces the conjectured lower Ramsey constant exactly along any such obstruction sequence.

There is quantitative stability in the degree sequence. For x=d_R(v)/k∈[0,1], the normalized contribution (k/log k) f(d_R(v)) is at least (1−o(1))[4−4x+4(x−1/2)²], uniformly over vertices. For x≥0.1 use f(d)∼log(d)/d and 1/x−(4−4x)=(2x−1)²/x. For smaller x use monotonicity to bound from below by the contribution at 0.1k. The sum of normalized contributions is at most (2+o(1))m by alpha≤k and the Ramsey asymptotic. Combining with the mean degree shows that the average squared deviation of d_R/k from 1/2 is o(1). The same holds for B; almost every vertex has essentially half its degree in each comparison, with total degree essentially k.

The explicit continuous Shearer formula also gives in the bare-free case
  M(k) ≤ k²/[2(log k−log 2−1)+O(log k/k)].
A Ramsey construction with quantitative independence at most sqrt(n log n)(1+o(loglog n/log n)) would exceed this after inversion. Such a rate is not implied by the fixed-epsilon two-bites theorem. Its proof uses an epsilon-squared margin against lower order error terms.

## Large cross-codegree and nonprincipal spectral moment required

Continue with mean bare degree o(k/log k), which includes bare-free. Vertex sampling with p=3k/(2n), deleting one vertex per retained bare edge or triangle, gives
  k≥np−e_bare p²−T(G)p³,
and the bare term is o(k). Thus T(G)≥(4/27−o(1))n³/k². Removing a loses O(k²) triangles, negligible in this scale.

Let R,B also denote the adjacency matrices of the comparison graphs. No bare edge lies in any triangle. Every triangle of G−a therefore has a one-color pair of incident spokes and an opposite-color base. This gives
  2T(G−a)=tr(R²B)+tr(RB²).
At least one trace is at least T(G−a). Dividing it by the opposite-color degree sum, asymptotic to nk/2, shows that opposite-color edges have average common-neighbor count at least (2/27−o(1))k/log²k in one comparison color.

By matrix Cauchy–Schwarz, tr(R²B)≤sqrt(tr R⁴) sqrt(2e(B)). Thus in some color tr R⁴≥(1/729−o(1))k⁵/log⁵k. The leading eigenvalue contributes at most k⁴, negligible. Hence the largest absolute eigenvalue excluding the leading one is at least (2/27−o(1))k/log²k. This rules out quasi-random pairs, even though the two normalized degree sequences become asymptotically balanced. These spectral and codegree conditions do not force sparse cuts at the known scale.

## Primary inputs

- Shearer, first and discrete independence bounds: https://www.sciencedirect.com/science/article/pii/0012365X8390273X and https://www.sciencedirect.com/science/article/pii/0095895691900804 .
- Hefty–Horn–King–Pfender, R(3,k) lower bound: https://arxiv.org/html/2510.19718v3 .
- Coniglio et al., explicit large Ramsey witness Table 7: https://arxiv.org/html/2608.18769v1#S7.T7 .
- Satyajeeth Suresh Kannan, explicit 240-vertex witness and M(33)≥243: https://doi.org/10.5281/zenodo.23552014 (latest archive https://doi.org/10.5281/zenodo.24482782). Independent exact computation is reported at https://carlostoledo.co/reports/ramsey-graphs.html .
- Ramsey witness data at smaller budgets use Kolodyazhny's independently checked 66- and 73-vertex matrices, Exoo's witness collection https://cs.indstate.edu/ge/RAMSEY/ , Wu–Su–Luo–Xu https://doi.org/10.1016/j.aml.2008.04.010 and https://doi.org/10.37236/474 , Nagda–Raghavan–Thakurta https://arxiv.org/abs/2603.09172 , and Xu–Xie–Radziszowski gluing https://www.cs.rit.edu/~spr/PUBL/paper45.pdf .
