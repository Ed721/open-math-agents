"""Dihedral Cayley bases with an optional fixed apex under reflection pairing."""
from argparse import ArgumentParser
import ctypes as C
from itertools import combinations
from math import gcd
from pathlib import Path
from random import Random
from time import monotonic

from pysat.card import CardEnc
from pysat.formula import IDPool
from pysat.solvers import Solver

m=33
V=range(m)

def masks(values):
    return sum(1<<x for x in set(values))

def bits(mask):
    while mask:
        u=mask&-mask
        yield u.bit_length()-1
        mask-=u

def scan(S,seconds,sep,rng):
    A=[[int((j-i)%m in S) for j in V] for i in V]
    if any(A[i][j] for i,j in combinations(S,2)):
        return 'triangle'
    res=(C.c_int*(14*80))()
    small=(C.c_ubyte*(m*m))(*(v for row in A for v in row))
    if sep(m,14,small,rng.randrange(2**32),1,res):
        return 'layer'
    todo=Solver(name='cadical195')
    pool=IDPool()
    v=[pool.id(x) for x in V]
    degree=len(S)
    todo.append_formula(CardEnc.atleast(v,bound=max(0,10-degree),vpool=pool).clauses)
    todo.append_formula(CardEnc.atmost(v,bound=12-degree,vpool=pool).clauses)
    if degree<12:
        # For a possible empty T we would have degree<10 or disjoint layers.
        todo.add_clause([v[0]])
    for i,j in combinations(V,2):
        if A[i][j]:
            todo.add_clause([-v[i],-v[j]])
    block_matrix=(C.c_ubyte*(66*66))()
    apex_matrix=(C.c_ubyte*(67*67))()
    for i in range(66):
        for j in range(66):
            if i//m==j//m:
                block_matrix[i*66+j]=A[i%m][j%m]
    known=set()
    model_count=0
    start=monotonic()
    while monotonic()-start<seconds:
        todo.conf_budget(18000)
        answer=todo.solve_limited()
        if answer is None:
            continue
        if not answer:
            return 'UNSAT',model_count,len(known)
        positive={i for i in todo.get_model() if i>0}
        T={i for i in V if v[i] in positive}
        model_count+=1
        for i in V:
            for j in V:
                a=int((-(i+j))%m in T)
                block_matrix[i*66+j+m]=block_matrix[(j+m)*66+i]=a
        count=sep(66,14,block_matrix,rng.randrange(2**32),80,res)
        if count:
            for i in range(count):
                X=[x for x in res[14*i:14*(i+1)] if x<m]
                Y=[x-m for x in res[14*i:14*(i+1)] if x>=m]
                shape={(-(x+y))%m for x in X for y in Y}
                forms={masks((h+a)%m for a in shape) for h in V}
                forms|={masks((h-a)%m for a in shape) for h in V}
                for pat in forms-known:
                    todo.add_clause([v[j] for j in bits(pat)])
                known|=forms
            continue
        print('Base alpha <=13',tuple(sorted(S)),tuple(sorted(T)),flush=True)
        root_pool=IDPool()
        mark=[root_pool.id(i) for i in V]
        with Solver(name='cadical195') as attach:
            attach.append_formula(CardEnc.atmost(mark,bound=6,vpool=root_pool).clauses)
            for i in V:
                if block_matrix[i*66+i+m]:
                    attach.add_clause([-mark[i]])
            for i,j in combinations(V,2):
                if block_matrix[i*66+j] or block_matrix[i*66+j+m]:
                    attach.add_clause([-mark[i],-mark[j]])
            for i in range(66):
                for j in range(66):
                    apex_matrix[i*67+j]=block_matrix[i*66+j]
            while attach.solve():
                model=set(attach.get_model())
                for i in range(66):
                    apex_matrix[i*67+66]=apex_matrix[66*67+i]=int(mark[i%m] in model)
                count=sep(67,14,apex_matrix,rng.randrange(2**32),80,res)
                if not count:
                    Path('dihedral-witness67.matrix').write_text(
                        '\n'.join(''.join(str(apex_matrix[i*67+j]) for j in range(67))
                                  for i in range(67))+'\n')
                    return 'WITNESS',model_count,len(known)
                for i in range(count):
                    attach.add_clause(sorted({mark[x%m] for x in res[14*i:14*(i+1)] if x<66}))
        todo.add_clause([(-v[j] if j in T else v[j]) for j in V])
    return 'TIME',model_count,len(known)

if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--seconds',type=int,default=7)
    p.add_argument('--separator',default='/tmp/ed151-orbit-ramsey/iset.so')
    a=p.parse_args()
    sep=C.CDLL(a.separator).separate
    sep.argtypes=[C.c_int,C.c_int,C.POINTER(C.c_ubyte),C.c_uint,C.c_int,C.POINTER(C.c_int)]
    rng=Random(1023)
    units=[x for x in V if gcd(x,m)==1]
    totals={}
    for k in range(2,7):
        for R in combinations(range(1,17),k):
            images=[tuple(sorted(min(x*u%m,(-x*u)%m) for x in R)) for u in units]
            if R!=min(images):continue
            S={r%m for x in R for r in (x,-x)}
            ans=scan(S,a.seconds,sep,rng)
            lab=ans if type(ans) is str else ans[0]
            totals[lab]=1+totals.get(lab,0)
            if type(ans) is tuple:
                print(R,ans,flush=True)
            if lab=='WITNESS':
                raise SystemExit
    assert totals=={'triangle':1483,'layer':7,'UNSAT':58}
    print(totals,flush=True)
