"""Read the same geng stream as verify_links.py and solve the wedge balances."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import runpy


def basis_represents(columns, target):
    """Solve for independent columns over Q and test nonnegative coordinates."""
    size = len(columns)
    rows = [list(map(Fraction, row)) for row in zip(*columns, target)]
    for i in range(size):
        pivot = next((r for r in range(i, len(rows)) if rows[r][i]), None)
        if pivot is None:
            return False
        rows[pivot], rows[i] = rows[i], rows[pivot]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j, row in enumerate(rows):
            if j != i and row[i]:
                rows[j] = [a - row[i] * b for a, b in zip(row, rows[i])]
    return all(not row[-1] for row in rows[size:]) and all(row[-1] >= 0 for row in rows[:size])


def feasible(weights):
    pairs = sorted(weights)
    ranks = sorted({r for pair in pairs for r in pair})
    columns = []
    for triple in combinations_with_replacement(ranks, 3):
        wedges = Counter(combinations(triple, 2))
        if wedges.keys() <= weights.keys():
            columns.append(tuple(wedges[p] for p in pairs))
    target = [weights[p] for p in pairs]
    return any(basis_represents(basis, target)
               for n in range(1, min(len(columns), len(pairs)) + 1)
               for basis in combinations(columns, n))


if __name__ == '__main__':
    checker = Path(__file__).resolve().parent.parent / 'transitive15/verify_links.py'
    data = runpy.run_path(str(checker))['marked_by_size'][14]
    survivors = {code for code, weights in data.items() if feasible(weights)}
    assert survivors == {'H?bB`zo', 'H?`cn`w', 'H?q`qjo', 'H?opuJo'}
    print('Rank-feasible 14-edge links', sorted(survivors))
