"""Check whether the 35-vertex Kalbfleisch graph admits three independent exterior vertices."""


VERTICES = 35
ALL = (1 << VERTICES) - 1
OFFSETS = (1, 7, 11, 16)
neighbors = [
    sum(1 << ((v + sign * d) % VERTICES) for d in OFFSETS for sign in (-1, 1))
    for v in range(VERTICES)
]
maximal_sets = []


def enumerate_maximal(selected, candidates, excluded):
    if candidates == 0 and excluded == 0:
        maximal_sets.append(selected)
    while candidates:
        vertex = candidates & -candidates
        candidates ^= vertex
        n = neighbors[vertex.bit_length() - 1]
        enumerate_maximal(selected | vertex, candidates & ~n, excluded & ~n)
        excluded |= vertex


enumerate_maximal(0, ALL, 0)
assert max(map(int.bit_count, maximal_sets)) == 8
eight_sets = [s for s in maximal_sets if s.bit_count() == 8]
missed = [
    sum(1 << i for i, s in enumerate(eight_sets) if not s & neighborhood)
    for neighborhood in maximal_sets
]
earlier_neighbors = [0] * len(maximal_sets)
edge_count = triangle_count = 0
for i, neighborhood in enumerate(maximal_sets):
    for j in range(i):
        if neighborhood & maximal_sets[j] or missed[i] & missed[j]:
            continue
        triangle_count += (earlier_neighbors[i] & earlier_neighbors[j]).bit_count()
        earlier_neighbors[i] |= 1 << j
        edge_count += 1
print(
    f"{len(maximal_sets)} maximal sets, {len(eight_sets)} eight-sets, "
    f"{edge_count} compatible pairs, {triangle_count} compatible triples"
)
assert (len(maximal_sets), len(eight_sets), edge_count, triangle_count) == (3365, 3360, 191100, 0)
