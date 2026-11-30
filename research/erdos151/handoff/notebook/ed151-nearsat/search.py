import ctypes as C
import random,sys,time
from itertools import combinations
from pathlib import Path
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
seed,seconds=map(int,sys.argv[1:3])
rng=random.Random(seed);n=67
rows=Path(sys.argv[3]).read_text().split()
pairs=list(combinations(range(n),2))
old={(i,j) for i,j in pairs if rows[i][j]=='1'}
B=[{j for j in range(n) if rows[i][j]=='1'} for i in range(n)]
buf=(C.c_ubyte*(n*n))(*[int(c) for row in rows for c in row])
lib=C.CDLL('./batch.so');batch=lib.batch;batch.argtypes=[C.POINTER(C.c_ubyte),C.c_uint,C.c_int,C.POINTER(C.c_int)]
def violating(limit):
 out=(C.c_int*(14*limit))()
 count=batch(buf,rng.randrange(2**32),limit,out)
 return [tuple(sorted(out[i*14:i*14+14])) for i in range(count)]
initial=violating(20000)
hits={e:0 for e in pairs}
for S in initial:
 for e in combinations(S,2):hits[e]+=1
# An allowed new edge incurs deletion of a spoke at each old common neighbor.
frozen={e for e in old if rng.random()<[.28,.50,.70,.10][seed%4]}
def pair(i,j):return (i,j) if i<j else (j,i)
def cost(e):
 i,j=e;common=B[i]&B[j]
 if any(pair(i,w) in frozen and pair(j,w) in frozen for w in common):return 99
 return len(common)
eligible={e for e in pairs if e not in old and cost(e)<=2+int(seed%5==0)}
pool=IDPool()
var={e:pool.id(e) for e in pairs if e in old or e in eligible}
forced={var[e] for e in frozen};phases=[v if e in old else -v for e,v in var.items()]
start=time.monotonic();limit=seconds
with Solver(name=['cadical195','glucose42','maplesat'][seed%3]) as sol:
 for i,j,k in combinations(range(n),3):
  row=[var.get(e) for e in ((i,j),(i,k),(j,k))]
  if None not in row:sol.add_clause([-v for v in row if v not in forced])
 for v in forced:sol.add_clause([v])
 for i in range(n):
  deg=[v for e,v in var.items() if i in e and v not in forced]
  fix=sum(i in e for e in frozen)
  for method,count in [(CardEnc.atmost,13-fix),(CardEnc.atleast,max(0,[10,11,12][seed%3]-fix))]:
   sol.append_formula(method(deg,bound=count,vpool=pool,encoding=EncType.seqcounter).clauses)
 sol.set_phases(phases)
 cuts=set()
 def add(S):
  S=tuple(S)
  if S in cuts:return
  cuts.add(S)
  sol.add_clause([var[e] for e in combinations(S,2) if e in var])
 for S in initial:add(S)
 rounds=0;best=20000
 print('init',seed,len(var),len(frozen),len(cuts),flush=True)
 while time.monotonic()-start<limit:
  sol.conf_budget(2000)
  ans=sol.solve_limited()
  if ans is None:continue
  if not ans:print('UNSAT',seed,rounds,len(cuts),flush=True);break
  positive={x for x in sol.get_model() if x>0}
  for i,j in pairs:buf[i*n+j]=buf[j*n+i]=int(var.get((i,j)) in positive)
  sets=violating(800)
  if len(sets)<best:
   best=len(sets)
   print('step',seed,rounds,len(cuts),best,flush=True)
   if best<755:
    Path(f'new-{seed}-{best}.matrix').write_text('\n'.join(''.join(str(buf[i*n+j]) for j in range(n)) for i in range(n))+'\n')
  if not sets:print('WITNESS',seed,flush=True);break
  for S in sets:add(S)
  rounds+=1
 print('end',seed,rounds,len(cuts),flush=True)
