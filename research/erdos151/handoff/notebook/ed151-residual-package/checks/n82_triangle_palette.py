from itertools import combinations,permutations,product
from functools import lru_cache
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('multistar.py')))
graph=m['graph']; minimals=m['minimals']

def leaf_states():
    A=graph('G?`F`w')
    palettes=set()
    for p,Y in enumerate(A):
        if len(Y)!=4:
            continue
        Z=set(range(8))-{p,*Y}
        for q in Y:
            extras=A[q]-{p}
            if len(extras)!=1 or not all(x in Z for x in extras):
                continue
            z=next(iter(extras))
            if sum(z in A[w] for w in Y)<2:
                continue # required distinguished overlap hub
            for U in permutations(Y-{q}):
                order=(*U,z,*sorted(Z-{z}))
                for old in m['precolors'](A,order):
                    allowed=0
                    for center in range(128):
                        vbits=center&7
                        va=(center>>3)&1
                        ay=(center>>4)&1
                        vy=(center>>5)&1
                        ax=(center>>6)&1
                        if va==ay==vy:
                            continue
                        if any((s>>3)&1==ax and all(not(((s>>i)&1)==((vbits>>i)&1)==va)for i in range(3))for s in old):
                            allowed|=1<<center
                    palettes.add(allowed)
    return minimals(palettes)

def solve(code,a,y,pals):
    A=graph(code);q=len(A)
    U=sorted(set(range(q))-{a,y})
    if not y in A[a]:
        return False
    def lift(indices):
        sig=[0]*128
        for full in range(1<<(len(U)+5)):
            local=sum(((full>>i)&1)<<j for j,i in enumerate(indices))
            sig[local]|=1<<full
        return [sum(sig[i]for i in range(128)if (p>>i)&1)for p in pals]
    n=len(U)
    a_indices=[U.index(x)for x in sorted(A[a]-{y})]+[n,n+2,n+1,n+3]
    y_indices=[U.index(x)for x in sorted(A[y]-{a})]+[n+1,n+2,n,n+4]
    good_masks=set()
    for base in m['precolors'](A,U):
        cap=0
        for s,tail in product(base,range(32)):
            va,vy,ay,ax,yx=((tail>>i)&1 for i in range(5))
            if va==vy==ay or ay==ax==yx:
                continue
            cap|=1<<(s|(tail<<n))
        good_masks.add(cap)
    left,right=map(lift,(a_indices,y_indices))
    return all(c&l&r for c,l,r in product(good_masks,left,right))

if __name__=='__main__':
    pals=leaf_states()
    print('pals',len(pals),[x.bit_count()for x in pals],flush=True)
    for g in ('I?`FBqsF_', 'I?`cn@W]?', 'I?`cm`g]?', 'I?`cm_w]?', 'ICOfBaKF_', 'J?`DD`gFAs?'):
        A=graph(g)
        for a,y in combinations(range(len(A)),2):
            if a in A[y] and all(sorted(len(A[i])for i in A[j])==[3,3,3,4]for j in (a,y)):
                print(g,a,y,solve(g,a,y,pals),flush=True)
