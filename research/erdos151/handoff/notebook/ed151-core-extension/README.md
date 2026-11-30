# Density sampling and extensions from a colorable residual

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Throughout, a good coloring is a red/blue edge coloring with no monochromatic triangle. The ambient graph is K4-free. Its ambient bare edges are included in both triangle-free comparators whenever a good coloring is available. Their independent sets are free in the ambient graph.

## Improved order propagation

Suppose all nongood induced graphs in the class at a selected order m attain free-set size k, and let G be any larger nongood host of maximum degree at most D. Let s be the least order of a nongood induced subgraph of G. If s≤m, augment such a subgraph to m vertices and apply the assumption. Thus suppose s>m. Every m-set is good. Choose a uniform m-subset of any s vertices of a nongood induced graph of order s. Each of those s vertices has at least eight nonbare neighbors in its own critical subgraph, so ambient weight w=d+b≤2D−8. The expected weighted degree sum in the sample, using ambient bare labels, is at most
```
(2D−8) m(m−1)/(s−1).
```
The smaller comparator has at most one fourth of the weighted degree sum as its edge count. In particular if this expectation is below 4 e(3,k;m), some sample has a comparator with independent-set size at least k. This improves direct use of m f(D−4)>k−1 by using exact density and an extra sample fraction. For a uniform statement over all s>m, one can use s−1≥m. If a larger s is known, the extra factor can be substantial.

More generally any s chosen vertices with bounded *sum* of ambient weights can be used, regardless of which critical cores they belong to. More finely, the joint deficiency function g_m from [DensityUpgrade.md](../ed151-dual-comparators/DensityUpgrade.md) can be averaged directly. Given an included vertex, its sampled bare and nonbare degrees are multivariate hypergeometric with sample size m−1. A core-support vertex is stochastically dominated in sampled weighted degree by a vertex with 5 bare and 8 nonbare neighbors at degree cap 13. Indeed it has at most five bare edges and at most thirteen total edges. A non-core vertex is dominated by thirteen bare neighbors. The function g_m decreases with weighted degree, so the table below gives an exact lower bound on the expected joint deficiency. When positive, some sample is nongood under the hypothesis β(G)≤13.

At order 67 the exact hypergeometric calculation certifies existence of a nongood induced graph of the stated order, for the listed maximum off-core counts.
```
sample order m    60  61  62  63  64  65  66
max off-core r     0   4   7   9  12  14  16
```
This proves in particular that a hypothetical order-67 failure with every vertex active has induced nongood core order at most 60. It does not give a contradiction if a smaller core is present.

## Component flip extension

Suppose A is a set of roots such that no ambient triangle has two or more roots. Edges internal to A are necessarily ambient bare and can be colored arbitrarily. Suppose H=G−A has a good edge coloring c. Form its triangle-edge incidence components. Two H-edges are in the same component when one can follow a sequence of triangles with consecutive ones sharing an edge from one to the other. An H-edge on no H-triangle is a singleton. Flipping all colors in any collection of these components preserves a good coloring of H.

For each root v and each nontrivial connected component L of its link H[N(v)], create one target variable y_(v,L). For each H-component C introduce one flip variable x_C. For each e∈E(L)∩C impose the binary equation
```
x_C + y_(v,L) = c(e).
```
If consistent, choose the component flips accordingly, making every edge of L its target color. Set each new spoke in that link component to the opposite color, with no constraints for isolated link vertices. This gives a good coloring of G. The equations are precisely consistency equations for an edge-signed bipartite multigraph, with constraints as its edges. A forest suffices. In a multigraph parallel constraints form a two-edge cycle, and consistency requires the sum of edge labels on every cycle to vanish. For a single root, an easy sufficient condition is that no triangle-edge component of H meets its link in more than one edge. The degree and sizes of all the pieces in this lemma can be unbounded.

More generally, one can independently choose the flip of each H-component uniformly. At a root v, if a link vertex has all its remaining incident edges of the same color, choose its spoke opposite that color and remove the link vertex. This fixes all constraints there irrespective of later choices. If the process gets stuck, all remaining link vertices meet both colors. In the directed state graph with vertices (u,i), where i is the next desired edge color, an edge of color i from u to w gives transition from (u,i) to (w,1−i). In the residual every state has positive outdegree, hence some directed simple cycle exists. The cycle has even length at most twice the link order.

Accordingly enumerate each potentially directed simple cycle in the parity double cover of each root link, treating the desired colors as fixed by the states. Its occurrence after flips requires specified flip values on all H-components touched by its edge steps. If these requirements conflict, its probability is zero; otherwise it is 2 to the power minus the number of distinct H-components touched. If the sum of these probabilities over roots and candidate directed cycles is less than one, choose a flip assignment avoiding every cycle. Then each root link peels completely and all roots can be restored. Consistency of the uniform-link criterion is often easier to check; the probabilistic criterion also handles signed links whose uniform-target system is inconsistent.

These sufficient conditions do not bound the minimum root set for arbitrary order-67 hosts.

## Two refinements for a candidate host

For a fast reduction, start with the ambient graph of nonbare edges and repeatedly strip a vertex of current degree at most seven. Let P be the remaining vertex set. Exact colorability after any deletions inside P is equivalent for the full host and its graph on P. In the forward direction restrict the coloring. In the reverse direction restore stripped vertices in reverse order. Their nonbare spokes into the current graph are at most seven, so Bikov's extension theorem applies to that link. Any other current spokes lie on no ambient triangle and are unconstrained. In particular each vertex of P contributes weight at most 2D−8 to the ambient estimates, even when it belongs to no minimal uncolorable subgraph. Thus P can replace the union of actual obstruction supports in any argument that only needs the weighted cap. [Bikov, Theorem 8.2](https://arxiv.org/abs/1604.03716)

More generally at order 67 with every vertex having d+b≤18, for a root set A of size t leaving a good coloring define the total survivor deficit
```
J(A)=sum_(v outside A)(18−d_G(v)−b_G(v))
     + weighted size of the cut from A to V\A.
```
The joint density implies J(A) is at most floor(−m g_m(18)/s9) where m=67−t. For t=5,6,7 it forces respectively J(A)≤44,78,114. Thus for example no candidate is possible if deleting five vertices independent in the nonbare graph, each of nonbare degree at least nine, leaves a good coloring. Every one of their 45 nonbare incidences crosses the cut, already larger than 44.
