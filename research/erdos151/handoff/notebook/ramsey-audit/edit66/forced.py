from collections import Counter
from itertools import combinations
import sys

adj = [int(line.strip()[::-1], 2) for line in open(sys.argv[1])]
n = len(adj)
all_vertices = (1 << n) - 1
full = sum(1 << v for v, mask in enumerate(adj) if mask.bit_count() == 13)
low = all_vertices ^ full
old_edges = [(u, v) for u, v in combinations(range(n), 2) if adj[u] >> v & 1]

def independent(left, size, chosen=0):
    if size == 0:
        yield chosen
        return
    while left.bit_count() >= size:
        v = left & -left
        left ^= v
        yield from independent(left & ~adj[v.bit_length()-1], size-1, chosen | v)

critical = {i: [] for i in range(n) if low >> i & 1}
critical[-1] = list(independent(full, 13))
for v in list(critical):
    if v >= 0:
        critical[v] = list(independent(full & ~adj[v], 12))
print('high-only', len(critical[-1]), 'one low', {k:len(v) for k,v in critical.items() if k>=0})

def necessary(touched):
    forced = 0
    for core in critical[-1]:
        touched_on_set = core & touched
        if not touched_on_set:
            return -1
        if touched_on_set.bit_count() == 1:
            forced |= touched_on_set
    for v, sets in critical.items():
        if v >= 0 and any(not core & touched for core in sets):
            forced |= 1 << v
    return forced.bit_count()

allowances = [((1 << u) | (1 << v)) & full for u, v in old_edges]
for k in (0, 1, 2):
    outcomes = Counter()
    for edges in combinations(allowances, k):
        touched = 0
        for pair in edges:
            touched |= pair
        outcomes[necessary(touched)] += 1
    print(k, sorted(outcomes.items()))

def vertexcover(edges, remaining):
    if not edges:
        return True
    if not remaining:
        return False
    pair = edges[0]
    u = pair & -pair
    v = pair ^ u
    return vertexcover([e for e in edges if not e & u], remaining - 1) or vertexcover([e for e in edges if not e & v], remaining - 1)

def permitted_pair(mask, residual):
    u = (mask & -mask).bit_length() - 1
    v = (mask & (mask-1)).bit_length() - 1
    return not residual[u] & residual[v]

all_13 = list(independent(all_vertices, 13))
surviving = []
for ids in combinations(range(len(old_edges)), 2):
    touched = allowances[ids[0]] | allowances[ids[1]]
    if not 0 <= necessary(touched) <= 13:
        continue
    residual = adj.copy()
    for i in ids:
        u, v = old_edges[i]
        residual[u] ^= 1 << v
        residual[v] ^= 1 << u
    active = touched | low
    single = 0
    pairs = set()
    for core in all_13:
        mask = core & active
        c = mask.bit_count()
        if c == 1:
            single |= mask
        elif c == 2 and not permitted_pair(mask, residual):
            pairs.add(mask)
    if vertexcover(sorted(e for e in pairs if not e & single), 13-single.bit_count()):
        surviving.append(tuple(old_edges[i] for i in ids))
print('two-deletion pair survivors', len(surviving), surviving[:20])

def bits(mask):
    while mask:
        single = mask & -mask
        mask ^= single
        yield single.bit_length() - 1

def allowed_stoppers(active, residual):
    bare, triangles = [], []
    for u, v in combinations(bits(active), 2):
        if not (adj[u] >> v & 1) and not residual[u] & residual[v]:
            bare.append((1 << u) | (1 << v))
    multiple_slack = sum(1 << v for v in bits(active) if residual[v].bit_count() <= 11)
    for u, v, w in combinations(bits(multiple_slack), 3):
        if any(adj[a] >> b & 1 for a, b in ((u,v),(u,w),(v,w))):
            continue
        if not residual[u] & residual[v] & residual[w]:
            triangles.append((1 << u) | (1 << v) | (1 << w))
    return bare + triangles

def hit(wants, budget):
    if not wants:
        return True
    if not budget:
        return False
    next_mask = min(wants, key=int.bit_count)
    return any(hit([p for p in wants if not p >> v & 1], budget - 1) for v in bits(next_mask))

why = Counter()
needed = []
for deletions in surviving:
    residual = adj.copy()
    for u, v in deletions:
        residual[u] ^= 1 << v
        residual[v] ^= 1 << u
    active = sum(1 << v for v in range(n) if residual[v].bit_count() < 13)
    stoppers = allowed_stoppers(active, residual)
    wants = {i & active for i in all_13}
    wants = {p for p in wants if not any(p & s == s for s in stoppers)}
    single = sum(p for p in wants if p.bit_count()==1)
    wants = sorted(p for p in wants if not p & single)
    if not hit(wants, 13-single.bit_count()):
        why['13-witness'] += 1
        continue
    for u, v in deletions:
        roots = (1 << u) | (1 << v)
        left = all_vertices & ~(residual[u] | residual[v] | roots)
        for extra in independent(left, 12):
            # independent() uses original adjacencies, so this is a witness
            # subset even if the second deleted edge could add more witnesses.
            candidate = (extra | roots) & active
            if not any(candidate & s == s for s in stoppers):
                why['14-witness'] += 1
                break
        else:
            continue
        break
    else:
        needed.append(deletions)
print('two-deletion extended filters:', dict(why), len(needed), needed)
