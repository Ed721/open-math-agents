import ctypes as C,itertools as It,random,sys,time
from pathlib import Path
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
seed=int(sys.argv[1]);seconds=int(sys.argv[2]) if len(sys.argv)>2 else 120
rng=random.Random(seed)
m=17;a=4;k=14;n=m*a
lib=C.CDLL('./iset.so')
sep=lib.separate;sep.argtypes=[C.c_int,C.c_int,C.POINTER(C.c_ubyte),C.c_uint,C.c_int,C.POINTER(C.c_int)]
cands=[(1,4),(1,7),(1,5),(1,3,5),(1,4,6),(1,4,7)]
def layer():
 b=rng.choice(cands);t=rng.randint(1,16);return tuple(sorted({t*s%m for s in b}|{-t*s%m for s in b}))
S=[layer() for i in range(a)]
pool=IDPool()
def edge(x,y):
 i,s=divmod(x,m);j,t=divmod(y,m)
 if i==j:return int((t-s)%m in S[i])*-1
 if i>j:return edge(y,x)
 return pool.id((i,j,(t-s)%m))
E=[[edge(i,j) for j in range(n)] for i in range(n)]
F=set()
for x,y,z in It.combinations(range(n),3):
 e=(E[x][y],E[x][z],E[y][z])
 if 0 not in e:F.add(tuple(sorted({-u for u in e if u>0})))
with Solver(name='cadical195',bootstrap_with=F) as sol:
 for j in range(1,a):sol.add_clause([E[0][j*m]])
 for i in range(a):
  cross=[p for p in E[i*m] if p>0];d=len(S[i])
  for card in [CardEnc.atleast(lits=cross,bound=(11 if i==0 else 9)-d,vpool=pool,encoding=EncType.seqcounter),CardEnc.atmost(lits=cross,bound=13-d,vpool=pool,encoding=EncType.seqcounter)]:
   sol.append_formula(card.clauses)
 for i,j in It.combinations(range(a),2):sol.add_clause([E[i*m][j*m+t] for t in range(m)])
 allcross=[pool.id((i,j,t)) for i,j in It.combinations(range(a),2) for t in range(m)]
 minimum=(42-sum(map(len,S))+1)//2
 sol.append_formula(CardEnc.atleast(lits=allcross,bound=minimum,vpool=pool,encoding=EncType.seqcounter).clauses)
 start=time.monotonic();rounds=0;cuts=set();result='time';buf=(C.c_ubyte*(n*n))();W=(C.c_int*(k*80))()
 while time.monotonic()-start<seconds:
  # A conflict budget avoids getting stuck in a single search configuration.
  sol.conf_budget(20000)
  solved=sol.solve_limited()
  if solved is None:continue
  if not solved:result='unsat';break
  M=set(v for v in sol.get_model() if v>0)
  for i in range(n):
   for j in range(n):buf[i*n+j]=int(E[i][j]==-1 or E[i][j] in M)
  nw=sep(n,k,buf,rng.randrange(2**32),80,W);rounds+=1
  if nw==0:
   Path(f'witness-{seed}.matrix').write_text('\n'.join(''.join(str(buf[i*n+j]) for j in range(n)) for i in range(n))+'\n')
   result='WITNESS';break
  for row in range(nw):
   vs=list(W[k*row:k*(row+1)])
   clause=tuple(sorted({E[i][j] for i,j in It.combinations(vs,2) if E[i][j]>0}))
   if clause not in cuts:cuts.add(clause);sol.add_clause(list(clause))
 print(seed,result,rounds,len(cuts),S,flush=True)
