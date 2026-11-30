# Elementary abelian Cayley extension

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

Write the connection set of an elementary abelian p-group for odd p as ±S={±g₁,…,±g_m}, with each nonzero generator distinct up to sign. Here m≤8. A good edge coloring means there is no monochromatic triangle, and it produces the Erdős 151 comparator by adding all ambient bare edges to either color.

## A one-dimensional extension lemma, p≥11

Suppose a line H contains at least five generator labels, and suppose the cyclic Cayley graph on H using *all* its generator labels has a good edge coloring. Color all edge labels in H by copies of this coloring on the affine cosets of H. At most three exterior labels remain. They will receive constant label colors. Every triangle mixing internal and exterior labels must have one internal and two exterior edges, and the exterior edges necessarily have different labels in the same symmetric coset ±q of G/H. The exterior labels cannot agree because twice a nonzero quotient vector is nonzero when p is odd. A mixed constraint requires the two corresponding exterior labels to have opposite colors. A triangle wholly exterior either uses three different labels, or has a repeated label associated to 2g_i=±g_j, again requiring opposite label colors. It cannot use just one label when p≥5.

If all exterior labels lie in one symmetric quotient coset, orient their representatives to have the same nonzero quotient vector q. No wholly exterior triangle is possible, since three signed copies of q cannot sum to zero for p≥5. If three pair constraints were all present, the three oriented representatives would be pairwise adjacent via internal labels. With the origin this would create a K4. Thus the mixed constraint graph is bipartite.

If two exterior labels have the same symmetric quotient coset and the third does not, at most one mixed inequality exists, on that first pair. Repeated triangular relations cannot occur within the first pair since 2q≠±q. There is at most one repeated inequality joining the third label to either of the first two: two equations in the same doubling direction would force the corresponding labels equal up to sign, and two equations in opposite directions would force 4q=±q, impossible for p≥11. Thus the total inequality graph is bipartite.

If all exterior symmetric cosets differ, there are no mixed inequalities. Doubling on generator labels modulo sign is injective and each label has at most one outgoing doubling relation. An undirected triangle of repeated inequalities would therefore be a directed three-cycle, forcing 8g=±g, impossible for p≥11. Again the inequality graph on at most three labels is bipartite. This argument also covers fewer than three exterior labels.

In all cases, any purely exterior triangle on three distinct labels uses all the available exterior labels. Its colors are already mixed if there is any inequality, and otherwise one can freely take two different colors. This proves the extension for the entire group, including triangles within the other affine cosets of a line.

The symbolic traversal supplied by the parent has every terminal invariant-bad flat at p≥31 with at least five collinear labels. A nondegenerate actual quotient is injective on that line, since killing it would kill each of those nonzero labels. It may put more labels on the line. The cyclic palette theorem applies to the full resulting line connection set, since its Cayley graph is induced in the actual graph, so is still K4-free. All remaining exterior labels fit the lemma.

In characteristic two a Cayley triangle through 0 has vertices 0,a,b and all of a,b,a+b as connection generators. Then {0,a,b,a+b} is a K4. So all such K4-free graphs are themselves triangle-free.

## Characteristic three, finite basis enumeration plus an elementary large-rank bound

Replace V by the span of the generator labels (the other components are copies on its cosets). Fix r independent generator labels as a basis, apply a linear automorphism sending those labels to basis vectors, and normalize the remaining labels modulo sign. There are at most 8−r remaining directions. This gives an exhaustive finite generation by choosing positive representatives from the (3^r−1)/2 directions. For r≤5 the generator `ternary.cpp` checks this directly.

A functional nonzero on every label gives an ordinary proper three-coloring by mapping vertices to F3. For r≥6 the basis form can take sign values ±1, and at most two extra labels constrain those signs. For a label with support size s≥2 the fraction of sign choices where it vanishes is (1+2(−1/2)^s)/3. This follows by the recursion p_0(s+1)=(1−p_0(s))/2 and symmetry of the nonzero values. It is at most 1/2 and attains 1/2 only when s=2. Accordingly two extra labels only obstruct when both support sizes are two and their two forbidden half-cubes are complementary. Different coordinate pairs cannot give complementary half-cubes because two sign equalities on distinct pairs are compatible. On the same coordinate pair, complementary conditions imply the two optional directions are the distinct diagonals, which with the two basis directions fill that projective line and create K9 in their plane. This contradicts K4-freeness.

For r≤5, enumerate normalized based direction sets with the C++ checker. Check K4 through 0 by testing for a triangle in the link on the signed generators. The checker avoids K4 testing when a nonvanishing functional already proves that the graph is properly three-colorable; it prunes the supersets of every detected K4. It finds no unresolved cases in ranks up to three, 5312 in rank four and 360 in rank five. Rank one is immediate.

### Labelled three-layer palettes for the remaining ternary graphs

The Python checker `ternary_smallpal.py` finds a linear functional ℓ with exactly one zero generator label h in each remaining case, and normalizes every exterior generator to have ℓ(g_i)=1. For each exterior edge {x,x+g_i}, its color is specified by a three-bit palette f_i(ℓ(x)), retaining a separate palette per label even though all exterior images are the same. Put any nonmonochromatic coloring on each internal affine h-triangle.

Mixed triangles have two exterior labels differing by ±h and these exterior edges start at the same layer. It suffices to impose pointwise complementary palettes on such label pairs. These pair constraints form a matching: three distinct normalized exterior vectors differing by multiples of h would, with h, fill all four directions in their plane and make K9. A triangle with three exterior edges can be oriented from each ℓ-layer to the next, so its normalized labels sum to zero. In characteristic three a repeated label in this sum forces all three labels equal, which is valid when each three-bit palette is nonconstant. A sum of three different labels is safe if the palettes give both colors for every assignment of its three labels to the three start layers. These are exactly the finite conditions implemented by the checker. It tries the six nonconstant palettes on each label and uses global color reversal to reduce the first choice to three. Every remaining based direction set is solved. Thus this branch requires no SAT solver or unchecked generated model.

Run from the directory containing the scripts with:
  g++ -O3 -std=c++20 ternary.cpp -o ternary
  ./ternary > ternary-unresolved.txt
  python3 ternary_smallpal.py

Only ternary.cpp and ternary_smallpal.py are needed to reproduce this branch. The exploratory script ternary_palettes.py is independent and uses a SAT solver; its results are not an input to the solver-free check.

## Optional strengthening to four exterior labels

The extension works when there are at most four exterior labels, with the same p≥11 hypothesis. It also does not require H itself to have dimension one, provided its induced Cayley graph admits a good coloring.

For four exterior labels, it normally suffices to find a balanced coloring of the mixed-pair and repeated-label inequality graph, since then every triple of distinct labels is bichromatic. If this graph has maximum degree two and is bipartite, its paths and even cycles admit a balanced coloring on four vertices.

- Four labels in one quotient class have no exterior triple and the triangle-free mixed graph on four vertices is bipartite.
- For multiplicities 3+1, the inequality graph consists of the triangle-free mixed graph on the triple and at most one repeated relation joining the singleton to it. It permits a balanced coloring unless it is a star. Let t be the center label of a star, u,v the other two labels in its quotient class, and c the singleton. Its only possible monochromatic distinct triple is u,v,c. Normalize t,u,v to have the same quotient vector. Such a triple requires c=±(u+v), and the repeat edge at t requires either c=±2t or 2c=±t. The latter is impossible in the quotient since p≥11. Normalize c=2t=u+v. Since t−u is an internal generator, 0,c,t,u form a K4: c−t=t, c−u=v, and t−u is the required mixed adjacency. This excludes the monochromatic triple.
- For multiplicities 2+2, repeat relations between the classes can occur in only one doubling direction. In that direction they are a matching, by injectivity modulo sign. Along with the mixed edges within the two pairs this yields paths or even cycles, so a balanced coloring works.
- For multiplicities 2+1+1, impose the inequality between the two same-class labels even if their mixed relation is absent. A repeat edge cannot meet both of them at a common singleton, since two such equations either identify the labels up to sign or force 4q=±q as above. The repeat relation graph has maximum degree two and no 3-cycle for p≥11. Thus the added inequality creates no triangle and the four-vertex constraint graph is bipartite. It permits a balanced coloring unless it is a star. Its center must be in the doubled class, and must have one incoming and one outgoing repeat arrow to the two singleton classes. Their quotient vectors are, up to sign, 2q and q/2. The leaves could form an exterior triangle only if 2±4±1=0 in Fp, impossible for p≥11.
- Four distinct quotient classes have no mixed pairs, and the repeat relation graph is bipartite of maximum degree two as before, so a balanced coloring works.
