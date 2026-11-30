from functools import cache
from itertools import combinations
from pathlib import Path
import json
from pairs import graph
from linkscan import color_masks

def minimal(family):
    out=[]
    for x in sorted(set(family),key=lambda x:(x.bit_count(),x)):
        if not any((x&y)==y for y in out):
            if not x:return (0,)
            out.append(x)
    return tuple(out)
def possible_per_precolor(data,lim):
    regions=[(lim,0)]
    for i,allowed in enumerate(data):
        if not allowed:continue
        afterward=[]
        for precolor,spokes in regions:
            yes=precolor&allowed
            no=precolor^yes
            if yes:afterward.append((yes,spokes|1<<i))
            if no:afterward.append((no,spokes))
        regions=afterward
    return minimal(p for _,p in regions)
def project(A, old, keep):
    edges=[(i,j) for i,j in combinations(old,2) if j in A[i]]
    lim,one=color_masks(len(edges))
    zero=[lim^v for v in one]
    possible=[0]*(1<<len(keep))
    for s in range(1<<len(old)):
        full=sum(((s>>j)&1)<<r for j,r in enumerate(old))
        good=lim
        for z,(i,j) in enumerate(edges):
            a,b=(full>>i)&1,(full>>j)&1
            if a==b:good&=zero[z] if a else one[z]
        projection=sum(((full>>r)&1)<<j for j,r in enumerate(keep))
        possible[projection]|=good
    return possible,lim
def fold_maps(B,links):
    A=[graph(c) for c in links]
    E={(i,u):tuple(sorted(A[i][u])) for i in range(len(A)) for u in range(len(A[i]))}
    @cache
    def local(i,r):
        old=sorted(set(range(len(A[i])))-{r})
        C=E[i,r]
        rcols,lim=project(A[i],old,C)
        d=len(C)
        size=1<<d
        accept=[]
        for c in (0,1):
            for u in range(size):
                possible=0
                for v in range(size):
                    if (not c and ((u|v)==(size-1))) or (c and not(u&v)):
                        possible|=rcols[v]
                accept.append(possible)
        return possible_per_precolor(accept,lim)
    @cache
    def move(mask,d,perm):
        out=0
        for new in range(1<<(d+1)):
            old=(new&(1<<d))|sum(((new>>v)&1)<<perm[v] for v in range(d))
            if (mask>>old)&1:out|=1<<new
        return out
    @cache
    def leaf_family(i,u,degree8_only):
        C=E[i,u]
        d=len(C)
        canonical=set()
        for other,p in B[i,u]:
            v,r=other
            if degree8_only and len(A[v])!=8:continue
            for loc in local(v,r):
                canonical.add(move(loc,d,p))
        if not canonical:
            return None
        basis=minimal(canonical)
        normalized=[sum(((s>>r)&1)<<j for j,r in enumerate((*C,u))) for s in range(1<<len(A[i]))]
        return minimal(sum(1<<s for s,t in enumerate(normalized) if (k>>t)&1) for k in basis)
    @cache
    def central_family(i,ls):
        old=sorted(set(range(len(A[i])))-set(ls))
        old_colors,lim=project(A[i],old,old)
        basis=possible_per_precolor(old_colors,lim)
        normalized=[sum(((s>>r)&1)<<j for j,r in enumerate(old)) for s in range(1<<len(A[i]))]
        return minimal(sum(1<<s for s,t in enumerate(normalized) if (k>>t)&1) for k in basis)
    return A,leaf_family,central_family
def main():
    data=json.loads(Path('triangle-matching9-pairs.json').read_text())
    codes=data['codes']
    D={tuple(x):[(tuple(y),tuple(p)) for y,p in row] for x,row in data['pairs']}
    A,leaf,central=fold_maps(D,codes)
    for i,L in enumerate(A):
        if len(L)!=9 or any((i,j) not in D for j in range(9)):continue
        edgecount=sum(map(len,L))//2
        if edgecount<14:continue
        local=[leaf(i,r,True) for r in range(len(L))]
        possible_nine={r for r in range(9) if any(len(A[y[0]])==9 for y,_ in D[i,r])}
        must_be_nine={r for r in range(9) if local[r] is None}
        pivots=([None] if not must_be_nine else [])+[r for r in possible_nine if must_be_nine<={r}]
        known=[r for r in range(len(L)) if local[r] is not None and 0 not in local[r]]
        candidates=sorted([ls for k in range(2,len(known)+1) for ls in combinations(known,k)
          if all(v not in L[u] for u,v in combinations(ls,2))],key=len,reverse=True)
        @cache
        def extends(ls):
            states=central(i,ls)
            for r in ls:
                states=minimal(x&y for x in states for y in local[r])
                if states==(0,):return False
            return True
        proof={}
        for p in pivots:
            for ls in candidates:
                if p not in ls and extends(ls):
                    proof[p]=ls
                    break
        if len(proof)==len(pivots):
            print('EXTEND',codes[i],edgecount,proof,flush=True)
        else:
            print('KEEP',codes[i],edgecount,'pivots',pivots,'reduction',proof,flush=True)
if __name__=='__main__':main()
