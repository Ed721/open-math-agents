# Extending two independent sets by their private neighbors

In a K₄-free graph an edge is bare if no triangle contains it. Write b for the maximum number of bare neighbors of a vertex, d for a bound on the maximum degree, and β for the largest free-set size. The exact Erdős 151 inequality holds at every order under any of these pairs of upper bounds.

| b | d |
|---:|---:|
| 0 | 20 |
| 1 | 18 |
| 2 | 17 |
| 3 | 12 |

With no degree bound, any bare-free counterexample must have β≥22 and cannot have β=23. The proof uses elementary counting and published Ramsey graphs. Its short arithmetic check is external to Lean.

## A counting bound

In a graph of order m, maximum degree D and clique number at most w, let J be a maximum independent set of size a. Every vertex outside J has a neighbor in J. A vertex with a unique neighbor j in J is private to j. Two nonadjacent vertices private to the same j could both replace j, so its private neighbors together with j form a clique. There are at most (w−1)a private vertices. Counting edges from J to its complement gives Da≥2(m−a)−(w−1)a. In particular

    a ≥ ceil(2m/(D+w+1)).

We use only this unweighted estimate.

## Three compatible independent sets

Choose a maximum independent set I of G of size A. Delete I and its ambient bare neighbors. In the residual R of order m take a maximum independent set J of size a. Then I∪J is free, since its induced graph is bipartite and every crossing edge is nonbare. Each vertex of R lost at least one neighbor in I, so its degree in R is at most D=d−1. The numerical arguments below only use d≥1.

Let p count vertices private to J in R, h count members of J of degree D in R, and s=(D+4)a−2m. The crossing-edge count above, keeping the degree deficits, gives

    s ≥ Σ_{j∈J}(D−deg_R(j)) + (2a−p) ≥ (a−h)+(2a−p).

The first term pays for every member of J below degree D, and the second pays for every member with fewer than two private neighbors. Thus at least a−s members of J have both degree D and two private neighbors. For such a j let i be its unique neighbor in I. Its two private neighbors are adjacent to each other, so both their edges to j are nonbare. At least one private neighbor x is nonadjacent to i, because i,j and the pair would otherwise form a K₄. This x can join I∪J. Its only J-neighbor is j, it has no bare edge to I, and a triangle using one member each of I and J would have to use i and j.

Choose one such candidate from each private pair. Each candidate has an I-neighbor and a J-neighbor outside the candidate set. The induced candidate graph has maximum degree at most d−2 whenever any candidates exist. An independent subset of candidates can be added simultaneously. The counting bound with clique number at most three therefore gives

    β ≥ A+a+ceil(2 max(0,a−s)/(d+2)).

There is a second bound on s. Choose J among maximum independent sets to minimize its degree sum in R. Any vertex private to a degree-D member of J also has degree D by the single-vertex exchange. If there are H vertices of degree D in R, then p≤H−h+2(a−h). Each degree-D vertex has just one neighbor in I. By the same private-neighbor bound for I, H≤2A. Combining this inequality with the previous count gives s≥max(0,a−floor(2A/3)). Indeed if h≤H/3 use s≥a−h. If h>H/3 then 2a−p≥3h−H and s≥a+2h−H>a−H/3.

## A bound using two copies of each vertex

Give each v two adjacent copies. For an ordinary edge join the equally labeled copies of its endpoints. For a bare edge join all four combinations. An independent set projects injectively to a free set because its labels supply a proper bipartition and exclude bare edges. The copy graph has degree at most 1+d+b. A clique with no repeated base vertex projects to an ambient clique. If a clique contains both copies of v, all other vertices in it project to bare neighbors of v. No two distinct bare neighbors of v are adjacent. Thus the clique number is at most four, or three when b=0. The counting bound gives

    β ≥ 4n/(d+b+6), or β ≥ 4n/(d+5) if b=0.

## Numerical deduction

For a potential counterexample write k=β and M(k)=R(3,k+1)−1. Then n≥M(k)+1. Every open neighborhood is free, so we may replace d by min(d,k). We have A≥ceil(2n/(d+4)) and m≥max(0,n−(b+1)A). Both inequalities for s and the two-copy bound can be used at the smallest candidate n, M_lower(k)+1, since increasing n only strengthens all exclusions. For a fixed A,a, substituting the lower bound on m increases s, which weakens each test.

The [comparison script](compare.py) rules out all possibilities for 13≤k≤22 in the four classes above. Values k≤12 follow from the existing comparison through H(n)≤13 and restriction at the first order with H(n)=k+1. For k≥23 all four degree classes give β≥4n/25. The witness bounds and gluing give M(k)≥floor(25k/4) first for k=23 through 45, then by adjoining a block of budget 23 with 23 marks at every step. Thus n>M(k) contradicts β=k. For unrestricted d the script takes d=k directly to obtain the stated bare-free exclusions.

The starting Ramsey orders, the verified 66-vertex witness and the gluing argument are recorded in the [degree-eleven proof](../degree11/README.md). Other small inputs include the order-52 and order-60 constructions for budgets eleven and twelve, the order-98 construction for budget seventeen, and the order-136 construction for budget twenty-two. The calculation uses published constructions throughout. [Order 52 and order 60 sources](../RelatedProofs.md) · [Exoo's constructions](https://cs.indstate.edu/ge/RAMSEY/) · [Wu et al., 2009](https://doi.org/10.1016/j.aml.2008.04.010) · [Wu et al., 2010](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1n25) · [Large circulants](https://arxiv.org/html/2608.18769v1#S7.T7)
