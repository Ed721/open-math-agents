# Threshold multiplicity and one-edge comparators

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Let G be K4-free with n=R(3,k+1) and β(G)≤k. Suppose deleting e=xy leaves a red/blue edge coloring with no monochromatic triangle. Write F_R,F_B for the triangle-free graphs formed by one respective color and all original ambient bare edges. A page is a common neighbor of x,y in G. Let C_R,C_B be the pages whose two spokes are both red or both blue, respectively. Other pages have mixed spokes. The page set is independent, since an edge between pages makes K4 with x,y.

Every independent (k+1)-set of F_R must contain x,y and a page in C_B. Indeed it is not ambient free, and any ambient triangle avoided by F_R must use the deleted edge; the two unselected spokes are then blue. Similarly every maximum set of F_B contains x,y and a red page. Moreover α(F_R)=α(F_B)=k+1, since deleting either endpoint of an independent set makes it ambient free and the Ramsey threshold forces k+1. Thus both graphs become exact Ramsey extremizers on deleting either endpoint. If an opposite page set is a singleton, that page is also forced in all maximum sets.

## Threshold multiplicity and weighted page transversals

The primary threshold-multiplicity definition m(3,k+1) minimizes the *total* number of red triangles and blue (k+1)-cliques over all red/blue colorings of the complete graph on n. It is different from the asymptotic density problem. Recent primary work treats arbitrary targets and obtains general upper bounds via cloned-vertex extensions to K_n−e. It cites the earlier exact values m(3,4)=1, m(3,5)=4 and m(3,6)=2. Those do not supply lower multiplicity bounds at the large k needed here. [Primary threshold multiplicity paper](https://www.mdpi.com/2227-7390/14/19/3553)

Complete F_R+xy by assigning its edges red and all other pairs blue. The previously forced pair property destroys every blue (k+1)-clique. Red triangles are exactly the |C_R| pages at xy, so both |C_R| and |C_B| must be at least m(3,k+1).

There is also a local weighted refinement. For each w∈C_B let
```
cost_R(w)=min(|N_F_R(x)∩N_F_R(w)|, |N_F_R(y)∩N_F_R(w)|).
```
Call S⊆C_B a page transversal if every maximum independent set of F_R meets S. Add, for each w∈S, a spoke to the cheaper endpoint. These additions kill all maximum independent sets because every such set contains both endpoints. No triangle can use two added edges: distinct pages are nonadjacent and xy is absent. The number of triangles created is exactly the sum of the displayed costs. Consequently
```
min_{S page transversal} sum_{w∈S} cost_R(w) ≥ m(3,k+1).
```
The same holds for the other color. A zero-cost page transversal gives an exact comparison. In particular some blue page must have positive red codegree on both its spokes, and vice versa. Each positive witness is an extra ambient triangle on the spoke. For a singleton opposite page, both spokes of that specific page are mandatory positive witnesses. Triangle-free comparisons can thus exclude a host even when multiple unprotected pages remain, provided protected pages already form a transversal of maximum sets.

If all blue pages admit a zero-cost spoke, the same switch actually gives a good coloring without taking the Ramsey threshold. Recolor a zero-cost spoke of each blue page red. There is no new red triangle, by the preceding two-addition argument. Then restore xy blue because there are no remaining all-blue pages.

## Component flips and small books

In G−e, independently flip each triangle–edge incidence component, counting edges on no residual triangle as singleton components. To restore e red, for each page require at least one spoke blue. This is a 2-SAT instance on the component-flip variables. Same-component opposite spokes give a tautology; same-component identical spokes give a unit clause. A matching saturating all nontrivial page clauses in their variable-incidence graph is sufficient: satisfy each clause with its matching variable independently. In particular if every component contains at most two page spokes, Hall holds since each clause has two spoke incidences. Otherwise a failed extension forces an overfull subset of pages involving fewer residual components than pages.

If there are precisely two pages and G is noncolorable, in every good coloring of G−e all four spokes lie in a single residual triangle–edge component and the two pages are monochromatic in opposite colors. This follows because the only unsatisfiable two-clause 2-SAT system is a pair of opposite units. The rotation interpretation is that a unique monochromatic page in a color allows moving the missing edge from xy to either spoke of that page: color xy in that color, then omit the chosen spoke. The other color must provide a new obstruction at the new missing edge.

## A gap and codegree bound

Put δ=R(3,k+1)−R(3,k). Every triangle-free Ramsey extremizer on n−1 vertices with independence k has minimum degree at least δ−1, by deleting a closed neighborhood. Thus
```
2(δ−1) ≤ d_F_R(x)+d_F_B(x) = d_G(x)−1+b_G(x),
```
and the same holds at y. In the bare-free case this gives δ≤(k+1)/2. In either comparator, every nonendpoint adjacent to at least one endpoint must have degree at least δ, by deleting the adjacent forced endpoint and using the same minimum degree bound. A forced pair of very small common codegree is not in itself ruled out by these inequalities. The checks above supply extra local structural exclusions without assuming an unproved lower bound on pointwise Ramsey gaps.
