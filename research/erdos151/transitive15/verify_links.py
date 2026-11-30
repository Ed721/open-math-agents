"""Audit marked 9-vertex links with 14 through 20 edges.

Usage: geng -qtd2 9 14:20 | python3 verify_links.py
"""
from collections import Counter, defaultdict
from itertools import combinations
import sys

def decode(code):
    assert ord(code[0]) - 63 == 9
    bits = "".join(f"{ord(char)-63:06b}" for char in code[1:])
    pairs = [(i,j) for j in range(9) for i in range(j)]
    return [pair for pair, bit in zip(pairs,bits) if bit == "1"]

def marked(edges):
    """A fixed link precoloring that no spoke coloring can extend."""
    all_precolors = (1 << (1 << len(edges))) - 1
    blue_masks = []
    for j in range(len(edges)):
        step = 1 << j
        blue_masks.append((all_precolors // ((1 << step) + 1)) << step)
    unextended = all_precolors
    for spokes in range(1 << 9):
        compatible = all_precolors
        for j,(i,k) in enumerate(edges):
            spoke_i = (spokes >> i) & 1
            spoke_k = (spokes >> k) & 1
            if spoke_i == spoke_k:
                compatible &= blue_masks[j] if spoke_i == 0 else all_precolors ^ blue_masks[j]
        unextended &= ~compatible
        if not unextended:
            return False
    return True

marked_by_size = defaultdict(dict)
representatives = Counter()
for line in sys.stdin:
    code = line.strip()
    if not code:
        continue
    edges = decode(code)
    representatives[len(edges)] += 1
    degree = [sum(v in e for e in edges) for v in range(9)]
    assert min(degree) >= 2
    edge_set = set(edges)
    assert not any((a,b) in edge_set and (b,c) in edge_set and (a,c) in edge_set
                   for a,b,c in combinations(range(9),3))
    if marked(edges):
        marked_by_size[len(edges)][code] = Counter(
            tuple(sorted((degree[a],degree[b]))) for a,b in edges)

assert dict(representatives) == {14:81,15:41,16:20,17:8,18:4,19:1,20:1}, representatives
assert {m:len(data) for m,data in marked_by_size.items()} == {14:14,15:4,16:1}
expected_15 = {
    "H?B@xzw": {(2,4):2,(2,5):2,(3,4):6,(3,5):3,(4,4):2},
    "H?bF`xw": {(3,3):3,(3,4):12},
    "H?bfBo]": {(2,4):2,(3,3):1,(3,4):10,(4,4):2},
    "H?opvbE": {(3,3):4,(3,4):10,(4,4):1},
}
assert marked_by_size[15] == expected_15
assert marked_by_size[16] == {"H?rF`zo": {(3,4):12,(4,4):4}}
print("Representatives", sorted(representatives.items()))
print("Marked counts", sorted((m,len(data)) for m,data in marked_by_size.items()))
for size in (15,16):
    for code, weights in sorted(marked_by_size[size].items()):
        print(size,code,sorted(weights.items()))
