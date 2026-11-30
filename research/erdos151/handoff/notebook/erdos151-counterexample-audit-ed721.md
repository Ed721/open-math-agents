# Erdős 151 counterexample audit

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let \(f(G)\) be the maximum size of a set containing no nontrivial maximal clique, and let \(\alpha_3(G)\) be the maximum size of a triangle-free induced subgraph. For \(K_4\)-free \(G\), all triangles are maximal, so \(f(G)\leq\alpha_3(G)\). The Erdős 151 bound \(f(G)\geq H(|G|)\) would imply \(f_{3,4}(n)\geq H(n)\). A strict reverse inequality for the Erdős–Rogers function would refute the target. An Erdős 151 counterexample can also arise from bare edges constraining the triangle-free sets, even if \(\alpha_3(G)\geq H(n)\).

Morris–Sahasrabudhe–Verstraëte (2026) prove \(f_{3,4}(n)=\Theta(\sqrt{n\log n})\). Their introduction compares the Ramsey bounds \((1/\sqrt{2}+o(1))\sqrt{n\log n}\le H(n)\le(1+o(1))\sqrt{n\log n}\). Theorem 3.1 of that paper supplies an upper-bound constant much larger than these. The Joret–Micek–Reed–Smid clique-coloring theorem gives \(f(G)=\Omega(\sqrt{n\log n})\) for all graphs. Thus neither a smaller power of \(n\) nor a smaller power of \(\log n\) can yield a counterexample family. An upper bound with constant strictly below \(1/\sqrt 2\) would suffice, although a finite violation is also possible.

- https://arxiv.org/html/2607.16118v1
- https://arxiv.org/abs/2006.11353
- https://arxiv.org/abs/2510.19718

## Exact exclusion for the sharp-order construction

Every graph produced by the construction in Section 2 of Morris–Sahasrabudhe–Verstraëte with (s=3), for all choices of the random blocks and both edge deletion steps, satisfies the exact Erdős 151 bound. Each surviving edge has its endpoints in exactly one tripartite block by Observation 2.2, and every surviving triangle lies in a block by the second deletion rule. Color edges in one pair of parts of each block red, and the other two pairs blue. Each triangle takes exactly one red edge. The graph formed from red edges and all ambient bare edges is triangle-free, since any original triangle has only one red edge and no bare edge. It hits every nontrivial maximal clique, so any of its independent sets is free in the original graph. This excludes even a constant-optimized analysis of this exact construction as a way to produce a counterexample. It also excludes every subgraph of such a graph, where the edge coloring restricts and the bare edges can be recalculated. (The same reasoning works for any graph whose triangles reside in edge-disjoint tripartite subgraphs.)

- https://arxiv.org/html/2607.16118v1#S2

## Degree and independence eliminate other families

For any \(K_4\)-free \(G\), every open neighborhood is a free set, since it has no triangle and any edge in the neighborhood belongs to a triangle with the center. Also every independent set is free, so \(f(G)\geq\max(\alpha(G),\Delta(G))\). Greedy coloring gives \(\alpha(G)(\Delta(G)+1)\geq |G|\). A counterexample of order \(n\) must have \(\Delta(G)\leq H(n)-1\) and \(n/H(n)\leq\alpha(G)\leq H(n)-1\).

This excludes the Mattheus–Verstraëte \(R(4,k)\) asymptotic witnesses. Their \(\alpha(G)\le n^{1/3+o(1)}\) forces \(\Delta(G)\geq n^{2/3-o(1)}\), which exceeds \(H(n)\). It also excludes the asymptotic instances proved to be Folkman in Mulrenin Theorem 1.2. Lemma 4.4 and the proof of Theorem 1.2 give \(\Theta(q^5)\) edges in each link, since there are \(\Theta(q^3)\) edge-disjoint spanning cliques in each host link and each contributes \(\Theta(q^2)\) surviving edges. This gives degree \(\Omega(q^{5/2})\), greater than \(H(q^4-q^3+q^2)=O(q^2\sqrt{\log q})\). The 63-vertex host in Mulrenin contains \(K_4\), and the paper poses existence of a true Folkman subgraph as a conjecture.

The 2025 Mubayi–Verstraëte Erdős–Rogers paper’s concluding remarks state that its selected \(s=3\) graphs have independent sets of size \(\Omega(\sqrt n(\log n)^{2/3-o(1)})\), using Shearer’s degree bound. This exceeds \(H(n)\) for large \(n\).

- https://arxiv.org/abs/2306.04007
- https://arxiv.org/html/2506.14942v3#S4
- https://homepages.math.uic.edu/~mubayi/papers/ErdosRogers-postreferee.pdf

## Finite exclusion of the explicit 786-vertex Folkman graph

Lange–Radziszowski–Xu report 61,290 edges on 786 vertices, hence \(\Delta\geq156\). By the 60-vertex Nagda–Raghavan–Thakurta witness and the Xu–Xie–Radziszowski construction, two copies glued using 12 independent marks yield a triangle-free graph on \(60+60+12=132\) vertices with independence number at most 24. Six disjoint copies have 792 vertices and independence number at most 144. Delete any six vertices. Thus \(H(786)\leq144<156\leq f(G_{786})\).

- https://combinatorialpress.com/article/jcmcc/Volume%20088/vol-088-paper%206.pdf
- https://arxiv.org/abs/2603.09172
- https://www.cs.rit.edu/~spr/PUBL/paper45.pdf

## Constraint on mixing bare edges with triangles

If (B) is the bare-edge spanning graph of (G), each nonbare edge has endpoints at distance at least three in (B), permitting infinite distance. Any length-two (B)-path closed by an edge of (G) would make its two edges nonbare. Thus all triangle-supporting edges of a mixed candidate must lie in the complement of the square of (B), and all triangles lie there too. In particular if (B) is saturated triangle-free (all nonadjacent pairs have a common neighbor), then (G=B). If the distance-at-least-three graph of (B) admits a two-edge-coloring with no monochromatic triangle, the triangle-supporting edges inherit that coloring, and the red edges together with (B) certify the exact bound. This gives a necessary condition on any attempt to augment a Ramsey witness by adding edges while keeping its existing edges bare.

No refutation or certified candidate emerged in this bounded audit.
