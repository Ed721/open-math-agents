"""Independent histogram and catalogue verification of the sharp 67-vertex cap."""
from itertools import product
from pathlib import Path
import tarfile

HERE = Path(__file__).parent
RAMSEY = [None, 1, 4, 9, 18, 25]
MIN_EDGES = [0, 0, 0, 0, 0, 1, 2, 3, 4, 6, 8, 10, 12, 17, 22, 27, 32, 41, 50, 57, 68, 77, 88, 101, 116]


def profiles(a, r):
    for histogram in product(range(a + 1), repeat=r):
        zero = a - sum(histogram)
        if zero >= 0:
            yield (0,) * zero + tuple(
                p for p, count in enumerate(histogram, 1) for _ in range(count)
            )


def candidates(a, b, z_max, maximum=False, with_exchange=False):
    r = 14 - a
    for profile in profiles(a, r):
        for z in range(67 - a - b, z_max + 1):
            if b + sum(profile) < 2 * (67 - a - z):
                continue
            cost = sum(max(0, z + 1 - RAMSEY[r + 1 - p]) for p in profile if p)
            q, t = divmod(z, r - 1)
            turan_edges = (r - 1) * q * (q - 1) // 2 + q * t + (q + bool(t) >= 4)
            edges = max(MIN_EDGES[z], (z * (z - RAMSEY[r - 1]) + 1) // 2, turan_edges)
            max_ordinary = 13 * z - cost - 2 * edges
            required = 0
            if maximum:
                required = z
            if with_exchange:
                required = max(required, 2 * z - 2 * (a - profile.count(r)))
            for e in range(edges, edges + (max_ordinary-required)//2 + 1):
                yield (z, e, profile, 13 * z - cost - 2 * e)


def graph_bits(row):
    n = row[0] - 63
    positions = ''.join(f'{ch-63:06b}' for ch in row[1:])
    rows = [0] * n
    index = 0
    for j in range(1, n):
        for i in range(j):
            if positions[index] == '1':
                rows[i] |= 1 << j
                rows[j] |= 1 << i
            index += 1
    assert set(positions[index:]) <= {'0'}
    return rows


def eligible_vertices(rows, threshold):
    return sum(
        sum(bool(bits & (1 << j)) and not bits & rows[j]
            for j in range(len(rows))) >= threshold
        for bits in rows
    )


assert not list(candidates(10, 50, 17))
assert not list(candidates(9, 44, 24, maximum=True, with_exchange=True))
survivors = []
with tarfile.open(HERE / "r45extreme.tar.gz") as archive:
    cache = {}
    for z, e, profile, max_ordinary in candidates(9, 45, 24, maximum=True, with_exchange=True):
        if (z, e) == (16, 34):
            survivors.append((z, e, profile))
            continue
        if (z, e) not in cache:
            rows = archive.extractfile(f"r45extreme/r45{z}.{e}.g6").read().splitlines()
            cache[z, e] = list(map(graph_bits, rows))
            assert all(len(g) == z and sum(x.bit_count() for x in g) == 2 * e for g in cache[z, e])
        upper = max(eligible_vertices(g, min(profile)) for g in cache[z, e])
        if 2 * z - upper <= max_ordinary:
            survivors.append((z, e, profile))
    assert len(cache[16, 32]) == 1 and eligible_vertices(cache[16, 32][0], 1) == 0

assert sorted(survivors) == [(16, e, (2, 2, 5, 5, 5, 5, 5, 5, 5)) for e in (32, 34)]
print("Independent histogram replay and catalogue filtering passed.")
