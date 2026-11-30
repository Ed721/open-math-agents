"""Exclude triangle-free ten-regular circulant quotients even with doubled pairs."""
from itertools import combinations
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
    gs=Solver(name='cadical195')
    gs.add_clause([nv[0]]) # cyclic relabeling of a genuinely obstructing nonempty D
    for i in V:
        gs.append_formula(CardEnc.atmost([nv[j] for j in bits(adj[i])],bound=3,vpool=pool).clauses)
    gs.append_formula(CardEnc.atmost(nv,bound=9,vpool=pool).clauses)
    for (i,j),e in ev.items():
        gs.add_clause([-e,nv[i]])
        gs.add_clause([-e,nv[j]])
        gs.add_clause([e,-nv[i],-nv[j]])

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

    def independent(todo,goal,selected=0):
        if not goal:return selected
        while todo.bit_count()>=goal:
            i=(todo&-todo).bit_length()-1
            todo &= todo-1
            out=independent(todo&~adj[i],goal-1,selected|1<<i)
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
        independent_seven=independent(D,7)
        if independent_seven:
            gs.add_clause([-nv[i] for i in bits(independent_seven)])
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
    for distances in combinations(range(1,17),5):
        ans=run(distances)
        if ans is not None:
            tried+=1
            live+=not ans
    print('tried',tried,'unexcluded',live)
    assert (tried,live)==(50,0)
