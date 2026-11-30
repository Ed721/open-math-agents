from itertools import combinations
from random import Random
from collections import Counter

n=12
base=(1<<n)-1
edges=list(combinations(range(n),2))
rng=Random(155)
sets4=[sum(1<<v for v in s) for s in combinations(range(n),4)]
sets5=[sum(1<<v for v in s) for s in combinations(range(n),5)]

def bits(mask):
    while mask:
        bit=mask&-mask
        mask^=bit
        yield bit.bit_length()-1

def independent(a,S):
    return all(not a[v]&S for v in bits(S))

def verify(a):
    if not any(a[u]>>v&1 and a[u].bit_count()==a[v].bit_count()==4 for u,v in edges):
        return
    if not any(independent(a,s)for s in sets4) or any(independent(a,s) for s in sets5):
        return
    if any(a[u]&a[v] for u,v in edges if a[u]>>v&1):
        return
    m4=[s for s in sets4 if independent(a,s)]
    mandatory=[]
    for u,v in edges:
        if not a[u]>>v&1:
            continue
        m=(1<<u)|(1<<v)
        if any(s&m==m and not(a[u]|a[v])&(s^m) and independent(a,s^m) for s in sets5):
            mandatory.append(m)
    for P in range(1<<n):
        if any(P&s==0 for s in m4):
            # The apex and four independent old nonneighbors are free.
            continue
        if any(P&e==e for e in mandatory):
            # The edge newly made nonbare lies in an old free five-set.
            continue
        b=[N|((1<<n) if P>>i&1 else 0)for i,N in enumerate(a)]+[P]
        tris=[tuple(x)for x in combinations(range(n+1),3)
              if all(b[u]>>v&1 for u,v in combinations(x,2))]
        if any(b[u]&b[v]&b[w] for u,v,w in tris):
            continue
        bare=[(1<<u)|(1<<v) for u,v in combinations(range(n+1),2) if b[u]>>v&1 and not (b[u]&b[v])]
        tris=[sum(1<<v for v in t)for t in tris]
        if not any(all(s&c!=c for c in bare+tris)
                   for s in sets5+[s|1<<n for s in sets4]):
            return
    return True

def generate():
    for j in range(1000000):
        rng.shuffle(edges)
        a=[0]*n
        for u,v in edges:
            if (a[u]|a[v])&0 or a[u]&a[v]:
                continue
            if a[u].bit_count()==4 or a[v].bit_count()==4:
                continue
            a[u]|=1<<v;a[v]|=1<<u
        if verify(a):
            print(j,sorted((u,v)for u,v in edges if a[u]>>v&1))
            for row in a:print(''.join(str(row>>v&1)for v in range(n)))
            return
    print('none')

if __name__=='__main__':generate()
