"""Check the small plateau counterexample to additive extension."""
from itertools import combinations

modulus = 12
steps = {2,3,9,10}
adjacent = lambda i,j: (i-j)%modulus in steps

def independent(vertices):
    return all(not adjacent(i,j) for i,j in combinations(vertices,2))

def main():
    if not __debug__:
        raise SystemExit('verification requires assertions')
    assert all(sum(adjacent(i,j) for j in range(modulus)) == 4 for i in range(modulus))
    assert not any(all(adjacent(i,j) for i,j in combinations(T,2))
                   for T in combinations(range(modulus),3))
    assert independent((0,1,6,7))
    assert not any(independent(S) for S in combinations(range(modulus),5))
    print('Verified triangle-free four-regular Z12 circulant with alpha four.')

if __name__=='__main__':
    main()
