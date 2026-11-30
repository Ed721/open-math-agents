"""Convert the compressed color certificates to the record format read by verify.cpp."""

import gzip
import json
import sys


def emit(record):
    code = record["code"]
    order = ord(code[0]) - 63
    assert order == 9
    bits = "".join(f"{ord(char) - 63:06b}" for char in code[1:])
    pairs = ((u, v) for v in range(order) for u in range(v))
    edges = [edge for edge, bit in zip(pairs, bits) if bit == "1"]

    entries = record["edges"]
    colors = {tuple(edge): color for edge, color in entries}
    assert len(colors) == len(entries) and set(colors) == set(edges)
    assert all(color in (0, 1) for color in colors.values())
    red_edges = sum(colors[edge] << i for i, edge in enumerate(edges))

    spokes = dict(record["spokes"])
    assert len(spokes) == len(record["spokes"])
    assert all(0 <= mask < 1 << order for mask in spokes)
    print(code, red_edges, *(spokes.get(mask, -1) for mask in range(1 << order)))


with gzip.open(sys.argv[1], "rt") as certificates:
    for line in certificates:
        emit(json.loads(line))
