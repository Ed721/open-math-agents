from functools import lru_cache
from itertools import combinations, product

V=frozenset(range(6))
triples=tuple(frozenset(t) for t in combinations(V,3))
partitions=tuple((tuple(sorted(t)),tuple(sorted(V-t))) for t in triples if 0 in t)
edges=tuple(tuple(sorted((tuple(sorted(a)),tuple(sorted(b)))))
            for a,b in combinations(triples,2) if len(a&b)==2)
index={e:i for i,e in enumerate(edges)}
CELLS=tuple(product(range(3),repeat=2))
ALL_CELLS=(1<<9)-1
INCOMPATIBLE = tuple(sum(1<<j for j,(d,v) in enumerate(CELLS)
                         if ((u==d) != (c==v))) for u,c in CELLS)

@lru_cache(None)
def max_mixed_absent(left,right):
    best=-1
    selected=left
    while selected:
        choices=right
        rem=selected
        while rem and choices:
            i=(rem&-rem).bit_length()-1
            choices &= INCOMPATIBLE[i]
            rem &= rem-1
        if choices:
            best=max(best,selected.bit_count()+choices.bit_count())
        selected=(selected-1)&left
    return best

def bit(a,b):
    return 1<<index[tuple(sorted((tuple(sorted(a)),tuple(sorted(b)))))]

incidences=[]
for A,B in partitions:
    a,b=frozenset(A),frozenset(B)
    left=tuple(bit(a,(a-{A[i]})|{B[j]}) for i,j in CELLS)
    right=tuple(bit(b,(b-{B[j]})|{A[i]}) for i,j in CELLS)
    incidences.append((left,right))

def scan(required=0, forbidden=0):
    best=90
    counts={}
    for state in product((0,1,2), repeat=10):
        forced=required
        for i,chosen in enumerate(state):
            if chosen<2:
                forced |= sum(incidences[i][chosen])
        if forced&forbidden:
            continue
        f=forced.bit_count()
        needed=0
        for i,chosen in enumerate(state):
            if chosen<2:
                continue
            left,right=(sum(1<<j for j,b in enumerate(edges) if not b&forced)
                        for edges in incidences[i])
            maxabs=max_mixed_absent(left,right)
            if maxabs<0:
                break
            needed += left.bit_count()+right.bit_count()-maxabs
        else:
            b=f+(needed+1)//2
            best=min(best,b)
            z=sum(c<2 for c in state)
            counts[z]=min(counts.get(z,90),b)
    return best,counts

if __name__=='__main__':
    assert max_mixed_absent(ALL_CELLS, ALL_CELLS)==5
    best, bounds = scan()
    assert best==57
    assert [bounds[z] for z in range(11)]==[65,63,61,59,58,57,58,59,59,60,60]
    print(best, dict(sorted(bounds.items())))
