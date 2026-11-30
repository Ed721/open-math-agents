# Order-eleven triangle transversals

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K₄-free, D meet every triangle of G, and P=G−D. A red-blue edge coloring with no monochromatic triangle gives the Erdős 151 inequality by keeping red and bare edges. The bare edges lie in no triangle. Every triangle loses at least one vertex in any independent set of the retained graph.

## Positive certificates

The baseline arc certificates are as in the existing graph order-ten argument. Select oriented blue edges with at most one arc into each head. Every triangle in D has one or two blue edges. For any red edge joining two heads the arcs' endpoints include a triangle. Color a spoke px red iff an arc into x has its tail adjacent to p. Color P red. A three-vertex check gives bichromatic triangles with one p in P. Further, if two vertices of P both send red to x they see the common tail into x, so cannot be adjacent by K₄-freeness.

More templates follow from the clique deletion theorem when deleting a clique C from D leaves a triangle-free graph or a graph with a universal vertex. In the first case partition G−C into D−C and P. In the second case, let y be the universal vertex in D−C and put all its neighbors in G−C in the first part, including its P-neighbors. This part is triangle-free by K₄-freeness. The remainder consists of an induced subgraph of P and the now-isolated y, so is also triangle-free.

There is an additional direct certificate whenever D is a join I∨H, with I nonempty independent and H triangle-free. Color H-edges blue and joining edges red. A P-vertex seeing I sends red to I and blue to H. Its H-neighbors are independent by K₄-freeness. A P-vertex missing I sends red to H. For an adjacent pair of P-vertices meeting I, their common D-neighborhood cannot meet both sides of the join. Thus their shared spokes do not force incompatible colors of the P-edge. A pair missing I at both endpoints has only red spokes, and a pair of mixed types has no agreeing spokes. Each P-edge can be colored independently.

All remaining templates are checked using triangle-free neighborhood masks. In the full template there is one spoke color for every mask and vertex in it. For an exterior edge with endpoint masks M,N the intersection must be independent, by K₄-freeness. Such a pair may not share both an all-red coordinate and an all-blue coordinate.

## Lossless reduction to dominating masks

Extend any triangle-free mask M with vertices anticomplete to the current mask until none remain. The result M* is a dominating triangle-free mask. Every added vertex is isolated in U[M*]. An edge internal to M*∩N* would therefore already be internal to M∩N. Thus for masks with independent overlap, their chosen dominating extensions likewise have independent overlap. A valid palette for the dominating masks gives a palette on all masks by restriction. Conversely any full palette restricts to a valid one on dominating masks. This extension preserves every one-exterior-vertex triangle condition as well.

## Replay

Run `bash run-fast.sh` with nauty 2.8.8's `geng` in `NAUTY_DIR`. Run `bash solve-all.sh` with CaDiCaL headers and library under `CADICAL_DIR`. The Python replay checks the resulting expanded palette directly against all ordinary masks. Use normal Python so its assertions are enabled. The scanner uses fixed-width bitsets for arc compatibility, and independently validates every accepted certificate against the mathematical definition.

## Why an infeasible full palette would be a genuine coloring obstruction

For fixed D, introduce a copy of every admissible mask above each vertex i of a triangle-free graph L of sufficiently large chromatic number. The new vertex (i,M) has precisely M as neighbors in D. Join (i,M) to (j,N) iff ij lies in L and M∩N is independent in D. This graph is K₄-free. A K₄ with one exterior vertex would require a triangle in its mask, with two would require an edge in an allowed intersection, and with three or more would contradict the exterior being triangle-free. In any good coloring each i is labeled by all its spoke colors. If χ(L) exceeds the finite number of such labels, some adjacent i and j have equal labels. Their shared label gives a palette passing all constraints. Thus feasibility is equivalent to universal good edge colorability for the fixed template, including unrestricted triangle-free exteriors. An infeasible template would have been an edge-coloring obstruction, without itself deciding the Erdős 151 inequality.

## Census totals

| geng residue | K₄-free templates | Arc certificates | Clique deletion and pivot | Independent joins | Mask instances |
|---:|---:|---:|---:|---:|---:|
| 0/4 | 31,916,455 | 31,916,229 | 7 | 11 | 208 |
| 1/4 | 33,512,933 | 33,512,733 | 1 | 7 | 192 |
| 2/4 | 38,581,088 | 38,580,782 | 5 | 21 | 280 |
| 3/4 | 34,881,828 | 34,881,561 | 4 | 16 | 247 |
| Total | 138,892,304 | 138,891,305 | 17 | 55 | 927 |

To apply the result to a transversal of at most eleven vertices, add isolated vertices to its template and restrict the certified coloring to the original host. The exterior can have arbitrary size.

All 927 required palettes passed the independent Python replay, and a second run obtained and independently replayed full palettes for all 72 structurally handled entries. Thus every one of the 999 arc misses has a machine-checkable arbitrary-exterior palette as well. Replay the shipped model records without a SAT solver with the commands below.

```sh
(cd artifacts && sha256sum -c SHA256SUMS)
python3 replay.py artifacts/remaining.g6 artifacts/models.jsonl.gz
python3 replay.py artifacts/structural.g6 artifacts/structural.jsonl.gz
```

The unoptimized reference arc checker was also run on all 999 misses and agreed on each. A second full scan with that slower implementation was stopped after the optimized census and the independent checks completed. The finite results use nauty 2.8.8 and have no Lean formalization.
