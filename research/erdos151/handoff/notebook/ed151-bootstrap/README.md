# Bootstrap seeding for low-degree triangle components

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

For a K4-free graph G, consider components of its triangle–edge incidence system, retaining only edges in triangles. Every ambient triangle lies in one component. An ambient good edge coloring exists exactly when each component is good-colorable, regardless of shared vertices. The component degree of a vertex counts only incident edges in that component.

## Cascade

Start with a seed set A in one component C, regarded as deleted. Infect a vertex whenever at most seven of its component neighbors are still uninfected. The complement of the seed set is good-colorable if the process infects all vertices: restore the subsequently infected vertices in reverse order and apply the seven-neighbor spoke extension at each step. [Bikov, Theorem 8.2](https://arxiv.org/abs/1604.03716)

If maximum component degree is nine, infection of two adjacent vertices spreads from their edge. Every triangle sharing an infected edge contributes its remaining vertex, who has at least two infected neighbors and at most seven uninfected neighbors. Propagate along the whole triangle–edge component. If a vertex has component degree at most eight, seeding one of its neighbors starts the same cascade. For components of higher degrees, predelete all vertices of degree at least ten. If these deletions have already provided an infected edge, no further root is needed. If there is at least one high vertex but no infected edge, one additional neighboring low root always supplies an edge. A low neighbor of degree at most eight can instead be infected automatically, as can a degree-nine low vertex with two high neighbors.

## Three noncolorable components at order 67

Suppose G has 67 vertices and β(G)≤13, so every ambient degree is at most 13. Suppose every noncolorable triangle-edge component has maximum component degree nine. In each such component i, choose a minimal noncolorable subgraph F_i and discard its isolated vertices. Its order is at least 21 and its minimum degree is at least eight. Supports of distinct F_i are disjoint, since sharing a vertex would require at least 16 incident edges in different components. Thus there are at most three noncolorable components. Good components may be arbitrarily large or overlap these vertex supports. [Folkman order bound](https://ajc.maths.uq.edu.au/pdf/77/ajc_v77_p035.pdf)

* A component is of type A if some vertex of F_i has component degree at most eight. Choose its neighbor in F_i as a single root. It cuts at least eight nonbare incidences into F_i.
* Otherwise all vertices of F_i have component degree exactly nine. Choose the endpoints of an F_i edge as roots. This cuts at least 14 nonbare incidences into surviving vertices of F_i. Each F_i vertex has ambient weight w=d+b at most 17, because it has nine different nonbare neighbors.

Let counts of these types be a and b, let t=a+2b, m=67−t and r=67−Σ|F_i|. The union of seeds leaves a good coloring. Feed the surviving weights into the joint Goedgebeur–Radziszowski charge g_m from [DensityUpgrade.md](../ed151-dual-comparators/DensityUpgrade.md). Vertices in supports of F_i have w≤18, with at least 19b surviving type-B vertices capped at 17, and all others have w≤26. Each cut incidence within F_i gives at least s18, the minimum drop of g_m through weight 18. The resulting lower bound on the charge is
```
(m−r−19b)g_m(18) + 19b g_m(17) + r g_m(26) + s18(8a+14b).
```
A positive charge contradicts the two comparator deficiency inequalities. The exact arithmetic excludes the following upper off-support counts r.
```
a  b  max r excluded by the displayed bound
1  0  14
0  1  13
2  0  10
1  1  10
0  2   8
3  0   4
2  1   4
1  2   4
0  3   3
```
Three components force r≤4. The remaining case (a,b,r)=(0,3,4) has all |F_i|=21. Choose the seed edge in each F_i independently and uniformly. Each given F_i vertex is selected with probability at most 9/(8·21/2)=3/28. Every vertex of F_i has at most one edge of component i to vertices outside F_i since F_i already provides eight neighbors. Thus there are at most 63 directed potentially harmful edges from some support F_i to another, using edges of their origin component. The expected number with both endpoints selected is at most 63(3/28)²<1. Choose the seed edges so that none occur. The selected pair now cuts all its 16 remaining component incidences, giving six additional units of cut weight over the earlier bound across three components. The additional units can land at cap 26, so charge each at s26=31. The displayed bound in this case was −177, and 6·31>177. This closes order 67 for exactly three noncolorable components of maximum component degree nine.

## One high-degree component with a small independent high set

Suppose only one triangle-edge component is noncolorable, and all vertices in its full support have component degree at least eight. Let H be its vertices of component degree at least ten, and suppose H is independent in that component. Put h=|H|, 1≤h≤5. There may be arbitrary edges outside this component, including other colorable triangle components and bare edges.

If H itself starts a cascade, choose its h vertices as roots. All their at least 10h component edges leave the root set, and land in vertices capped at weight 18. Otherwise every low neighbor of H must have degree nine and exactly one neighbor in H. Choose one as an additional root. The full root set then cuts at least 10h+7 component incidences, because the extra root has component degree nine and contributes one internal root edge. Also there are at least 10h−1 surviving distinct low neighbors of H, each of weight at most 17. Use the same charge with this improved count and r the number of vertices outside the full component support. The maximum allowed r for a contradiction is as follows.
```
h   automatic start   one extra root
1        14                12
2        11                10
3         8                 8
4         4                 6
5         0                 4
```
This covers spanning supports with at most five independent high vertices and additional nonspanning examples. Independence can also be replaced in the automatic-start case by an explicit cut check. For example if h=5, H has an edge to start the cascade, and its weighted cut reaches 45, a spanning component is already excluded at order 67. The arbitrary unrestricted host need not have any of these local degree distributions.
