from itertools import combinations
from runpy import run_path
from sys import argv
from pathlib import Path
linkscan = run_path(str(Path(__file__).resolve().parents[1] / 'link_catalog.py'))
decode = linkscan['decode']
obstruction = linkscan['obstruction']
for row in open(argv[1]):
    order, edge_count, code = row.split()
    order, edge_count = int(order), int(edge_count)
    if order == 8:
        continue
    _, edges = decode(code)
    adj = [set() for _ in range(order)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    good = None
    for size in range(3, order+1):
        for J in combinations(range(order), size):
            if any(adj[x].intersection(J) for x in J):
                continue
            for L in combinations((x for x in J if len(adj[x]) <= 3), 3):
                if size + sum(len(adj[x]) - 2 for x in L) == int(argv[2]):
                    good = (J, L)
                    break
            if good:
                break
        if good:
            break
    if int(argv[2]) == 8 and good:
        continue
    if obstruction(order, edges) is not None:
        print(order, edge_count, code, good)
