#!/usr/bin/env python3
"""Replay generalized bare packing conditions, reusing the order-67 constants."""

from itertools import combinations_with_replacement
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent.parent / "ed151-n67-bare-packing"
sys.path.insert(0, str(BASE))
from verify import MIN_EDGES, RAMSEY, lower_degree_sum
from cap5 import catalogue_states, final_check


def states(k, n, a, bare_sum, use_union_bound=True):
    r = k + 1 - a
    profiles = list(combinations_with_replacement(range(r + 1), a))
    minimum_order = max(0, n - a - bare_sum) if use_union_bound else 0
    for z in range(minimum_order, RAMSEY[r]):
        costs = [0] + [max(0, z - RAMSEY[r + 1 - p] + 1) for p in range(1, r + 1)]
        capacity = (k - 1) * z - lower_degree_sum(z, r)
        required_private = 2 * (n - a - z) - bare_sum
        for p in profiles:
            outside_unique_capacity = 2 * (a - p.count(r))
            extra_incidences = max(0, z - outside_unique_capacity)
            if sum(p) >= required_private and sum(costs[q] for q in p) + extra_incidences <= capacity:
                yield z, p


def first_bare_sum(k, n, a):
    return next(b for b in range(k * a + 1) if next(states(k, n, a, b), None) is not None)


if __name__ == "__main__":
    threshold = [46, 56, 70, 82, 95]
    for a in range(10, 14):
        assert not next(states(13, 67, a, threshold[a - 9] - 1, use_union_bound=False), None)

    # Changing n and B by j and 2j respectively fixes the fiber costs.
    profiles = {}
    for z, p in states(13, 67, 9, 45, use_union_bound=False):
        costs = [0] + [max(0, z - RAMSEY[6 - q] + 1) for q in range(1, 6)]
        cost = sum(costs[q] for q in p)
        extra = max(0, z - 2 * (9 - p.count(5)))
        for e in range(MIN_EDGES[z], (12 * z - cost - extra) // 2 + 1):
            profiles.setdefault((45, z, e), []).append((p, 12 * z - 2 * e - cost))
    assert list(sorted(profiles)) == [(45,16,32), (45,16,33), (45,16,34), (45,17,41), (45,19,57)]
    remaining = catalogue_states(profiles)
    assert list(sorted(remaining)) == [(45,16,32), (45,16,34)]
    for key, records in remaining.items():
        assert len(records) == 1
        final_check(key, records[0])
    print("Parametric bare-sum lower bounds:", threshold)

    actual = [first_bare_sum(13, 67, a) for a in range(10, 14)]
    assert actual == [56, 70, 82, 95]
    print("First numerical bare sums for independent sizes 10–13:", actual)

    degree12_profiles = {}
    for z, p in states(13, 67, 9, 46, use_union_bound=False):
        if p.count(5) > 2:
            continue
        costs = [0] + [max(0, z - RAMSEY[6 - q] + 1) for q in range(1, 6)]
        cost = sum(costs[q] for q in p)
        extra = max(0, z - 2 * (9 - p.count(5)))
        for e in range(MIN_EDGES[z], (12 * z - cost - extra) // 2 + 1):
            degree12_profiles.setdefault((46, z, e), []).append((p, 12 * z - 2 * e - cost))
    assert list(sorted(degree12_profiles)) == [(46,16,32), (46,16,33), (46,17,41), (46,19,57)]
    assert not catalogue_states(degree12_profiles)
    print("Degree-12 case with two inactive anchors: all profiles excluded")

    thresholds = {14: 74, 15: 82, 16: 92, 17: 95, 18: 106, 19: 111}
    for k, n in thresholds.items():
        for a in range(k - 4, k + 1):
            assert not next(states(k, n, a, 5 * a), None)
        print(f"k={k}, n={n}: all profiles excluded")
