from functools import cache
from itertools import combinations
from pathlib import Path

def pair_set(vertices):
    return set(combinations(vertices, 2))

def decode(code, n):
    return {(i, j) for position, (i, j) in
            enumerate((i, j) for j in range(1, n) for i in range(j))
            if (ord(code[1 + position // 6]) - 63) & (32 >> (position % 6))}

def tight_types():
    n = 8
    for code in Path(__file__).with_name('tf8.g6').read_text().splitlines():
        q = decode(code, n)
        p = pair_set(range(n)) - q
        if any(pair_set(s) <= p for s in combinations(range(n), 4)):
            continue
        triangles = [s for s in combinations(range(n), 3) if pair_set(s) <= p]
        pe = sorted(p)
        assert all(any(set(e) <= set(t) for t in triangles) for e in pe)
        allowed = [[] for e in pe]
        for size in range(2, 6):
            for s in combinations(range(n), size):
                if any(set(t) <= set(s) for t in triangles):
                    continue
                pairs = pair_set(s)
                mask = sum(1 << j for j, e in enumerate(pe) if e in pairs)
                for j in range(len(pe)):
                    if mask & (1 << j):
                        allowed[j].append((size, mask))
        @cache
        def bound(remaining):
            if not remaining:
                return 0, 0
            pivot = (remaining & -remaining).bit_length() - 1
            best_degree = best_labels = 100
            for size, mask in allowed[pivot]:
                degree, labels = bound(remaining & ~mask)
                best_degree = min(best_degree, size + degree)
                best_labels = min(best_labels, 1 + labels)
            return best_degree, best_labels
        minimum_incidence, minimum_labels = bound((1 << len(pe)) - 1)
        print(code, len(pe), len(triangles), minimum_incidence, minimum_labels)

if __name__ == '__main__':
    tight_types()
