# Two roots in a 32-vertex Ramsey graph

Let J be triangle-free on 32 vertices with no independent nine-set. Fix nonadjacent vertices x,y of degree four whose neighbor sets A,B are disjoint. Write T for the 30 vertices other than x,y. We obtain two restrictions by exhaustive computation over the complete published 27-vertex Ramsey census.

1. Suppose x,y belong to W, where 2 ≤ |W| ≤ 8. If the neighborhoods of the vertices of W outside W are pairwise disjoint, each has size three or four, and the vertices with exactly three such neighbors admit a perfect matching in J[W], then W consists of x,y alone. The empty matching is allowed.
2. Every independent four-set in T disjoint from A and B misses an independent eight-set in T.

Deleting x and A leaves a triangle-free 27-vertex graph of independence number at most seven, since an independent eight-set there extends by x. Vertex y has degree four there. Exchanging x and y gives a second such graph. Removing both roots and their four-neighborhoods leaves a common 22-vertex graph U. Every rooted half is obtained by taking a graph from the 27-vertex census, marking a degree-four vertex, reading the graph on its 22 nonneighbors, and recording the four subsets of those 22 that are adjacent to its neighbors. The original catalogue lists all graphs of this order, including edge-deletable ones. [Catalogue](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html) · [Published counts by edge number, Table 3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v19i4p36/pdf/)

Group the halves by isomorphism type of U. Close the four recorded subsets under all automorphisms of the common labeled representative, ignoring permutations of the four neighbors. Glue any two halves from the same group. Remaining undecided edges run only from A to B. The two sets are independent, so any collection of cross-edges is legal exactly when both endpoints of each edge have disjoint neighborhoods in U. Adding all legal cross-edges first is safe. If that graph has an independent nine-set, every subgraph below it has one. Otherwise examine its edge subsets. This procedure includes every J in the statement. It may repeat isomorphic outputs.

| Stage | Count |
|---|---:|
| 27-vertex census entries | 477,142 |
| Choices of degree-four vertex | 625 |
| 22-vertex underlying graph types | 71 |
| Pair presentations after alignment | 11,711 |
| Maximal cross-edge presentations without an independent nine-set | 248 |
| Cross-edge subsets of those presentations | 3,536 |
| Presentations surviving the nine-set test | 540 |
| Surviving choices of W larger than two | 0 |
| Disjoint independent four-sets meeting every independent eight-set on T | 0 |

The reference checker uses nauty 2.8.8 for canonical labeling and automorphisms, tries every cross-edge subset of the 248 viable maxima, and directly enumerates every candidate W of orders two through eight and every relevant four-set in T. A separate run used explicit backtracking for isomorphisms, common-neighbor closure for W, and an independent-set search after removing the four-set. The counts and conclusions agreed. These are external finite computations. The 27-vertex catalogue completeness and its use here have not been certified in Lean.

## Reproduction

Download the 27-vertex graph6 gzip linked on the catalogue page. The compressed file has SHA-256 `9a2e9723342872c95327c5bc194f5d22764b87f079047bcffcba359abf5cc7b5`. Build nauty 2.8.8 and point the compiler at its build directory.

```sh
g++ -O3 -std=c++20 -I"$NAUTY_DIR" census32.cpp "$NAUTY_DIR/nauty.a" -o census32
gzip -dc r38_27.g6.gz | ./census32
```

## Transfer to Erdős 151

Assume the ambient hypotheses of [the prescribed-star lemma](Rooted48.md), and let W be the core vertices in a bad 32-vertex remainder R. If W contains an ambient nonadjacent pair x,y, color their nonbare spokes blue and retain red and bare edges to obtain J. The edges from W to its complement in R are bare. Each vertex in W has exactly four bare neighbors, with all these four-sets pairwise disjoint. The internal bare edges form a matching, so each W-vertex has three or four neighbors outside W. The three-neighbor vertices are exactly its matching's endpoints. The first census test applies. Consequently W consists of x,y, each has only its four bare neighbors in R, and all eight of its core neighbors lie outside R. If W has no nonadjacent pair, it forms a clique and hence has at most three vertices.
