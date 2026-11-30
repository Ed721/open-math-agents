"""Enumerate necessary arc and triangle orbit data for a transitive local graph."""
from collections import Counter, defaultdict
from itertools import permutations, product


def decode(code):
    order = ord(code[0]) - 63
    link = [set() for _ in range(order)]
    bits = ''.join(f'{ord(c) - 63:06b}' for c in code[1:])
    pairs = ((i, j) for j in range(order) for i in range(j))
    for (i, j), bit in zip(pairs, bits):
        if bit == '1':
            link[i].add(j)
            link[j].add(i)
    return link


def stabilizer_subgroups(link):
    by_signature = defaultdict(list)
    edges = [(i, j) for i, row in enumerate(link) for j in row if i < j]
    for i, row in enumerate(link):
        signature = len(row), tuple(sorted(len(link[j]) for j in row))
        by_signature[signature].append(i)

    blocks = list(by_signature.values())
    automorphisms = []
    for images in product(*(permutations(block) for block in blocks)):
        image = list(range(len(link)))
        for block, permuted in zip(blocks, images):
            for i, j in zip(block, permuted):
                image[i] = j
        if all(image[j] in link[image[i]] for i, j in edges):
            automorphisms.append(tuple(image))

    number = {a: i for i, a in enumerate(automorphisms)}
    multiply = [[number[tuple(a[j] for j in b)] for b in automorphisms]
                for a in automorphisms]
    identity = number[tuple(range(len(link)))]
    initial = frozenset([identity])
    stack, seen = [initial], {initial}
    while stack:
        subgroup = stack.pop()
        yield [automorphisms[i] for i in subgroup]
        for generator in range(len(automorphisms)):
            if generator in subgroup:
                continue
            generators = (*subgroup, generator)
            closure, todo = set(subgroup), [generator]
            while todo:
                current = todo.pop()
                if current not in closure:
                    closure.add(current)
                    todo.extend(multiply[current][a] for a in generators)
            new = frozenset(closure)
            if new not in seen:
                seen.add(new)
                stack.append(new)


def involutions(compatible, remaining):
    if not remaining:
        yield {}
        return
    first = min(remaining)
    for second in sorted(remaining & compatible[first]):
        for rest in involutions(compatible, remaining - {first, second}):
            yield {first: second, second: first, **rest}


def orbit_partition(items, group):
    orbits = {tuple(sorted({tuple(g[i] for i in item) for g in group}))
              for item in items}
    return sorted(orbits)


def local_systems(code):
    link = decode(code)
    for group in stabilizer_subgroups(link):
        arcs = orbit_partition([(i,) for i in range(len(link))], group)
        wedges = orbit_partition([(i, j) for i, row in enumerate(link) for j in row], group)
        arc_type = {i: k for k, orbit in enumerate(arcs) for (i,) in orbit}
        wedge_type = {edge: k for k, orbit in enumerate(wedges) for edge in orbit}
        endpoints = [(arc_type[i], arc_type[j]) for o in wedges for i, j in o[:1]]
        reverse = [wedge_type[j, i] for o in wedges for i, j in o[:1]]
        compatible = [{k for k, other in enumerate(arcs)
                       if len(other) == len(orbit) and len(link[other[0][0]]) == len(link[orbit[0][0]])}
                      for orbit in arcs]

        for opposite in involutions(compatible, set(range(len(arcs)))):
            rotations = {}
            for f, (a, b) in enumerate(endpoints):
                for g, (c, d) in enumerate(endpoints):
                    if opposite[b] != c or len(wedges[f]) != len(wedges[g]):
                        continue
                    for h, (e, k) in enumerate(endpoints):
                        if opposite[d] != e or opposite[k] != a or len(wedges[g]) != len(wedges[h]):
                            continue
                        arrows = [(f, g), (g, h), (h, f),
                                  (reverse[f], reverse[h]), (reverse[h], reverse[g]),
                                  (reverse[g], reverse[f])]
                        if len(set(arrows)) != len(dict(arrows)):
                            continue
                        key = tuple(sorted(set(arrows)))
                        rotations[key] = (b, d, k)

            by_wedge = [[] for _ in wedges]
            for rotation, word in rotations.items():
                block = frozenset(x for x, _ in rotation)
                weight = sum(len(wedges[x]) for x in block)
                for x in block:
                    by_wedge[x].append((block, word, weight))

            def cover(left, faces):
                if not left:
                    yield faces
                    return
                options = min(([choice for choice in by_wedge[x] if choice[0] <= left]
                               for x in left), key=len)
                for block, word, weight in options:
                    yield from cover(left - block, faces + [(word, weight)])

            for faces in cover(set(range(len(wedges))), []):
                yield group, arcs, opposite, faces


def check_matching_types(code, expected):
    link = decode(code)
    census = Counter()
    for _, arcs, opposite, faces in local_systems(code):
        types = []
        for i, orbit in enumerate(arcs):
            x, y = orbit[0][0], arcs[opposite[i]][0][0]
            count = int(x in link[8]) + int(y in link[8])
            types.append('M' if x == 8 else ['Z', 'Y', 'X'][count])
        inventory = Counter()
        for word, count in faces:
            inventory[''.join(sorted(types[i] for i in word))] += count
        aa = sum(len(orb) for i, orb in enumerate(arcs) if types[i] == 'X')
        # Ordered wedges per vertex, six per triangle in the full graph.
        required = {0: {'MYY': 12, 'YYY': 16},
                    2: {'MXY': 12, 'XZZ': 6, 'YYZ': 6, 'YYY': 4}}
        assert aa in required and inventory == required[aa], (aa, inventory)
        census[aa] += 1
    assert census == expected
    print(code, 'matching inventories by AA incidence', census)


if __name__ == '__main__':
    check_matching_types('H?q`qjo', {0: 14, 2: 8})
    check_matching_types('H?opuJo', {0: 61, 2: 16})
