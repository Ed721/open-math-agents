from itertools import combinations

def circulant(n, steps):
    return [(u, v) for u, v in combinations(range(n), 2)
            if (v-u) % n in steps or (u-v) % n in steps]

def verify(n, edges, alpha):
    pairs=set(edges)
    assert all(not all(p in pairs for p in combinations(S,2))
               for S in combinations(range(n),3))
    assert all(any(p in pairs for p in combinations(S,2))
               for S in combinations(range(n),alpha+1))
    assert any(all(p not in pairs for p in combinations(S,2))
               for S in combinations(range(n),alpha))

verify(7, circulant(7,{1}),3)
verify(13, circulant(13,{1,5}),4)
print("C7 trigger and 13-vertex reserve gadget verified.")
