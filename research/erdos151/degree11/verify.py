"""Check the finite induction and the linear bound for maximum degree eleven."""
from fractions import Fraction
import sys

ABSENT = 1000
# Entries are lower bounds for the maximum order with independence at most k.
WITNESSES = {
    1: 2, 2: 5, 3: 8, 4: 13, 5: 17, 6: 22, 7: 27, 8: 35, 9: 39, 10: 46,
    14: 73, 15: 81, 16: 91, 18: 105, 19: 110, 20: 121, 21: 130,
    23: 150, 24: 159, 27: 180,
}
# An order at least the k-th entry guarantees an independent k-set.
THRESHOLDS = (1, 3, 6, 9, 14, 18, 23, 28, 36, 41, 50, 59, 68)


def verify(rows):
    assert rows and all(len(row) == 12 for row in rows)
    # Retaining one subset of r compatible vertices costs at most 25r/4
    # for some available r in every profile.
    assert all(any(4 * d <= 25 * r for r, d in enumerate(row, 1)) for row in rows)

    orders = [0]
    for k in range(1, 46):
        orders.append(max([orders[-1] + 1, WITNESSES.get(k, 0)] + [
            orders[j] + orders[k-j] + j for j in range(1, k//2+1)
        ]))
    assert all(orders[k] >= 25*k//4 for k in range(23, 46))
    assert 4 * (orders[23] + 23) >= 25 * 23

    occupation = Fraction(1)
    for d in range(1, 12):
        occupation = (1 + d * (d-1) * occupation) / (1+d*d)
    assert occupation >= Fraction(4, 25)

    # Guaranteed numerical lower bounds apply even to edge-colorable graphs.
    # For a counterexample the stronger noncolorable branch is available.
    guaranteed = [0]
    for n in range(1, 139):
        colorable = max(sum(n >= t for t in THRESHOLDS),
                        -(-n * occupation.numerator // occupation.denominator))
        core = min(max(r + (guaranteed[n-cost] if cost <= n else 0)
                       for r, cost in enumerate(row, 1) if cost != ABSENT)
                   for row in rows)
        current = max(guaranteed[-1], min(colorable, core))
        if n <= 66:
            current = max(current, sum(n >= t for t in THRESHOLDS))
        guaranteed.append(current)
        if n >= 67:
            assert orders[core] >= n, (n, core, orders[core])
    print("Checked all orders 67–138 and the gluing induction for later orders.")


if __name__ == "__main__":
    verify([tuple(map(int, line.split())) for line in sys.stdin])
