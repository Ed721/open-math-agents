# Eleven vertices meeting every triangle

If a K₄-free graph has a set D of at most eleven vertices meeting every triangle, it has a good edge coloring. Consequently its largest free set has at least H(n) vertices, for every order n. The finite checks below run outside Lean. There is no bound on the triangle-free exterior P=G−D.

Add isolated vertices if necessary to make the template G[D] have eleven vertices. The [orientation certificate for ten vertices](../rooted/README.md) works at any order. The scanner tests that certificate and separately validates every orientation it accepts. A missed orientation sends the template to a second check.

For that second check, a template coloring gives both colors to each triangle. Each possible neighborhood mask M of a vertex in P induces a triangle-free graph in D, since G is K₄-free. The certificate specifies colors for all spokes from such a vertex to M. The checker verifies that each triangle containing exactly one exterior vertex has both colors.

For an edge pq inside P with masks M,N the intersection M∩N is independent in D, since an edge in the intersection would form a four-clique with p,q. A common vertex receiving two red spokes requires pq blue. A common vertex receiving two blue spokes requires pq red. The checker verifies for every pair of masks with independent intersection, including identical masks, that the two requirements cannot occur together. Color pq by an available color. These choices are independent since P contains no triangle. Every triangle of G has now been checked. One color together with the ambient bare edges yields the usual triangle-free spanning comparator.

## Census

Generation used nauty 2.8.8 in its four residue classes. The two shipped color checks cover every generated template.

| Residue | Templates | Orientation certificates | Remaining palettes |
|---|---:|---:|---:|
| 0/4 | 31,916,455 | 31,916,229 | 226 |
| 1/4 | 33,512,933 | 33,512,733 | 200 |
| 2/4 | 38,581,088 | 38,580,782 | 306 |
| 3/4 | 34,881,828 | 34,881,561 | 267 |
| **Total** | **138,892,304** | **138,891,305** | **999** |

For discovery it suffices to assign spokes to dominating triangle-free masks. Enlarge a mask by adding vertices anticomplete to it until the resulting mask dominates D. Every added vertex is isolated in the enlarged mask. Hence an edge in the intersection of two enlarged masks must already have belonged to both original masks. Restricting the resulting spokes preserves each triangle condition. The shipped checker tests the expanded palettes on all masks directly.

From this directory, with geng on the path:

```sh
set -eo pipefail
export LC_ALL=C
g++ -std=c++20 -O3 arcs_fast.cpp -o /tmp/erdos151-arcs11
for lane in 0 1 2 3; do
  geng -qk 11 "$lane/4" | /tmp/erdos151-arcs11
done | sort | cmp - exceptions.g6
python3 replay.py exceptions.g6 palettes.jsonl.gz
```

## Consequence for vertex-disjoint triangles

The comparison also holds when the graph has at most four pairwise vertex-disjoint triangles. Here is a packing argument that already reduces this case to ten transversals.

Take a maximum packing of t triangles and let P be the remaining vertices. For one packed triangle abc and each of its vertices u, let E_u consist of the edges in P whose two ends both see u. Edges from two different E_u cannot coincide, since the two anchors are adjacent and G has no K₄. Edges from two different E_u must intersect, since disjoint ones would replace abc by two disjoint triangles. If all three families were nonempty, choose one edge from each. Three distinct pairwise intersecting edges in the triangle-free graph P have a common vertex, which then sees a,b,c and gives a K₄. Consequently each packed triangle has a representative u for which E_u is empty.

Any independent subset of representatives can be added back to P while keeping P triangle-free. A triangle in the enlargement would use one representative and an edge in its empty family, or would use at least two adjacent representatives. If t=4, its four representatives contain a nonadjacent pair, so removing the other ten packed vertices meets all triangles. If t≤3, the packing already meets all triangles with at most nine vertices. More generally this gives a transversal of size at most 3t minus the independence number of the graph induced by the representatives.
