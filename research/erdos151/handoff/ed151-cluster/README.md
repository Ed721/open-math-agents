# Coloring vertices in small clusters

Partition a K₄-free graph into clusters whose quotient, with edges between interacting clusters, is triangle-free. Every triangle then meets at most two clusters. Choose internal colors once for each cluster. It suffices that for each pair of adjacent clusters their shared cross edges can be colored compatibly with the two prescribed internal colorings. Those choices can be made separately.

The order-six calculation found internal color choices for all K₄-free six-vertex cluster types such that every pair can be extended across every K₄-free cross pattern. Smaller clusters may be padded by isolated vertices. The record reports 7,260 pairs. The corresponding order-five record covers 435 pairs. Each candidate cross pattern was tested by 2-SAT on the colors of the cross edges. These are external computational results awaiting independent audit. [Order six](portfolio6.log) · [Order five](portfolio5.log) · [Portfolio search](portfolio.py) · [Pair test](local.py)

For the stronger requirement of extending arbitrary good internal colors, the separate implication-path search found no obstruction at 4 by 4 and found examples at 4 by 5. [Flow encoding](flow.py) · [Results](flow.log)
