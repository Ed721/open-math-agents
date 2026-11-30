from itertools import combinations, permutations, product
from pathlib import Path
from runpy import run_path
from functools import lru_cache
m=run_path(str(Path(__file__).with_name('multistar.py')))
graph=m['graph']
minimals=m['minimals']
M8=['G?`F`w','G?bF`w','G?rF`w','G?q`qg','GCQb`o','GCR`r_','GCrb`o']
def accepted(k,l,locals):
    ret=0
    for a,b,va,central in product(range(2),range(2),range(2),range(1<<(k+l))):
        if a==b==va:
            continue
        if any(((central>>i)&1)==((locals>>i)&1)==(a if i<k else b) for i in range(k+l)):
            continue
        index=central|(a<<(k+l))|(b<<(k+l+1))|(va<<(k+l+2))
        ret|=1<<index
    return ret
@lru_cache(None)
def palettes(k,l):
    preset=[accepted(k,l,s) for s in range(1<<(k+l))]
    out=set()
    for g in M8:
        A=graph(g)
        for v,a in permutations(range(8),2):
            if a not in A[v] or len(A[v])!=k+1 or len(A[a])!=l+1:
                continue
            for U,Z in product(permutations(A[v]-{a}),permutations(A[a]-{v})):
                order=(*U,*Z,*sorted(set(range(8))-{v,a,*U,*Z}))
                for sols in m['precolors'](A,order):
                    cap=0
                    for s in {s&((1<<(k+l))-1) for s in sols}:
                        cap |=preset[s]
                    out.add(cap)
    return minimals(out)
@lru_cache(None)
def projected(k,l):
    width=k+l
    mask=(1<<width)-1
    def eliminate_own(p):
        return sum(1<<j for j in range(1<<(width+1)) if any(
            p>>((j&mask)|(own<<width)|((j&~mask)<<2))&1 for own in range(4)))
    return minimals(map(eliminate_own,palettes(k,l)))
def solve(g,h,perm,x=8,y=8,known=(0,1,2,3)):
    A,B=map(graph,(g,h))
    U=tuple(sorted(set(range(len(A)))-({x}|A[x])))
    Z=tuple(sorted(set(range(len(B)))-({y}|B[y])))
    Y=tuple(sorted(A[x]))
    W=tuple(sorted(B[y]))
    U += tuple(Y[j] for j in range(4) if j not in known)
    Z += tuple(W[perm[j]] for j in range(4) if j not in known)
    def link_choices(G,R):
        return tuple(set(tuple(sols) for sols in m['precolors'](G,R)))
    central=[]
    for c,d in product(link_choices(A,U),link_choices(B,Z)):
        cap=sum(1<<(x|(y<<len(U))|(va<<(len(U)+len(Z))))
                for x,y,va in product(c,d,range(2))
                if all(((x>>U.index(Y[j]))&1)!=va or ((y>>Z.index(W[perm[j]]))&1)!=va
                       for j in range(4) if j not in known))
        central.append(cap)
    local=[]
    signatures=[]
    for j in known:
        u=Y[j]
        w=W[perm[j]]
        ids=tuple(U.index(i) for i in sorted(A[u]-{x}))+tuple(Z.index(i)+len(U) for i in sorted(B[w]-{y}))+(len(U)+len(Z),)
        p=projected(len(A[u])-1,len(B[w])-1)
        sig=[0]*(1<<len(ids))
        for full in range(1<<(len(U)+len(Z)+1)):
            t=sum(((full>>k)&1)<<i for i,k in enumerate(ids))
            sig[t]|=1<<full
        signatures.append(ids)
        local.append([sum(sig[t] for t in range(len(sig)) if pat>>t&1)for pat in p])
    if len(local)<=3:
        states={(1<<(1<<(len(U)+len(Z)+1)))-1}
        for fam in local:
            states={a&b for a,b in product(states,fam)}
        if 0 in states:
            return False
        return all(cap&state for cap,state in product(central,states))
    for cap in central:
        if not cap:
            return False
        for choices in product(*local):
            both=cap
            for choice in choices:
                both &= choice
            if not both:
                return False
    return True
