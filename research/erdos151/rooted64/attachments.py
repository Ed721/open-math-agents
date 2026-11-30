"""Exhaust cross-mask attachments over the final order-twelve graphs."""
from argparse import ArgumentParser
from collections import defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path

from graph import induced, indices, iso, parse, signature


def marked_lookup():
    induced_links = {8: defaultdict(set), 9: defaultdict(set)}
    for order, bucket in induced_links.items():
        for code in Path(f"marked{order}.g6").read_text().splitlines():
            graph = parse(code)
            for mask in range(1 << order):
                trace = induced(graph, mask)
                bucket[signature(trace)].add(trace)

    @cache
    def fits(trace, order):
        return any(iso(trace, candidate) for candidate in induced_links[order][signature(trace)])

    return fits


def extensions(inside, inside_edges, fits, cycle):
    """Yield attachments surviving the necessary conditions for each possible P."""
    n = len(inside)
    if cycle:
        assert n == 11 and inside_edges in (34, 35)
        p_graphs = [{(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}]
        s = 5
    else:
        assert n == 12 and inside_edges in (38, 39)
        p_graphs = [{(0, 1), (2, 3)}, {(0, 1), (1, 2), (2, 3)}]
        s = 4
    internal_degree = tuple(row.bit_count() for row in inside)
    triangles = [sum(1 << v for v in triple)
                 for triple in combinations(range(n), 3)
                 if all(inside[u] >> v & 1 for u, v in combinations(triple, 2))]

    for p_edges in p_graphs:
        p_degree = tuple(sum(p in edge for edge in p_edges) for p in range(s))
        extra = 64 - s - len(p_edges) + inside_edges - 8 * n
        for nine_count in range(extra + 1):
            for nine_vertices in combinations(range(n), nine_count):
                degrees = tuple(8 + (u in nine_vertices) for u in range(n))
                required = tuple(d - t for d, t in zip(degrees, internal_degree))
                if any(d < 0 or d > s for d in required):
                    continue
                allowed_vertices = sum(1 << u for u, d in enumerate(required) if d)

                def trace(u, assignments):
                    old = list(indices(inside[u]))
                    boundary = [(p, mask) for p, mask in assignments if mask >> u & 1]
                    neighbors = old + [n + p for p, _ in boundary]
                    rows = [0] * len(neighbors)
                    boundary_masks = dict(boundary)
                    for i, j in combinations(range(len(rows)), 2):
                        a, b = neighbors[i], neighbors[j]
                        if b < n:
                            adjacent = inside[a] >> b & 1
                        elif a < n:
                            adjacent = boundary_masks[b - n] >> a & 1
                        else:
                            adjacent = (a - n, b - n) in p_edges
                        if adjacent:
                            rows[i] |= 1 << j
                            rows[j] |= 1 << i
                    return tuple(rows)

                def compatible(a, b):
                    common = a & b
                    return common and not any(inside[u] & common for u in indices(common))

                masks_by_p = []
                for p, d in enumerate(p_degree):
                    masks = []
                    for mask in range(1 << n):
                        size = mask.bit_count()
                        if mask & ~allowed_vertices or not (4 if d == 1 else 2) <= size <= 8 - d:
                            continue
                        if any(mask & triangle == triangle for triangle in triangles):
                            continue
                        if size == 2 and not any(inside[u] & mask for u in indices(mask)):
                            continue
                        # Even ignoring the other P-vertices, this is an induced portion of the link.
                        if all(fits(trace(u, [(p, mask)]), degrees[u]) for u in indices(mask)):
                            masks.append(mask)
                    masks_by_p.append(masks)
                if not all(masks_by_p):
                    continue

                def pair_table(a, b):
                    table = defaultdict(list)
                    for left, right in product(masks_by_p[a], masks_by_p[b]):
                        if not compatible(left, right):
                            continue
                        counts = tuple((left >> u & 1) + (right >> u & 1) for u in range(n))
                        if any(c > t for c, t in zip(counts, required)):
                            continue
                        assignment = [(a, left), (b, right)]
                        if all(fits(trace(u, assignment), degrees[u]) for u in indices(left | right)):
                            table[counts].append(assignment)
                    return table

                first = pair_table(0, 1)
                second = pair_table(2, 3)
                extra_masks = masks_by_p[4] if cycle else [0]
                for final in extra_masks:
                    remaining = tuple(d - (final >> u & 1) for u, d in enumerate(required))
                    for counts, pairs in first.items():
                        complement = tuple(t - c for t, c in zip(remaining, counts))
                        for left, right in product(pairs, second.get(complement, ())):
                            assignment = left + right
                            if cycle:
                                assignment.append((4, final))
                            all_masks = dict(assignment)
                            if not all(compatible(all_masks[a], all_masks[b]) for a, b in p_edges):
                                continue
                            if all(fits(trace(u, assignment), degrees[u]) for u in range(n)):
                                yield p_edges, assignment


def main():
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--cycle", action="store_true")
    args = parser.parse_args()
    fits = marked_lookup()
    graphs = args.input.read_text().splitlines()
    for code in graphs:
        inside = parse(code)
        edges = sum(row.bit_count() for row in inside) // 2
        if next(extensions(inside, edges, fits, args.cycle), None) is not None:
            raise SystemExit(f"An attachment survived for {code}")
    print(f"{len(graphs)} attachment cases excluded")


if __name__ == "__main__":
    main()
