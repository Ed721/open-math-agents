"""Replay the single-high-bare deductions using the bare-packing inputs."""
from itertools import combinations_with_replacement
from pathlib import Path
import sys
import tarfile

packing = Path(sys.argv[1]) if len(sys.argv) > 1 else (Path(__file__).resolve().parent.parent / 'ed151-n67-bare-packing')
sys.path.insert(0, str(packing))
from cap5 import possible_bare_degrees
from verify import MIN_EDGES, lower_degree_sum, min_costs


def concentration(maximum, multiplicity):
    """Possible residual orders for an independent nine-set of bare sum at most 45."""
    vals = []
    for z in range(12 + multiplicity, 25):
        num_private = max(0, 2 * (58 - z) + multiplicity - 2 - 45)
        costs = min_costs(9, 5, z)
        capacity = (13 - int(maximum)) * z - lower_degree_sum(z, 5)
        if num_private < len(costs) and costs[num_private] <= capacity:
            vals.append(z)
    return vals


def numeric_profiles():
    """Strengthen the cap-five profile check with one exceptional unique vertex."""
    result = {}
    all_profiles = list(combinations_with_replacement(range(6), 9))
    for total_bare in (44, 45):
        for z in range(58 - total_bare, 25):
            minimum_private = 2 * (58 - z) - total_bare
            group_cost = [0, max(0, z - 24), max(0, z - 17),
                          max(0, z - 8), max(0, z - 3), z]
            for profile in all_profiles:
                if sum(profile) < minimum_private:
                    continue
                cost = sum(group_cost[p] for p in profile)
                max_unique = 2 * (9 - profile.count(5)) + 1
                for edges in range(MIN_EDGES[z], (12 * z - cost) // 2 + 1):
                    slack = 12 * z - cost - 2 * edges
                    if z - max_unique <= slack:
                        result.setdefault((total_bare, z, edges), []).append((profile, slack))
    return result


def catalogue_filter(states):
    result = {}
    with tarfile.open(packing / 'r45extreme.tar.gz') as catalogue:
        for key, entries in states.items():
            total_bare, z, edges = key
            if key == (45, 16, 34):
                result[key] = entries
                continue
            rowfile = catalogue.extractfile(f'r45extreme/r45{z}.{edges}.g6')
            degree_rows = [possible_bare_degrees(row) for row in rowfile.read().splitlines()]
            for profile, slack in entries:
                max_eligible = max(sum(d >= min(profile) for d in ds) for ds in degree_rows)
                if z - (max_eligible + 1) <= slack:
                    result.setdefault(key, []).append((profile, slack))
    return result


if __name__ == '__main__':
    assert not concentration(True, 5)
    assert not concentration(False, 7)
    states = numeric_profiles()
    print('Numerical profiles:', {key: len(v) for key, v in states.items()})
    remaining = catalogue_filter(states)
    profile = (2, 2, 5, 5, 5, 5, 5, 5, 5)
    assert remaining == {(45, 16, 32): [(profile, 16)],
                         (45, 16, 34): [(profile, 12)]}
    for edges, ordinary_excess in [(32, 15), (34, 11)]:
        total_capacity = 12 * 16 - 2 * edges - ordinary_excess
        saturated_cost = 7 * 16
        assert total_capacity - saturated_cost == 1
        assert edges < 35  # an ordinary 4-set in R by complement Turan
    print('Catalogue profiles and final two-private-group bound verified.')
