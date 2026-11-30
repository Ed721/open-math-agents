# Replacing vertices of the 66-vertex triangle-free witness

> Working note from the search. Check the current status and corrections in the handoff before using this argument.

The input `core.matrix` is the 66-vertex witness of independence number 13. This search asks whether deleting a selected set of d vertices and adding d+1 fresh vertices yields a 67-vertex triangle-free graph with independence number at most 13. If such a graph is found, `verify.py` checks its order, symmetry, triangles, and independent 14-sets with no solver dependency.

An incremental CaDiCaL instance for each omission set controls the spokes and fresh-fresh edges. It enforces degree at most 13, which is necessary since a neighborhood in a triangle-free graph is independent, and explicitly forbids every possible triangle. It starts with constraints from short projections of old independent 13-sets. After each satisfying assignment, exact bitset branching checks independent 14-sets. Each found set adds one disjunction requiring at least one edge inside it. Only an exhaustive check yielding no such set counts as a witness. A solver timeout or refinement cap counts as undecided.

In mode 0, all old pairs retain their original adjacency. In mode 1, old edges are kept but old nonedges may become edges if their residual common neighborhood is empty. This condition is necessary to avoid triangles. Mode 2 allows the removal of at most one old edge and all old chords with at most one common neighbor in the initial residual. Any other chord would close a surviving two-edge path. The mode-2 search checks 14-sets contained entirely in the edited old residual as well. These modes all permit arbitrary edges between fresh vertices.

For d=2 and d=3, a sample limit of zero enumerates all omission sets. A positive limit samples half uniformly and half by choosing independent sets of old degree-13 vertices, deduplicating as it goes. Independent high-degree omissions maximize the number of original edge incidences that can be reassigned to the new vertices. The exact number of distinct sampled inputs is reported by the terminal lane counts.

To reproduce, use a CaDiCaL installation with its public header and library. The runs used the package available on the original test machine.

```sh
g++ -std=c++20 -O3 -Wall -Wextra -I ../cadical-dev/usr/include extend.cpp \
  ../cadical-dev/usr/lib/x86_64-linux-gnu/libcadical.a -o extend-chords
bash run.sh 2 0 4 155 0
bash run.sh 3 0 6 155 0
bash run.sh 2 0 4 155 1
bash run.sh 3 0 6 155 1
bash run.sh 4 4000 2 157 0
RUN_STEPS=200 bash run.sh 5 4000 2 159 0
bash run.sh 4 1200 2 187 1
RUN_STEPS=100 bash run.sh 5 1200 2 189 1
RUN_PREFIX=pilot bash run.sh 6 160 4 193 1
bash run.sh 2 160 4 177 2
bash run.sh 3 120 4 178 2
```

The mode-2 sampled searches are conditional on the selected omission sets and do not establish an exhaustive exclusion. No graph from these tests should be treated as a witness unless both the complete matrix and direct verification are present.

## Completed exclusions

| Omissions | Old core edit mode | Omission choices excluded | Scope |
|---:|---:|---:|---|
| 2 | 0 | 2,145 | Exhaustive |
| 2 | 1 | 2,145 | Exhaustive |
| 3 | 0 | 45,760 | Exhaustive |
| 3 | 1 | 45,760 | Exhaustive |
| 4 | 0 | 3,950 | Targeted sample |
| 4 | 1 | 1,198 | Targeted sample |
| 5 | 0 | ≥500 | Logged completed prefix of longer samples |
| 5 | 1 | ≥200 | Logged completed prefix of longer samples |
| 6 | 1 | 160 | Targeted sample, including one higher-budget retry |
| 2 | 2 | 153 | Targeted sample |
| 3 | 2 | 120 | Targeted sample |

All exclusions in the table were UNSAT. The initial run with six omissions left the set `7 33 35 42 44 46` undecided, and the run below resolved it as UNSAT. No candidate at order 67 was found. As a positive control, the same code with target order 66 recovered a triangle-free graph with independence at most 13 from a 64-vertex core after one refinement, and the independent verifier accepted that matrix. In particular no 67-vertex triangle-free graph with independence number at most 13 can contain an edge-preserving copy of a 63-vertex induced restriction of this witness, even with arbitrary added chords among those original vertices. This does not rule out a different starting graph, larger replacements, or edge deletion from that core.

```sh
RUN_OMIT="7 33 35 42 44 46" RUN_ROUNDS=100 ./extend-chords 6 1 193 0 1 100000 1 < core.matrix
python3 verify.py artifacts/control66.matrix 66
```

The UNSAT results rely on the specified SAT implementation and exact refinement, without separate proof trace files. Compiler, solver scripts, and logs are included.
