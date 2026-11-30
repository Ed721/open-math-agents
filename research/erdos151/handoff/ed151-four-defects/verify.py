"""Verify guarded representative choices for every colored system of r triangles."""
from collections import Counter
from itertools import combinations, permutations, product
from functools import lru_cache
from pathlib import Path
from pysat.solvers import Solver
import sys

def support(key,r):
    return tuple(frozenset(j for j,bits in enumerate(key) if bits>>i&1) for i in range(r))

def systems(r):
    keys={(1,1,1)}
    for l in range(1,r):
        perm_maps=[[sum(1<<perm[i] for i in range(l+1) if x>>i&1) for x in range(1<<(l+1))] for perm in permutations(range(l+1))]
        nxt=set(); known=set()
        for key in keys:
            n=len(key);tri=support(key,l)
            for q in range(4):
                for shared in combinations(range(n),q):
                    if frozenset(shared) in tri:continue
                    updated=tuple(sorted([x|((1<<l) if j in shared else 0) for j,x in enumerate(key)]+[1<<l]*(3-q)))
                    if updated in known:continue
                    orbit={tuple(sorted(table[x] for x in updated)) for table in perm_maps}
                    known.update(orbit);nxt.add(min(orbit))
        keys=nxt
    return sorted(keys)

def edge(i,j):
    return (i,j) if i<j else (j,i)

def verify(tri,sides):
    n=len(sides);pairs=list(combinations(range(n),2));var={p:j+1 for j,p in enumerate(pairs)}
    aux=len(pairs);failure_var={};steps=0
    old={edge(i,j) for t in tri for i,j in combinations(t,2)}
    with Solver(name='cadical195') as host:
        for p in old:host.add_clause([var[p]])
        for t in combinations(range(n),3):
            if sides[t[0]]==sides[t[1]]==sides[t[2]] and frozenset(t) not in tri:
                host.add_clause([-var[p] for p in combinations(t,2)])
        for q in combinations(range(n),4):host.add_clause([-var[p] for p in combinations(q,2)])
        @lru_cache(None)
        def tests(i,x,j,y):
            # The red edge i-j needs a guard only when it is present and unmarked.
            if x==j or y==i:return ()
            ij=var[edge(i,j)]
            if sides[i]==sides[j]:
                region={i,j,x,y}
                if any(t<=region for t in tri):return ()
                return ((ij,),)
            a,b=var[edge(i,y)],var[edge(j,x)]
            return ((ij,a,-b),(ij,b,-a))
        # Bias towards sparse hosts. This also makes small independent-center
        # certificates useful early.
        host.set_phases([-v for v in var.values()])
        while host.solve():
            model=set(host.get_model());steps+=1
            def find(rest,marks,blue):
                if not rest:return marks
                for i,j in permutations(sorted(rest[0]),2):
                    if i in marks:continue
                    if any(all(lit in model for lit in term) for a,b in marks.items() for term in tests(a,b,i,j)):continue
                    newblue=blue|{edge(i,j)}
                    if any(all(p in newblue for p in combinations(sorted(t),2)) for t in tri):continue
                    result=find(tuple(t for t in rest if not {i,j}<=t),marks|{i:j},newblue)
                    if result is not None:return result
                return None
            mark=find(tri,{},set())
            if mark is None:return False,steps,[p for p in pairs if var[p] in model]
            failures=set()
            for (i,x),(j,y) in combinations(mark.items(),2):
                for term in tests(i,x,j,y):
                    if len(term)==1:failures.add(term[0]);continue
                    if term not in failure_var:
                        aux+=1;failure_var[term]=aux
                        for lit in term:host.add_clause([-aux,lit])
                    failures.add(failure_var[term])
            host.add_clause(sorted(failures))
        return True,steps,None

def run(r):
    keys=systems(r);stats=Counter();limit=0
    for k,key in enumerate(keys):
        tri=support(key,r)
        for bits in range(1<<(r-1)):
            side=[]
            for mask in key:
                if mask&bits and mask&~bits:break
                side.append(bool(mask&bits))
            else:
                ans,num,w=verify(tri,side)
                stats[ans]+=1;stats['host_models']+=num;limit=max(limit,num)
                if not ans:
                    print('counterexample support',key,bits,w,flush=True)
                    if '--first' in sys.argv:return
        if (k+1)%100==0:print('systems',k+1,'of',len(keys),dict(stats),flush=True)
    print('complete',r,len(keys),dict(stats),'largest model count',limit,flush=True)
if __name__=='__main__':run(int(sys.argv[1]))
