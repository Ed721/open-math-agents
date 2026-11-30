# Local edit obstruction around the 66-vertex Ramsey witness

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let β(G) be the largest order of an induced triangle-free subset containing no ambient bare edge. Every open neighborhood in a K₄-free host is free. Its induced graph has no triangle, and each of its edges belongs to a triangle with the center. Thus β(G)≥Δ(G).

**Checked result.** Let W be the 66-vertex Kolodyazhny triangle-free witness with independence number 13, in the vertex order of `kolodyazhny66.matrix`. Suppose a K₄-free graph G has at least 67 vertices and is obtained by retaining a residual W′ of W, adding arbitrary new vertices and edges while keeping all edges of W′, and keeping the indicated edited edges genuinely absent. Then β(G)≥14 in either of the following cases.

- W′ has all 66 vertices and differs from W by deletion of at most two edges.
- W′ is obtained from W by deleting any one vertex and no additional old edges.

The construction permits triangles and arbitrary added edges, including chords among old vertices. The claim is local to this witness and does not assert H(67)=14.

## General observations

To seek β≤13 one must have Δ(G)≤13. Call an old vertex frozen if its degree in W′ is 13, so it cannot acquire any new edge. A wholly frozen independent 13-set extends by any new vertex to an independent 14-set. In W itself 50 vertices have degree 13, fourteen have degree 12, and two have degree 11. In particular N_W(48)={7,12,22,25,33,34,54,58,60,61,62,64,65} is wholly frozen and independent. More generally, a frozen k-set yields the same obstruction at β=k whenever a triangle-free witness contains an independent k-set at full degree k.

If I is an independent 13-set of W′, all possible extra edges inside I have both endpoints in its trace on the old vertices with positive degree slack. An extra edge can be bare only if its endpoints have no common neighbor in W′. An extra triangle must have three old nonedges added, at least two degrees of slack at each endpoint, and no common neighbor of all three in W′ since G is K₄-free. Call a trace immutable if it contains neither a potential bare edge nor a potential triangle (these are only necessary conditions for an edit to be possible). Then I is free in all candidate graphs. In that case every new vertex must see at least one trace vertex or I extends to a free 14-set. An immutable old 14-set is already a witness.

## Retaining all old vertices

The induced subgraph on the 50 degree-13 vertices has 420 independent 13-sets. For all 420 one-edge deletions an independent 13-set avoids both deleted endpoints, so it stays frozen. Among the 87,990 two-edge deletions, the certificate scanner excludes the cases as follows.

| Test | Cases excluded |
|---|---:|
| An independent 13-set remains wholly frozen | 87,796 |
| Immutable singleton traces force at least fourteen different neighbors for every new vertex | 59 |
| Immutable singleton and two-vertex traces cannot all be hit by thirteen neighbors | 61 |
| Including larger immutable traces makes the hitting problem impossible | 5 |
| An immutable old 14-set exists | 69 |

In the last stage a candidate 14-set comprises endpoints of a deleted edge and twelve vertices avoiding both endpoints' residual neighborhoods and independent in the original W. This subset is independent in W′ and is certified immutable by the general test. The graph contains only three distance-at-least-three pairs before deletion, namely (0,53), (13,29), and (13,41). This motivates the paucity of eligible bare additions after a small number of edits.

## Omitting one vertex

For 63 deletions, an independent 13-set has total trace slack at most one. Such a set is immutable and cannot meet both of any two new vertices. For each of the three other deletions, three slack-one vertices carry immutable two-vertex traces forming the edges of a triangle. Each trace has a common old neighbor, so an added old edge between its trace vertices cannot be bare. There is no way to give the two new vertices a neighbor on each trace: each slack-one vertex can see at most one of them, which would give a proper two-coloring of that triangle.

| Omitted vertex | Triangle on degree-slack-one vertices |
|---:|---|
| 20 | 57, 45, 46 |
| 44 | 62, 25, 65 |
| 51 | 17, 46, 47 |

## Replay

```sh
python3 vertex-cert.py kolodyazhny66.matrix vertex-cert.json
python3 forced.py kolodyazhny66.matrix
```

The first command verifies explicit independent sets for all 66 vertex omissions without searching. The second enumerates the small deletion budgets and verifies the five exclusions in the table. Replay on the original test machine used Python with assertions enabled. No SAT solver or external graph databases are required. The results have not been formalized in Lean.
