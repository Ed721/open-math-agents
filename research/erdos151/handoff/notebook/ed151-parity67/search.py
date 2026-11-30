"""Search involutive triangle-free hosts with two fixed 33-vertex layers."""
from argparse import ArgumentParser
import ctypes as C
from itertools import combinations
from pathlib import Path
import random
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

def layer(gap):
    kept=[i for i in range(35) if i not in (0,gap)]
    distances={1,7,11,16}
    return [[int(min((x-y)%35,(y-x)%35) in distances) for y in kept] for x in kept]

def run(gap, seconds, min_degree, verticals, seed, sep):
    A=layer(gap)
    n=33
    N=2*n+1
    root=N-1
    rng=random.Random(seed)
    assert all(not(A[i][j] and A[j][k] and A[k][i]) for i,j,k in combinations(range(n),3))
    va=IDPool()
    apex=[va.id(('apex',i)) for i in range(n)]
    vertical=[-u for u in apex] if verticals else [va.id(('vertical',i)) for i in range(n)]
    B=[{} for _ in range(n)]
    for i,j in combinations(range(n),2):
        if not A[i][j] or not verticals:
            B[i][j]=B[j][i]=va.id(('cross',i,j))
    gs=Solver(name='cadical195')
    gs.append_formula(CardEnc.equals(apex,6,vpool=va,encoding=EncType.seqcounter).clauses)
    for i in range(n):
        if not verticals:
            gs.add_clause([-apex[i],-vertical[i]])
        for j in range(i+1,n):
            q=B[i].get(j)
            if A[i][j]:
                gs.add_clause([-apex[i],-apex[j]])
                if q:
                    gs.add_clause([-q,-vertical[i]])
                    gs.add_clause([-q,-vertical[j]])
            if q:
                gs.add_clause([-apex[i],-apex[j],-q])
        for u,v in combinations(B[i],2):
            if A[u][v]:
                gs.add_clause([-B[i][u],-B[i][v]])
        row=list(B[i].values()) if verticals else [apex[i],vertical[i],*B[i].values()]
        depth=sum(A[i])+verticals
        hi=13-depth
        lo=max(0,min_degree-depth)
        gs.append_formula(CardEnc.atmost(row,hi,vpool=va,encoding=EncType.seqcounter).clauses)
        if lo:
            gs.append_formula(CardEnc.atleast(row,lo,vpool=va,encoding=EncType.seqcounter).clauses)
    def edge(i,j):
        if i==j:return False
        if j==root:return apex[i%n]
        if i==root:return edge(j,i)
        a,b=i%n,j%n
        if i//n==j//n:return bool(A[a][b])
        if a==b:return vertical[a]
        return B[a].get(b,False)
    Q=[[edge(i,j) for j in range(N)] for i in range(N)]
    flat=[e for row in Q for e in row]
    trials=96
    res=(C.c_int*(14*trials))()
    mat=(C.c_ubyte*(N*N))()
    unique=set()
    step=0
    begin=time.monotonic()
    best=N
    def save(out):
        Path(out).write_text('\n'.join(''.join(str(mat[i*N+j]) for j in range(N))
                                       for i in range(N))+'\n')
    while time.monotonic()-begin<seconds:
        gs.conf_budget(35000)
        ok=gs.solve_limited()
        if ok is None:
            continue
        if not ok:
            print(gap,min_degree,verticals,'UNSAT',step,len(unique),round(time.monotonic()-begin),flush=True)
            return False
        solset=set(gs.get_model())
        for i,e in enumerate(flat):
            mat[i]=int(e is True or type(e) is int and e in solset)
        if step%5==0:
            for bound in range(14,min(best,20)):
                if not sep(N,bound,mat,rng.randrange(2**32),1,res):
                    best=bound
                    save(f'candidate-{gap}-{min_degree}-{int(verticals)}-alpha{bound-1}.matrix')
                    print(gap,'candidate exact upper',bound-1,'round',step,flush=True)
                    break
        count=sep(N,14,mat,rng.randrange(2**32),trials,res)
        if count==0:
            out=Path(f'witness-{gap}-{min_degree}-{int(verticals)}.matrix')
            save(out)
            print(gap,min_degree,verticals,'WITNESS',out,flush=True)
            return True
        for t in range(count):
            S=res[14*t:14*(t+1)]
            for T in (S,[(v+n)%(2*n) if v<root else v for v in S]):
                cut=tuple(sorted({Q[u][v] for u,v in combinations(T,2) if type(Q[u][v]) is int}))
                if cut not in unique:
                    unique.add(cut)
                    gs.add_clause(cut)
        step+=1
    print(gap,min_degree,verticals,'TIME',step,len(unique),round(time.monotonic()-begin),flush=True)
    return False

if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('gaps',nargs='+',type=int)
    p.add_argument('--seconds',type=int,default=20)
    p.add_argument('--minimum-degree',type=int,default=11)
    p.add_argument('--flex-verticals',action='store_true')
    p.add_argument('--separator',default='/tmp/ed151-orbit-ramsey/iset.so')
    args=p.parse_args()
    sep=C.CDLL(args.separator).separate
    sep.argtypes=[C.c_int,C.c_int,C.POINTER(C.c_ubyte),C.c_uint,C.c_int,C.POINTER(C.c_int)]
    for gap in args.gaps:
        if run(gap,args.seconds,args.minimum_degree,not args.flex_verticals,gap,sep):
            break
