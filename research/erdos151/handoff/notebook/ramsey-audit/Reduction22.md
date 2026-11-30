# Checking the 32-vertex comparison from the 191 extremal order-22 graphs

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

For a triangle-free graph J of order 32 with alpha(J) <= 8, let x,y be nonadjacent degree-four vertices with disjoint neighborhoods A,B. Then H=J-(x,y,A,B) has 22 vertices and is triangle-free. An independent seven-set in H together with x,y gives nine independent vertices, so alpha(H)<=6. By the published order-22 classification, H belongs to the 191-graph input.

A rooted half is H plus four pairwise nonadjacent vertices a_i and a center adjacent to exactly those four. Write N_i for the neighbors of a_i in H. Each N_i is independent, exactly the condition for triangle-freeness. Each half has independence number at most seven if and only if for every I contained in {1,2,3,4}, alpha(H minus the union of the N_i for i in I) <= 7-|I|. Sets containing the center already have size at most 1+alpha(H)<=7, and sets avoiding it select some I. For sizes zero and one the bound holds automatically. The pair, triple and quadruple tests use thresholds five, four and three. Every a_i has degree at least four in a triangle-free order-27 graph of independence number at most seven. Otherwise its nonneighbors contain at least 23 vertices and therefore an independent seven-set by R(3,7)=23. Thus every N_i has size at least three. This is the only omitted size class in the generator.

The bitmask table uses alpha(0)=0 and alpha(S)=max(alpha(S-v),1+alpha(S-(v union N_H(v)))). Enumerating all masks with alpha(S)=|S| and |S|>=3, followed by increasing-index multiset enumeration and the subset tests above, generates every allowed labeled attachment, including repeats if admissible. The script needs no canonical labeling because it uses each input H with its supplied labeling and generates both attachments on that same labeling. One includes every pair across A and B whose masks are disjoint for the maximal graph. There is no other possible triangle involving a cross edge because A and B are independent, each center has neighbors only in its own four-set, and intersecting masks are disallowed. If the maximal graph has an independent nine-set, deleting edges preserves that set. Otherwise enumerate all subsets of its cross edges and directly test independence number at most eight. Enumerating all sets W of size 2 through 8 containing x,y tests external degrees three or four, disjoint outward neighborhoods, and whether the vertices with external degree three have a perfect matching. Enumerating independent eight-sets on J-x-y lets us test third four-set transversals directly.

Sources and hashes:

- Primary completeness theorem: S. P. Radziszowski and D. L. Kreher, On (3,k) Ramsey Graphs: Theoretical and Computational Results (1988), https://combinatorialpress.com/jcmcc-articles/volume-004/on-3k-ramsey-graphs-theoretical-and-computational-results/
- Data: https://users.cecs.anu.edu.au/~bdm/data/r37_22.g6
  SHA-256 228d886ee01b3003d90c768af57804954f7adccbca901a3eeb3c69ccc020e8c5
- /tmp/ramsey-audit/audit22.cpp
  SHA-256 2a9b2fdc26350c35ea041f8091888de1642a75faaf31663f33ab0c562416a21e
- /tmp/ramsey-audit/audit22.log
  SHA-256 062a499c2428384959c5233ea927a32c31aadd86072449910964bcaced299e95

Reproduce with g++ -O3 -std=c++20 audit22.cpp -o audit22 && ./audit22 < r37_22.g6. The test ran in 11.8 seconds on the original test machine through the original runner. It generated 477051 individual candidate masks (at most 2885 per base), 18120764 compatible pairs, 2708807 compatible triples, and 747 four-attachments in 71 cores. The 11711 unordered pairs produced 248 viable maximal comparisons, with 3536 cross subsets checked and 540 surviving. Exactly 540 candidate W of size two were found and none of larger size. No admissible third four-set occurred.

The Lean proof of R(3,7)=23 at archive revision a1d012742292c9245e3fc212541995ac29f5aa6c uses one certified 22-vertex witness for the lower bound and a classification of intermediate 16-vertex graphs to exclude order 23. It supplies the numerical Ramsey bound but does not certify completeness of the 191 order-22 catalogue. A fully certified replacement would need a separate classification theorem up to isomorphism and a certified finite checker for the attachment and obstruction predicates. The procedure above isolates the former as the only census dependency and avoids any use of the 477142-graph catalogue.
