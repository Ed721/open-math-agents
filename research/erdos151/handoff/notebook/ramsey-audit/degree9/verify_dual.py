"""Verify the exact rank-wedge discharging certificate on the marked links."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path

WEIGHT = {(2, 3): -5, (3, 3): -10, (3, 4): 5, (3, 5): 5, (4, 4): -10}
TIGHT = {'GCrb`o', 'H?rF`zo'}


def decode(code):
    n = ord(code[0]) - 63
    bits = ''.join(f'{ord(c) - 63:06b}' for c in code[1:])
    edges = [(i,j) for (i,j), b in zip(((i,j) for j in range(n) for i in range(j)), bits) if b == '1']
    ranks = [sum(i in e for e in edges) for i in range(n)]
    return n, len(edges), Counter(tuple(sorted((ranks[a],ranks[b]))) for a,b in edges)


def main():
    if not __debug__:
        raise SystemExit('enable assertions for verification')
    supported = set()
    tight = set()
    min_positive = None
    for n, required in ((8,7),(9,61)):
        codes = Path(f'marked{n}.g6').read_text().splitlines()
        assert len(codes) == len(set(codes)) == required
        for code in codes:
            order, size, histogram = decode(code)
            assert n == order
            supported.update(histogram)
            slack = sum(weight * WEIGHT.get(pair,0) for pair,weight in histogram.items()) - (62 * size - 108 * order)
            assert slack >= 0
            if slack == 0:
                tight.add(code)
            elif min_positive is None or slack < min_positive:
                min_positive = slack
    assert tight == TIGHT and min_positive == 24
    assert {r for pair in supported for r in pair} == {2,3,4,5}
    triangles = Counter()
    for ranks in combinations_with_replacement(range(2,6),3):
        wedges = tuple(combinations(ranks,2))
        if all(pair in supported for pair in wedges):
            weight = sum(WEIGHT.get(pair,0) for pair in wedges)
            assert weight <= 0
            triangles[weight] += 1
    assert WEIGHT[3,3] * 3 == WEIGHT[4,4] * 3 == -30
    print('Verified 68 links, min positive link slack',min_positive,'tight',sorted(tight))
    print('Triangle wedge-weight counts', sorted(triangles.items()))


if __name__ == '__main__':
    main()
