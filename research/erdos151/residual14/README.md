# Residual bounds at threshold fourteen

Every K₄-free graph of maximum degree twelve satisfies the comparison when H(n)=14 and n≥68. If the maximum number of bare neighbors of a vertex is at most four, the comparison holds throughout H(n)=14, including at order 67. A bare edge belongs to no triangle. The latter result allows ambient degree thirteen in a putative counterexample.

[Degree-twelve argument](Degree12.md) · [Bare degrees and reciprocal pivot counts](Reciprocal.md) · [Earlier residual switching](../Order72.md) · [One-slack pivot profiles](../transitive15/README.md)

The proofs are written deductions with an external link census. Run the following from this directory, with nauty 2.8.8 geng available as `geng`. The first run produces nine marked links of orders nine and ten, each with an explicit independent set and three low-degree leaves. The other four runs produce the density maxima tabulated in the reciprocal proof.

```sh
g++ -O3 -std=c++20 score.cpp -o /tmp/erdos151-score
for q in 8 9 10 11 12; do geng -qtd2 "$q" "$(((3*q+1)/2)):$((q*q/4))"; done | /tmp/erdos151-score 7 > /tmp/erdos151-score7.g6rows
python3 marked.py /tmp/erdos151-score7.g6rows 7
for cap in 6 7 8 9; do
  for q in 9 10 11; do geng -qtd2 "$q" "$(((3*q+1)/2)):$((q*q/4))"; done | /tmp/erdos151-score "$cap" | cut -d' ' -f1,2 | sort | uniq -c
done
```
