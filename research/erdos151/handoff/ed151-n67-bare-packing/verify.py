#!/usr/bin/env python3
"""Reproduce the bare-incidence lower bound for maximum independent sets."""
from pathlib import Path
import re
import tarfile

ROOT = Path(__file__).resolve().parent
RAMSEY = (0, 1, 4, 9, 18, 25)
MIN_EDGES = (0, 0, 0, 0, 0, 1, 2, 3, 4, 6, 8, 10, 12, 17, 22, 27, 32, 41, 50, 57, 68, 77, 88, 101, 116)


def check_catalogues():
    with tarfile.open(ROOT / "r45extreme.tar.gz") as tar:
        for order in range(10, 24):
            edge_counts = [
                int(match[1])
                for member in tar.getnames()
                if (match := re.fullmatch(rf"r45extreme/r45{order}\.(\d+)\.g6", member))
            ]
            assert min(edge_counts) == MIN_EDGES[order]

        graphs = tar.extractfile("r45extreme/r4516.32.g6").read().splitlines()
        assert len(graphs) == 1
        line = graphs[0]
        assert line[0] - 63 == 16
        neighbors = [set() for _ in range(16)]
        bits = iter(((char - 63) >> shift) & 1 for char in line[1:] for shift in range(5, -1, -1))
        for v in range(16):
            for u in range(v):
                if next(bits):
                    neighbors[v].add(u)
                    neighbors[u].add(v)
        assert all(len(group) == 4 for group in neighbors)
        assert all(neighbors[u] & neighbors[v] for u in range(16) for v in neighbors[u])

    with (ROOT / "r45_24.g6").open("rb") as catalogue:
        num_graphs = 0
        minimum = 24 * 23 // 2
        for line in catalogue:
            line = line.strip()
            assert line[0] - 63 == 24
            minimum = min(minimum, sum((char - 63).bit_count() for char in line[1:]))
            num_graphs += 1
    assert (num_graphs, minimum) == (352366, MIN_EDGES[24])


def lower_degree_sum(z, r):
    if r == 1:
        return 0
    minimum_degree = max(0, z - RAMSEY[r - 1])
    part_size, large_parts = divmod(z, r - 1)
    turan = (r - 1) * part_size * (part_size - 1) + 2 * large_parts * part_size
    if part_size >= 4 or (part_size == 3 and large_parts):
        turan += 2
    return max(turan, 2 * MIN_EDGES[z], z * minimum_degree)


def min_costs(a, r, z):
    costs = [0] + [max(0, z - RAMSEY[r + 1 - p] + 1) for p in range(1, r + 1)]
    opt = [0]
    for _ in range(a):
        opt = [
            min(opt[s - p] + costs[p] for p in range(r + 1) if 0 <= s - p < len(opt))
            for s in range(len(opt) + r)
        ]
    return opt


def feasible_states(a, b, n=67, maximal=True):
    r = 14 - a
    tables = [min_costs(a, r, z) for z in range(RAMSEY[r])]
    feasible = []
    for z in range(max(0, n - a - b), RAMSEY[r]):
        private_count = max(0, 2 * (n - a - z) - b)
        capacity = (13 - int(maximal)) * z - lower_degree_sum(z, r)
        opt = tables[z]
        if private_count < len(opt) and opt[private_count] <= capacity:
            feasible.append((z, private_count, opt[private_count], capacity))
    return feasible


def first_feasible(a, maximal=True):
    for b in range(13 * a + 1):
        feasible = feasible_states(a, b, maximal=maximal)
        if feasible:
            return b, feasible
    raise ValueError("no feasible budgets")


if __name__ == "__main__":
    check_catalogues()
    for size in range(9, 14):
        print(size, first_feasible(size), first_feasible(size, maximal=False))
    assert all(not feasible_states(9, b, n=68) for b in range(44))
    assert feasible_states(9, 44, n=68) == [(16, 42, 128, 128)]
    assert feasible_states(9, 45, n=68) == [(16, 41, 125, 128), (17, 39, 119, 122)]
    assert all(not feasible_states(9, b, n=69) for b in range(46))
