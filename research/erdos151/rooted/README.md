# Coloring across a triangle-free vertex set

Let a good edge coloring use red and blue and have no monochromatic triangle. Let P induce a triangle-free graph in a K₄-free graph G. The complement of P is denoted by U.

* If every component of U has at most eight vertices, G has a good coloring in which every edge of P is red. There is no bound on the number of components or the size of P.
* The same holds for components of size nine, provided each component is different from the complete tripartite graph K₃,₃,₃. For a component isomorphic to K₃,₃,₃ it suffices that at most fourteen vertices of P have neighbors in two of its parts.
* For any U of size at most ten, G has a good coloring with unrestricted colors on the edges of P. Consequently a set of at most ten vertices meeting all triangles suffices for the exact Erdős 151 bound at every order.

For the final implication, keep all red edges and all ambient bare edges. The resulting spanning graph is triangle-free. Its independent sets avoid all bare edges of G and omit at least one vertex of every triangle of G. An independent set of size H(n) is therefore free in G. These results use the finite checks below and have not been formalized in Lean.

## A short certificate for each component

On a component of U choose a set of blue edges and orient them. All other edges of the component are red. Require the following three properties.

1. Every triangle of the component contains one or two blue edges.
2. At most one arc enters each vertex.
3. For each red edge xy joining two heads, the two arcs ending at x and y together span a vertex set containing a triangle.

For an exterior vertex p, color px red precisely when an arc ends at x and its tail is also adjacent to p. Color every other spoke blue. For a blue inner edge both of whose endpoints see p, its head receives a red spoke from p. For a red inner edge xy, if both spokes were red, p would be adjacent to every vertex of the triangle in condition 3, producing a K₄. Finally, at a fixed head x every p with a red spoke to x sees the same tail. These vertices p form an independent set, being common neighbors of an edge. Hence all edges of P can be red. Distinct components give disjoint spoke assignments. No triangle uses vertices in two components of U.

A single vertex meeting all triangles has a simple certificate. Orient its incident edges outward and make them blue, and color other edges red. In this case any adjacent pair of heads forms a triangle with their common tail. This includes graphs with arbitrarily many vertices.

## The finite calculation

The program chooses an uncovered triangle and tries the two orientations of each edge. Once every triangle is covered it validates the whole certificate from its definition, including a separate direct check for a triangle on the endpoints of two arcs. The totals use nauty 2.8.8 to generate every unlabeled K₄-free graph of each order. Smaller orders follow by adding isolated vertices.

| Order | Graphs | Verified orientations | Remaining |
| ---: | ---: | ---: | ---: |
| 8 | 6,431 | 6,431 | 0 |
| 9 | 103,164 | 103,163 | 1 |
| 10 | 2,894,632 | 2,894,621 | 11 |

At nine vertices the remaining graph is K₃,₃,₃, with graph6 code `HFzf~z{`. Color the edges between two chosen parts A and B blue and the others red. Each p meets at most two parts because its neighborhood is triangle-free. Choose the part pair A,B with the fewest p meeting both. If at most fourteen vertices meet two parts, at most four meet both A and B. The subgraph of P they induce is bipartite. On one side of that bipartition color the spokes to A red, and on the other side color the spokes to B red. All other spokes are blue. Every triangle through a blue inner edge has one red spoke, and a triangle through a red inner edge cannot have two red spokes. Adjacent exterior vertices cannot send red to the same inner vertex.

At ten vertices the eleven remaining graphs have unrestricted color palettes. Each possible exterior neighborhood M induces a triangle-free graph in U. The certificate gives the colors on U and a set of red spokes for every such M. For adjacent p,q the intersection of their inner neighborhoods is independent. The checker verifies that for such pairs of neighborhoods there cannot be both a common vertex receiving two red spokes and a common vertex receiving two blue spokes. Consequently at least one color is available for pq. All exterior edges can be colored independently because P is triangle-free. This last step is specific to a single U; different exceptional components could make conflicting demands on the same edge of P.

To reproduce, put nauty's `geng` on the path and run these commands in this directory. Do not use Python's optimized mode when running the checker.

```sh
set -o pipefail
g++ -std=c++20 -O3 -Wall -Wextra arcs.cpp -o arcs
for n in 8 9 10; do
  geng -qk "$n" | ./arcs > "extra-$n.g6"
done
cat extra-9.g6
python3 verify_extra.py extra-10.g6 extra10.jsonl.gz
```

## A sharp obstruction when the exterior color is prescribed

There are K₄-free graphs with U=K₃,₃,₃ that cannot be colored well with every exterior edge red. This explains the single exception in the rooted order-nine table.

For each i of a triangle-free graph T with chromatic number greater than 2⁵⁴, and each of the 27 edges e of U, introduce a vertex (i,e) adjacent to the endpoints of e. Join (i,e) and (j,f) exactly when ij is an edge of T and e differs from f. The exterior maps to the triangle-free graph T. An exterior vertex has only two inner neighbors, and adjacent exterior vertices share at most one inner neighbor. The entire graph is K₄-free. Triangle-free graphs of the required chromatic number exist by iterating the Mycielski construction.

In a proposed coloring with red exterior edges, each i gives a vector of 54 spoke colors. Some adjacent i,j have the same vector. Each blue inner edge requires at least one red spoke from its exterior representative. Assign that inner edge to one endpoint receiving such a spoke in the common vector. Distinct blue edges cannot be assigned to the same endpoint, since the two corresponding exterior representatives at i,j and this endpoint would give a red triangle. Thus every subgraph of the blue graph has at most as many edges as vertices.

Each of the 27 inner triangles needs a blue edge, and a blue edge hits only three. The nine-vertex bound forces exactly nine blue edges and exactly one per triangle. Write x(a,b), y(b,c), z(c,a) for the zero-one indicators of a blue edge between the three parts. They sum to one on every triple. If all three matrices are constant, one whole K₃,₃ is blue. If, say, x varies between two rows at some column, subtracting the two triple equations shows that the two rows differ by the same nonzero constant at every column. They are respectively all ones and all zeros, and comparing every other row to them shows that it too is constant. The all-ones row forces all y to be zero. Each vertex a consequently sends all blue edges either to B or to C. At least two vertices choose the same side, giving a blue K₂,₃. If variation occurs in a column or another matrix, permute the parts to apply that argument. Both outcomes violate the subgraph edge bound. The obstruction concerns the prescribed red exterior only.
