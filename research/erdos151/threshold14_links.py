"""Check the finite link assertions for the threshold-fourteen proof.

Generate regen9.g6 and regen10.g6 with nauty 2.8.8 as described in Threshold14.md.
"""

from collections import Counter
from itertools import combinations
from pathlib import Path

from link_catalog import charge_score, decode, obstruction


def neighborhoods(order, edges):
    result = [set() for _ in range(order)]
    for u, v in edges:
        result[u].add(v)
        result[v].add(u)
    return result


def possible_donor_degrees(link):
    """Check which positions could send one unit to the center of this link."""
    result = []
    for position, neighbors in enumerate(link):
        degree = len(neighbors)
        if degree not in (4, 5):
            continue
        exterior = set(range(len(link))) - neighbors - {position}
        private = sum(
            all(not (link[v] & link[w] & exterior) for w in neighbors - {v})
            for v in neighbors
        )
        if private >= (4 if degree == 4 else 2):
            result.append(degree)
    return tuple(sorted(result))


def check_equality_link(link):
    """Check the local extensions used in the two equality cases."""
    vertices = set(range(10))
    if all(len(row) == 3 for row in link):
        for neighbors in link:
            for a, b in combinations(neighbors, 2):
                candidates = vertices - {a, b} - link[a] - link[b]
                assert any(y not in link[x] for x, y in combinations(candidates, 2))
        return
    for position in (8, 9):
        neighbors = link[position]
        degree = len(neighbors)
        assert sorted(len(link[v]) for v in neighbors) == {
            5: [2, 2, 2, 3, 3],
            6: [2, 2, 2, 2, 2, 3],
        }[degree]
        exterior = vertices - {position} - neighbors
        required = [3, 3] if degree == 5 else [2, 3]
        assert any(
            y not in link[x] and sorted((len(link[x]), len(link[y]))) == required
            for x, y in combinations(exterior, 2)
        )


def main():
    sizes = Counter()
    nine = set()
    recipient_counts = Counter()
    for order in (9, 10):
        path = Path(f"regen{order}.g6")
        for code in path.read_text().splitlines():
            size, edges = decode(code)
            assert size == order
            score = charge_score(order, edges)
            if score > 7 or obstruction(order, edges) is None:
                continue
            sizes[order, len(edges)] += 1
            if order == 9:
                assert score == 7
                nine.add(code)
                continue

            if len(edges) == 15:
                check_equality_link(neighborhoods(order, edges))
            omissions = [None, *edges] if len(edges) == 15 else [None]
            for omitted in omissions:
                retained = [edge for edge in edges if edge != omitted]
                link = neighborhoods(order, retained)
                if min(map(len, link)) < 2 or obstruction(order, retained) is None:
                    continue
                donors = possible_donor_degrees(link)
                assert len(donors) <= 30 - 2 * len(retained)
                if len(donors) == 2:
                    assert donors == (5, 5)
                recipient_counts[len(retained), donors] += 1

    assert nine == {"H?BEFo}", "H?q`qjo", "H?opuJo"}
    assert sizes == {(9, 14): 3, (10, 14): 48, (10, 15): 6}
    assert recipient_counts == {
        (14, ()): 84,
        (14, (4,)): 1,
        (14, (5,)): 4,
        (14, (5, 5)): 3,
        (15, ()): 6,
    }
    print("Marked ambient links by (order, edges):", sorted(sizes.items()))
    print("Recipient links by (edges, donor degrees):", sorted(recipient_counts.items()))


if __name__ == "__main__":
    main()
