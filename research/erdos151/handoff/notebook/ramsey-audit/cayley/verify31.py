"""Verify the two explicit ordinary edge colorings on the Z_31 exceptions."""

from itertools import combinations

P = 31
STEPS = (1, 2, 4, 8, 16)
EXTRA_COLORS = "1000101000001010000010100000111"


def edge(x, y):
    return tuple(sorted((x % P, y % P)))


def verify(extra):
    steps = STEPS + ((5,) if extra else ())
    allowed = {a % P for d in steps for a in (d, -d)}
    shifts = (0, 1, 1, 0, 2) if extra else (0,) * 5
    phases = (0, 1, 0, 1, 1) if extra else (0,) * 5
    colors = {
        edge(x, x + a): ((x * pow(a, -1, P) - shifts[i]) % P % 2) ^ phases[i]
        for i, a in enumerate(STEPS)
        for x in range(P)
    }
    if extra:
        colors.update({edge(x, x + 5): int(c) for x, c in enumerate(EXTRA_COLORS)})
    assert set(colors) == {
        (u, v) for u, v in combinations(range(P), 2) if (v - u) % P in allowed
    }
    assert not any(
        all((v - u) % P in allowed for u, v in combinations(c, 2))
        for c in combinations(range(P), 4)
    )
    triangles = 0
    for triple in combinations(range(P), 3):
        edges = tuple(combinations(triple, 2))
        if all(e in colors for e in edges):
            assert len({colors[e] for e in edges}) == 2
            triangles += 1
    print(f"{len(steps)} inverse pairs: {len(colors)} edges, {triangles} bichromatic triangles")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions for this checker")
    verify(False)
    verify(True)
