"""Check the two disjointness-graph packets and their Hall certificates."""

from itertools import combinations

PACKETS = (
    (5, tuple((1 << a) | (1 << b) for a, b in combinations(range(5), 2))),
    (8, (137, 164, 100, 41, 14, 98, 42, 81, 193, 133,
         11, 52, 26, 148, 146, 176, 69, 70, 73)),
)


def check(labels, masks):
    assert len(set(masks)) == len(masks)
    assert all(0 < mask < 1 << labels for mask in masks)
    assert all(a & b or b & c or c & a for a, b, c in combinations(masks, 3))
    counts = [0] * (labels + 1)

    def visit(candidates, union, size):
        assert union.bit_count() >= size
        counts[size] += 1
        for index, mask in enumerate(candidates):
            further = [other for other in candidates[index + 1:] if mask & other]
            visit(further, union | mask, size + 1)

    visit(masks, 0, 0)
    print(f"{labels=} vertices={len(masks)} independent_sets_by_size={counts}")


for packet in PACKETS:
    check(*packet)
