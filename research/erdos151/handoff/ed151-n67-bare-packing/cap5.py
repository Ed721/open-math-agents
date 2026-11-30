#!/usr/bin/env python3
"""Replay the proof that maximum bare degree five suffices at order 67."""

from itertools import combinations_with_replacement
import tarfile

from verify import MIN_EDGES, RAMSEY, ROOT


def numeric_states():
    states = {}
    all_profiles = list(combinations_with_replacement(range(6), 9))
    for bare_sum in (44, 45):
        for z in range(58 - bare_sum, 25):
            min_private = 2 * (58 - z) - bare_sum
            costs = [0] + [max(0, z - RAMSEY[6 - p] + 1) for p in range(1, 6)]
            for profile in all_profiles:
                if sum(profile) < min_private:
                    continue
                cost = sum(costs[p] for p in profile)
                max_unique = 2 * (9 - profile.count(5))
                for edge_count in range(MIN_EDGES[z], (12 * z - cost) // 2 + 1):
                    slack = 12 * z - cost - 2 * edge_count
                    if z - max_unique <= slack:
                        states.setdefault((bare_sum, z, edge_count), []).append((profile, slack))
    return states


def possible_bare_degrees(line):
    n = line[0] - 63
    neighbors = [set() for _ in range(n)]
    bits = iter(((char - 63) >> shift) & 1 for char in line[1:] for shift in range(5, -1, -1))
    for v in range(n):
        for u in range(v):
            if next(bits):
                neighbors[v].add(u)
                neighbors[u].add(v)
    return [
        sum(not (neighbors[u] & neighbors[v]) for u in neighbors[v])
        for v in range(n)
    ]


def catalogue_states(states):
    remaining = {}
    with tarfile.open(ROOT / "r45extreme.tar.gz") as catalogue:
        for key, records in states.items():
            bare_sum, z, edge_count = key
            if key == (45, 16, 34):
                remaining[key] = records
                continue
            name = f"r45extreme/r45{z}.{edge_count}.g6"
            rows = catalogue.extractfile(name).read().splitlines()
            for profile, slack in records:
                min_private = min(profile)
                max_unique = max(
                    sum(d >= min_private for d in possible_bare_degrees(row))
                    for row in rows
                )
                if z - max_unique <= slack:
                    remaining.setdefault(key, []).append((profile, slack))
    return remaining


def final_check(key, record):
    _, z, edge_count = key
    profile, slack = record
    # Every residual vertex has a contact to each saturated block.
    saturated_cost = z * profile.count(5)
    # At e=32, the catalogue has no potentially bare residual edge.
    min_extra_I = z if edge_count == 32 else z - 2 * (9 - profile.count(5))
    assert sum(profile) == 39 and profile[:2] == (2, 2)
    assert 12 * z - 2 * edge_count - min_extra_I == saturated_cost

    # The complement Turan bound leaves an independent four-set in R.
    small_part, large_parts = divmod(z, 3)
    min_edges_if_alpha3 = 3 * small_part * (small_part - 1) // 2 + large_parts * small_part
    assert edge_count < min_edges_if_alpha3


if __name__ == "__main__":
    numeric = numeric_states()
    print("Numerical profiles by (B,z,e):", {key: len(value) for key, value in numeric.items()})
    assert list(sorted(numeric)) == [(45,16,32), (45,16,33), (45,16,34), (45,17,41), (45,19,57)]
    remaining = catalogue_states(numeric)
    print("After catalogue:", remaining)
    assert list(sorted(remaining)) == [(45,16,32), (45,16,34)]
    for key, records in remaining.items():
        assert len(records) == 1
        final_check(key, records[0])
    print("All cases excluded.")
