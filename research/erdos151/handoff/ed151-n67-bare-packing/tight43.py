#!/usr/bin/env python3
from itertools import combinations
import tarfile
from verify import ROOT


def edge_sets(line):
    n = line[0] - 63
    bits = iter(((c - 63) >> s) & 1 for c in line[1:] for s in range(5, -1, -1))
    edges = [(i, j) for j in range(n) for i in range(j) if next(bits)]
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    nonbare = [(i, j) for i, j in edges if adj[i] & adj[j]]
    bare = set(edges) - set(nonbare)
    triangles = [(i, j, k) for i, j in edges for k in adj[i] & adj[j] if j < k]
    def masks(items):
        return sum(1 << v for v in items)
    edge_masks = [masks(edge) for edge in nonbare]
    banned = [masks(item) for item in [*bare, *triangles]]
    allowed = []
    for vertices in combinations(range(n), 5):
        mask = masks(vertices)
        if not any(mask & bad == bad for bad in banned):
            allowed.append((mask, tuple(e for e in edge_masks if e & mask == e)))
    return n, allowed


def obstructing_matching(fives, used=0):
    if not fives:
        return ()
    candidates = min(
        (tuple(edge for edge in edges if not edge & used) for _, edges in fives), key=len
    )
    for edge in candidates:
        found = obstructing_matching(
            [pair for pair in fives if edge & pair[0] != edge], used | edge
        )
        if found is not None:
            return (edge, *found)
    return None


def inspect(order, size, slack, lines):
    passes = failures = 0
    for line in lines:
        n, fives = edge_sets(line)
        assert n == order
        for removed in combinations(range(n), slack):
            delete = sum(1 << v for v in removed)
            selected = [pair for pair in fives if not pair[0] & delete]
            witness = obstructing_matching(selected)
            if witness is None:
                passes += 1
            else:
                failures += 1
    print(order, size, slack, len(lines), passes, failures)
    assert failures == 0


if __name__ == "__main__":
    with tarfile.open(ROOT / "r45extreme.tar.gz") as tar:
        for order, size, slack in [(16, 32, 3), (16, 33, 1), (17, 41, 3), (17, 42, 1)]:
            inspect(order, size, slack, tar.extractfile(f"r45extreme/r45{order}.{size}.g6").read().splitlines())
