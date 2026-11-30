# Removing a clique before partitioning into two triangle-free parts

**Theorem.** Let G be K₄-free. If the vertices outside a clique C can be partitioned into two parts A and B, each inducing a triangle-free graph, then G has a red/blue edge coloring with no monochromatic triangle. Thus it satisfies the exact Erdős 151 inequality.

The case of empty C follows by coloring edges across the partition red and internal edges blue. Otherwise |C|≤3. Orient the edges of C so that each vertex loses to at most one other vertex. Use a directed cycle for three vertices and either orientation for two. For each outside vertex y having a neighbor in C, choose its representative among those neighbors. There are at most two, since y cannot see all of a triangle. For one neighbor choose it, and for two choose the winner of their oriented edge. Vertices with no such neighbor have no representative.

* Within C use a coloring with no monochromatic triangle.
* Between C and the outside, color an edge red precisely when it joins an outside vertex to its representative.
* Between outside vertices color an edge red precisely when it crosses the partition and its endpoints do not have the same nonempty representative. All other outside edges are blue.

A triangle with two vertices in C has differently colored spokes at its outside vertex. In a triangle sxy with s in C and x,y outside, if both outside vertices choose s, their connecting edge is blue. If neither chooses s, both must also see the unique other root that beats s. Together with the edge xy and the edge joining the two roots this is a K₄, impossible. The remaining case has differently colored spokes.

An outside triangle has two edges crossing the partition since both parts are triangle-free. Its internal edge is blue. If both crossing edges were blue, both pairs would share the same nonempty representative, forcing that root to see the whole triangle. This too is a K₄. Every triangle is therefore bichromatic. Keep red edges and all ambient bare edges to obtain the triangle-free comparison on the full vertex set.

**Corollary.** The exact inequality holds at every size if deleting at most six vertices destroys all triangles.

Let D be such a deletion set. If D is triangle-free, take the two parts D and its complement. Otherwise choose a triangle C in D. In G−C, the at most three remaining vertices D∖C meet every triangle. Every K₄-free graph with such a set E has a partition into two triangle-free parts. If E induces no triangle take E and its complement. If E is a triangle, take the open neighborhood of one of its vertices and the remaining vertices. The first part is triangle-free by K₄-freeness; the second excludes the other two vertices of E and isolates the chosen vertex, so contains no triangle. Apply the theorem with the deleted clique C.
