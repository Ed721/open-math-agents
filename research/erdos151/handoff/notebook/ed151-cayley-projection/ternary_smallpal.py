from itertools import product,permutations
from collections import Counter
from pathlib import Path
def read_vectors(rank, integers):
    return [tuple(v // 3**i % 3 for i in range(rank)) for v in integers]

def add(a,b):
    return tuple((x+y)%3 for x,y in zip(a,b))

def neg(a):
    return tuple((-x)%3 for x in a)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b)) % 3

# Each label has one of six three-bit color palettes, all nonconstant.
palettes=[v for v in product(range(2),repeat=3) if len(set(v))==2]
safe={}
for a,b,c in product(range(6),repeat=3):
    safe[a,b,c]=all(len({palettes[a][p],palettes[b][q],palettes[c][r]})>1
                    for p,q,r in permutations(range(3)))

def try_label_color(vs,l):
    z=[v for v in vs if not dot(v,l)]
    if len(z)!=1:return None
    ext=[v if dot(v,l)==1 else neg(v) for v in vs if dot(v,l)]
    hz=z+[neg(z[0])]
    pairs=[(i,j) for i,x in enumerate(ext) for j,y in enumerate(ext[:i])
                if add(x,neg(y)) in hz]
    tris=[(i,j,k) for i,x in enumerate(ext) for j,y in enumerate(ext[:i])
                for k,w in enumerate(ext[:j]) if all(a==0 for a in add(add(x,y),w))]
    length=len(ext)
    for i,j in pairs:
        assert sum(i in p for p in pairs)==sum(j in p for p in pairs)==1
    idx=tuple((tuple(p for p in pairs if i in p),tuple(t for t in tris if i in t))
                for i in range(length))
    lhs=sorted(range(length),key=lambda i:-(2*len(idx[i][0])+len(idx[i][1])))
    result=[None]*length
    def go(i):
        if i==length:return list(result)
        p=lhs[i]
        colors=range(6) if i else (0,1,2) # symmetry via color inversion
        for c in colors:
            result[p]=c
            if any(result[a] is not None and result[b] is not None and result[a]+result[b]!=5
                   for a,b in idx[p][0]): continue
            if any(None not in (result[a],result[b],result[d]) and not safe[result[a],result[b],result[d]]
                   for a,b,d in idx[p][1]):continue
            r=go(i+1)
            if r is not None:return r
        result[p]=None
        return None
    return go(0)

cnt=Counter()
work=Path(__file__).resolve().parent
with (work/'ternary-small-certs.txt').open('w') as o:
 for line in (work/'ternary-unresolved.txt').read_text().splitlines():
    words=line.split();r=int(words[2]); gs=tuple(map(int,words[5:])); vs=read_vectors(r,gs)
    for l in product(range(3),repeat=r):
        if next((x for x in l if x),0)!=1:continue
        try_result=try_label_color(vs,l)
        if try_result is not None:
            cnt[r,'solved']+=1
            o.write(f'{r} {" ".join(map(str,gs))} / '+''.join(map(str,l))+' / '+''.join(map(str,try_result))+'\n')
            break
    else: cnt[r,'bad']+=1
assert cnt == {(4, 'solved'): 5312, (5, 'solved'): 360}, cnt
print('all ternary cases verified:', dict(cnt))
