from itertools import combinations

V=tuple(range(6))
EDGES=tuple(combinations(V,2))
TRIPLES=tuple(combinations(V,3))
EDGE={e:i for i,e in enumerate(EDGES)}
TRIPLE_EDGES={t:tuple(EDGE[e] for e in combinations(t,2)) for t in TRIPLES}

def palettes(pair, missing=()):
    others=tuple(x for x in V if x not in pair)
    local_edges=tuple(i for i,e in enumerate(EDGES) if e!=pair)
    triple_edges=[te for t,te in TRIPLE_EDGES.items() if not set(pair)<=set(t) and t not in missing]
    present_pages=tuple(x for x in others if tuple(sorted(pair+(x,))) not in missing)
    crosses=set()
    for raw in range(1<<len(local_edges)):
        # Quotient by complementary colors.
        if raw&1:continue
        bits={e:raw>>i&1 for i,e in enumerate(local_edges)}
        if any(bits[a]==bits[b]==bits[c] for a,b,c in triple_edges):continue
        signs=[[],[]]
        for x in present_pages:
            a,b=(bits[EDGE[tuple(sorted((z,x)))]] for z in pair)
            if a==b:signs[a].append(x)
        crosses.add(frozenset(tuple(sorted((a,b))) for a in signs[0] for b in signs[1]))
    return tuple(c for c in crosses if not any(c2<c for c2 in crosses))

def two_monochromatic_intersections():
    sizes = set()
    for mask in range(1 << (len(EDGES)-1)):
        kept = []
        for t,(a,b,c) in TRIPLE_EDGES.items():
            if mask>>a&1 == mask>>b&1 == mask>>c&1:
                kept.append(t)
        if len(kept)==2:
            sizes.add(len(set(kept[0])&set(kept[1])))
    return sizes

if __name__=='__main__':
    assert two_monochromatic_intersections() == {0,1,2}
    normal = {frozenset(tuple(sorted((a,b))) for a in part for b in set((2,3,4,5))-set(part))
              for part in combinations((2,3,4,5),2)}
    assert set(palettes((0,1))) == normal
    expected = {
        (0,1): {frozenset({(3,4),(3,5)}),frozenset({(3,4),(4,5)}),frozenset({(3,5),(4,5)})},
        (0,3): {frozenset({(i,j)}) for i in (1,2) for j in (4,5)},
        (3,4): {frozenset({(i,5)}) for i in (0,1,2)},
    }
    for pair,cuts in expected.items():
        actual=set(palettes(pair,((0,1,2),)))
        assert actual==cuts
        print(pair, sorted(map(sorted,actual)))
