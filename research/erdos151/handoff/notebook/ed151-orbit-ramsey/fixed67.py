import ctypes as C
from itertools import combinations
from pathlib import Path
import random, sys, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

seed,seconds=map(int,sys.argv[1:])
rng=random.Random(seed)
m=11; layers=6; n=67; root=66
lib=C.CDLL('./iset.so')
sep=lib.separate
sep.argtypes=[C.c_int,C.c_int,C.POINTER(C.c_ubyte),C.c_uint,C.c_int,C.POINTER(C.c_int)]
S=[set()]
choices=[{1,3},{1,4},{1,5},{1,2},{1}]
valid=[]
for ds in choices:
 d=ds|{-t%m for t in ds}
 if not any((a+b)%m in d for a in d for b in d):valid.append(d)
for i in range(1,layers):
 b=rng.choice(valid if seed%3==0 else [v for v in valid if len(v)==4])
 t=rng.randrange(1,m);S.append({a*t%m for a in b})
pool=IDPool()
def edge(x,y):
 if x==root or y==root:return -int(min(x,y)<m)
 i,s=divmod(x,m);j,t=divmod(y,m)
 if i==j:return -int((t-s)%m in S[i])
 if i>j:return edge(y,x)
 return pool.id((i,j,(t-s)%m))
E=[[edge(i,j) for j in range(n)] for i in range(n)]
F=set()
for x,y,z in combinations(range(n),3):
 e=(E[x][y],E[x][z],E[y][z])
 if 0 not in e:F.add(tuple(sorted({-u for u in e if u>0})))
def card(solver,vs,lo,hi):
 if lo>0:solver.append_formula(CardEnc.atleast(lits=vs,bound=lo,vpool=pool,encoding=EncType.seqcounter).clauses)
 if hi<len(vs):solver.append_formula(CardEnc.atmost(lits=vs,bound=hi,vpool=pool,encoding=EncType.seqcounter).clauses)
with Solver(name='cadical195',bootstrap_with=F) as sol:
 for i in range(1,layers):sol.add_clause([E[0][i*m]])
 for i in range(layers):
  vs=[x for x in E[i*m] if x>0];fixed=len(S[i])+(i==0)
  card(sol,vs,(11 if seed%4<2 else 9)-fixed,13-fixed)
 def run():
  start=time.monotonic();cuts=set();buf=(C.c_ubyte*(n*n))();out=(C.c_int*(14*80))();rounds=0
  while time.monotonic()-start<seconds:
   sol.conf_budget(8000);r=sol.solve_limited()
   if r is None:continue
   if not r:return 'unsat',rounds,len(cuts)
   model={v for v in sol.get_model() if v>0}
   for i in range(n):
    for j in range(n):buf[i*n+j]=int(E[i][j]==-1 or E[i][j] in model)
   nw=sep(n,14,buf,rng.randrange(2**32),80,out)
   if not nw:
    Path(f'fixed67-{seed}.matrix').write_text('\n'.join(''.join(str(buf[i*n+j]) for j in range(n)) for i in range(n))+'\n')
    return 'WITNESS',rounds,len(cuts)
   for r in range(nw):
    row=list(out[14*r:14*(r+1)])
    clause=tuple(sorted({E[i][j] for i,j in combinations(row,2) if E[i][j]>0}))
    if clause not in cuts:cuts.add(clause);sol.add_clause(list(clause))
   rounds+=1
  return 'time',rounds,len(cuts)
 print(seed,run(),S,flush=True)
