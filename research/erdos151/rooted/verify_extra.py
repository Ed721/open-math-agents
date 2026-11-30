"""Verify the unrestricted spoke palettes on the exceptional graph6 entries."""

import gzip
import json
import sys
from itertools import combinations
from pathlib import Path


def check(record):
    code = record["code"]
    n = ord(code[0]) - 63
    assert n == 10
    bits = "".join(f"{ord(c) - 63:06b}" for c in code[1:])
    pairs = [(i, j) for j in range(n) for i in range(j)]
    edges = {e for e, bit in zip(pairs, bits) if bit == "1"}
    masks = {e: (1 << e[0]) | (1 << e[1]) for e in edges}
    colors = {tuple(e): c for e, c in record["edges"]}
    assert len(colors) == len(record["edges"]) and set(colors) == edges
    assert all(c in (0, 1) for c in colors.values())
    triangles = []
    for q in combinations(range(n), 3):
        es = set(combinations(q, 2))
        if es <= edges:
            assert len({colors[e] for e in es}) == 2
            triangles.append(sum(1 << x for x in q))
    spokes = dict(record["spokes"])
    assert len(spokes) == len(record["spokes"])
    assert set(spokes) == {m for m in range(1 << n) if all(t & m != t for t in triangles)}
    for m, red in spokes.items():
        assert red >= 0 and red & m == red
        for e, verts in masks.items():
            if m & verts == verts:
                assert red & verts != (verts if colors[e] else 0)
        for other, other_red in spokes.items():
            common = other & m
            if red & other_red and common & ~(red | other_red):
                assert any(common & verts == verts for verts in masks.values())
    return code


def main():
    exceptions = Path(sys.argv[1]).read_text().splitlines()
    with gzip.open(sys.argv[2], "rt") as f:
        verified = [check(json.loads(row)) for row in f]
    assert len(set(exceptions)) == len(exceptions) == len(verified) == 11
    assert set(exceptions) == set(verified)
    print("Replayed all 11 remaining color palettes.")


if __name__ == "__main__":
    main()
