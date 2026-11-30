"""Exhaust all labeled root graphs through six vertices, up to relabeling."""
from collections import Counter
from itertools import combinations, permutations


def catalog(q):
    edges = tuple(combinations(range(q), 2))
    ids = {edge: idx for idx, edge in enumerate(edges)}
    maps = [
        [1 << ids[tuple(sorted((p[i], p[j])))] for i, j in edges]
        for p in permutations(range(q))
    ]
    seen = bytearray(1 << len(edges))
    for word in range(len(seen)):
        if seen[word]:
            continue
        present = [i for i in range(len(edges)) if word >> i & 1]
        orbit = {sum(rename[i] for i in present) for rename in maps}
        for w in orbit:
            seen[w] = 1
        yield [edges[i] for i in present], len(orbit)
    assert all(seen)


def score(q, edges):
    masks = range(1 << q)
    neighbor = [0] * q
    pairs = []
    for i, j in edges:
        neighbor[i] |= 1 << j
        neighbor[j] |= 1 << i
        pairs.append((1 << i) | (1 << j))

    def clique(s):
        return all((s & ~(neighbor[i] | (1 << i))) == 0
                   for i in range(q) if s >> i & 1)

    if any(s.bit_count() == 4 and clique(s) for s in masks):
        return None
    triangles = [s for s in masks if s.bit_count() == 3 and clique(s)]
    bare = [e for e in pairs if all(e & t != e for t in triangles)]
    free = [s for s in masks if all(s & b != b for b in triangles + bare)]
    rank = [max(t.bit_count() for t in free if t & s == t) for s in masks]
    best = 0
    for order in permutations(range(q)):
        prefix = 0
        cost = 0
        for i in order:
            cost += rank[prefix | neighbor[i]]
            prefix |= 1 << i
        best = max(best, cost)
    return best


def main():
    for q, expected in enumerate((0, 0, 1, 3, 6, 10, 15)):
        if q == 0:
            continue
        counts = Counter()
        total = 0
        for edges, orbit in catalog(q):
            total += orbit
            s = score(q, edges)
            if s is not None:
                counts[s] += 1
        assert total == 1 << (q * (q - 1) // 2)
        assert min(counts) == expected
        print(q, total, sorted(counts.items()))


if __name__ == '__main__':
    main()
