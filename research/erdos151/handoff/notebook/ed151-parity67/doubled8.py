"""Test triangle-free eight-regular circulant quotients with doubled pairs."""
from itertools import combinations
from math import gcd
from random import Random
from pysat.card import CardEnc
from pysat.formula import IDPool
from pysat.solvers import Solver

N=33
V=range(N)
ALL=(1<<N)-1
def bits(mask):
    while mask:
        low=mask&-mask
        yield low.bit_length()-1
        mask-=low

def run(distances):
    rng=Random(1532)
    adj=[sum(1<<j for j in V if min((i-j)%N,(j-i)%N) in distances) for i in V]
    if any(adj[0]&adj[i] for i in bits(adj[0])):
        return None
    pool=IDPool()
    nv=[pool.id(('vertex',i)) for i in V]
    ev={(i,j):pool.id(('pair',i,j)) for i,j in combinations(V,2) if adj[i]>>j&1}
    def plain_independent(todo,goal,selected=0):
        if not goal:return selected
        while todo.bit_count()>=goal:
            i=(todo&-todo).bit_length()-1
            todo&=todo-1
            out=plain_independent(todo&~adj[i],goal-1,selected|1<<i)
            if out:return out
        return 0
    alpha=next(s for s in range(33,0,-1) if plain_independent(ALL,s))
    upper=min(20, (13-alpha)*33//alpha)
    if upper<7:
        print(distances,'density/translation',alpha,upper,flush=True)
        return True
    gs=Solver(name='cadical195')
    gs.append_formula(CardEnc.atleast(nv,bound=7,vpool=pool).clauses)
    gs.add_clause([nv[0]]) # cyclic relabeling of a genuinely obstructing nonempty D
    for i in V:
        gs.append_formula(CardEnc.atmost([nv[j] for j in bits(adj[i])],bound=5,vpool=pool).clauses)
    gs.append_formula(CardEnc.atmost(nv,bound=upper,vpool=pool).clauses)
    for (i,j),e in ev.items():
        gs.add_clause([-e,nv[i]])
        gs.add_clause([-e,nv[j]])
        gs.add_clause([e,-nv[i],-nv[j]])

    twice=[]
    for edge,e in ev.items():
        copy=pool.id(('copy',edge))
        gs.add_clause([copy,-e])
        gs.add_clause([-copy,e])
        twice.extend((copy,e))
    gs.append_formula(CardEnc.atleast(twice+[-v for v in nv],58,vpool=pool).clauses)

    def insert(comps,i):
        merged=1<<i
        left=[]
        for c in comps:
            p=c&adj[i]
            if p&p-1:
                return None
            if p:
                merged|=c
            else:
                left.append(c)
        return left+[merged]

    def greedy(D,trials):
        sequence=list(V)
        for _ in range(trials):
            rng.shuffle(sequence)
            comp=[]
            picked=[]
            used=0
            for i in sequence:
                if (D>>i&1) and (adj[i]&D&used):
                    continue
                update=insert(comp,i)
                if update is None:
                    continue
                picked.append(i)
                used|=1<<i
                comp=update
                if len(picked)==14:
                    yield tuple(sorted(picked))
                    break

    def forest(todo,goal,D,comps,used):
        if not goal:
            return used
        while todo.bit_count()>=goal:
            i=(todo&-todo).bit_length()-1
            todo &= todo-1
            new_comps=insert(comps,i)
            if new_comps is not None:
                rest=todo&~(adj[i]&D) if D>>i&1 else todo
                out=forest(rest,goal-1,D,new_comps,used|(1<<i))
                if out:
                    return out
        return 0

    def weighted(todo,goal,D,selected=0):
        if goal<=0:return selected
        while todo.bit_count()+(D&todo).bit_count()>=goal:
            i=(todo&-todo).bit_length()-1
            todo &= todo-1
            out=weighted(todo&~adj[i],goal-1-((D>>i)&1),D,selected|1<<i)
            if out:return out
        return 0

    cuts=set()
    def forbid(S):
        cut=tuple(ev[i,j] for i,j in combinations(S,2) if (i,j) in ev)
        if cut not in cuts:
            cuts.add(cut)
            gs.add_clause(cut)
    for S in greedy(0,240):
        forbid(S)
    steps=0
    while gs.solve():
        model=set(gs.get_model())
        D=sum(1<<i for i in V if nv[i] in model)
        heavy_independent=weighted(ALL,14,D)
        if heavy_independent:
            subset=list(bits(heavy_independent&D))[:14-heavy_independent.bit_count()]
            gs.add_clause([-nv[i] for i in subset])
            steps+=1
            continue
        selections=list(greedy(D,30))
        if not selections:
            exact=forest(ALL,14,D,[],0)
            if not exact:
                print('SURVIVOR',distances,tuple(bits(D)),steps,flush=True)
                return False
            selections=[tuple(bits(exact))]
        for S in selections:
            forbid(S)
        steps+=1
    print(distances,'excluded',steps,len(cuts),flush=True)
    return True

if __name__=='__main__':
    tried,live=0,0
    units=[a for a in V if gcd(a,N)==1]
    for distances in combinations(range(1,17),4):
        def mult(a):
            return tuple(sorted(min(a*d%N,(-a*d)%N) for d in distances))
        if distances!=min(mult(a) for a in units):continue
        ans=run(distances)
        if ans is not None:
            tried+=1
            live+=not ans
    print('tried',tried,'unexcluded',live)
    assert (tried,live)==(23,0)
