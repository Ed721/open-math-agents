"""Check the induced C5 in Lu's edge-transitive circulant L(9697,4)."""
from itertools import combinations

order = 9697
step = 4
degree = 1212
cycle = (1, 8209, 8208, 4588, 8246)

def main():
    if not __debug__:
        raise SystemExit('verification needs assertions')
    steps = {pow(step, i, order) for i in range(degree)}
    assert len(steps) == degree and pow(step, degree, order) == 1
    assert 0 not in steps and steps == {(-s) % order for s in steps}
    assert len(set(cycle)) == 5 and all(0 <= v < order for v in cycle)
    for i, j in combinations(range(len(cycle)), 2):
        edge = (cycle[j] - cycle[i]) % order in steps
        assert edge == ((j-i) % 5 in (1,4))
    print(f'Verified induced five-cycle {cycle} in L({order},{step}).')

if __name__ == '__main__':
    main()
