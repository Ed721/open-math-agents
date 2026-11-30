from itertools import combinations


def subsets(n):
    for size in range(n + 1):
        for vertices in combinations(range(n), size):
            yield frozenset(vertices)


def verify(n, edges, expected_triangles, alpha, bare_alpha):
    edges = {frozenset(edge) for edge in edges}
    all_sets = list(subsets(n))
    triangles = {
        vertices for vertices in all_sets
        if len(vertices) == 3
        and all(frozenset(pair) in edges for pair in combinations(vertices, 2))
    }
    assert triangles == {frozenset(triangle) for triangle in expected_triangles}
    assert all(sum(triangle <= vertices for triangle in triangles) < 4
               for vertices in all_sets if len(vertices) == 4)
    bare = {edge for edge in edges
            if not any(edge <= triangle for triangle in triangles)}
    independent = [vertices for vertices in all_sets
                   if not any(edge <= vertices for edge in edges)]
    bare_independent = [vertices for vertices in all_sets
                        if not any(edge <= vertices for edge in bare)]
    free = [vertices for vertices in bare_independent
            if not any(triangle <= vertices for triangle in triangles)]
    assert max(map(len, independent)) == max(map(len, free)) == alpha
    assert set.union(set(), *(vertices for vertices in independent
                              if len(vertices) == alpha)) == set(range(n))
    assert max(map(len, bare_independent)) == bare_alpha
    return [vertices for vertices in bare_independent if len(vertices) == bare_alpha]


edges10 = [(int(u), int(v)) for u, v in
           "04 06 07 09 15 17 26 28 37 38 39 48 59 69".split()]
assert verify(10, edges10, [(0, 6, 9)], 4, 5) == [frozenset([0, 1, 6, 8, 9])]
triangles12 = [(2, 6, 10), (3, 7, 11)]
edges12 = [(v, (v + 1) % 12) for v in range(12)]
edges12 += [edge for triangle in triangles12 for edge in combinations(triangle, 2)]
verify(12, edges12, triangles12, 5, 6)
pure = {0, 1, 4, 5, 8, 9}
sets = [{0, 2, 4, 7, 9}, {1, 3, 5, 8, 10},
        {0, 2, 5, 7, 9}, {1, 4, 6, 8, 11},
        {0, 3, 5, 8, 10}, {1, 4, 6, 9, 11}]
assert set.union(*sets) == set(range(12))
for first, second in zip(sets[::2], sets[1::2]):
    for vertices in (first, second):
        assert len(vertices) == 5
        assert not any({u, v} <= vertices for u, v in edges12)
    assert (first & pure) == (pure - second)
print("Both witnesses and all six block sets verified.")
