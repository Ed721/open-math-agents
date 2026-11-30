from itertools import combinations, product
from collections import defaultdict

colors = set(range(6))
triples = tuple(frozenset(t) for t in combinations(colors,3))
partitions = tuple((t, frozenset(colors-t)) for t in triples if 0 in t)
best = defaultdict(lambda: 1000)
for choice in product((0,1,2), repeat=10):
    selected = tuple(pair[i] for pair,i in zip(partitions,choice) if i<2)
    conflicts = sum(len(a&b)==1 for a,b in combinations(selected,2))
    size = len(selected)
    best[size]=min(best[size],conflicts)
print(dict(sorted(best.items())))
print(min(130-4*size+2*conflicts for size,conflicts in best.items())//2)
