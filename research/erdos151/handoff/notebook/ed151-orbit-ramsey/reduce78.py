from itertools import combinations
from pathlib import Path
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
import random,ctypes as C,time,sys
rng=random.Random(13835);lib=C.CDLL('./iset.so')
sep=lib.separate;sep.argtypes=[C.c_int,C.c_int,C.POINTER(C.c_ubyte),C.c_uint,C.c_int,C.POINTER(C.c_int)]
A=Path('furini78.matrix').read_text().splitlines();n=len(A);V=range(n);k=13;target=67
N=[{j for j in V if A[i][j]=='1'} for i in V]
pair=lambda i,j:tuple(sorted((i,j)))
pool=IDPool();om=[pool.id(('omit',i)) for i in V];slack=[pool.id(('slack',i)) for i in V]
chord={(i,j):pool.id(('edge',i,j)) for i,j in combinations(V,2) if j not in N[i]}
master=Solver(name='cadical195')
def atleast(s,lits,t,pool,extra=[]):
 for c in CardEnc.atleast(lits=lits,bound=t,vpool=pool,encoding=EncType.seqcounter).clauses:s.add_clause(c+extra)
master.append_formula(CardEnc.equals(lits=om,bound=n-target,vpool=pool,encoding=EncType.seqcounter).clauses)
master.add_clause([om[0]])
for i in V:
 vals=[om[j] for j in N[i]]
 atleast(master,vals,len(N[i])-k,pool,[om[i]])
 atleast(master,vals,len(N[i])-k+1,pool,[-slack[i]])
for (i,j),c in chord.items():
 for u in [-om[i],-om[j],slack[i],slack[j],*(om[z] for z in N[i]&N[j])]:master.add_clause([-c,u])
def getbad(kept,Cs,trials):
 mat=(C.c_ubyte*(target**2))()
 for h,i in enumerate(kept):
  for l,j in enumerate(kept):mat[h*target+l]=int(j in N[i] or pair(i,j) in Cs)
 out=(C.c_int*(14*trials))()
 count=sep(target,14,mat,rng.randrange(2**32),trials,out)
 return [tuple(sorted(kept[out[14*t+h]] for h in range(14))) for t in range(count)]
def exact(kept,allow):
 p=IDPool();var={e:p.id(e) for e in allow};keptset=set(kept)
 with Solver(name='cadical195') as sat:
  for i in kept:
   opts=[v for e,v in var.items() if i in e]
   degree=len(N[i]&keptset)
   if opts and len(opts)>k-degree:
    sat.append_formula(CardEnc.atmost(lits=opts,bound=k-degree,vpool=p,encoding=EncType.seqcounter).clauses)
  for vs in combinations(kept,3):
   pairs=list(combinations(vs,2))
   if all(e in var or e[1] in N[e[0]] for e in pairs):sat.add_clause([-var[e] for e in pairs if e in var])
  for it in range(1000):
   if not sat.solve():return False
   model=set(sat.get_model());chosen={e for e,v in var.items() if v in model}
   isets=getbad(kept,chosen,120)
   if not isets:
    Path('reduced78-witness.matrix').write_text('\n'.join(''.join('1' if j in N[i] or pair(i,j) in chosen else '0' for j in kept) for i in kept)+'\n')
    return True
   for S in set(isets):sat.add_clause([var[e] for e in combinations(S,2) if e in var])
  return None
seen=set();start=time.monotonic();step=0;fixed=0
timecap=int(sys.argv[1]) if len(sys.argv)>1 else 1800
while time.monotonic()-start<timecap:
 master.conf_budget(40000)
 val=master.solve_limited()
 if val is None:continue
 if not val:print('UNSAT',step,len(seen),flush=True);break
 model=set(master.get_model());kept=[i for i in V if om[i] not in model]
 K=set(kept);D=set(V)-K;deg=[len(N[i]&K) for i in V]
 allow={e for e in chord if e[0] in K and e[1] in K and max(deg[e[0]],deg[e[1]])<k and not N[e[0]]&N[e[1]]&K}
 bad=getbad(kept,allow,128)
 if not bad:
  fixed+=1;found=exact(kept,allow);print('fixed',sorted(D),len(allow),found,flush=True)
  if found:break
  master.add_clause([-om[i] for i in D])
 for S in set(bad):
  if S not in seen:
   seen.add(S);master.add_clause([om[i] for i in S]+[chord[e] for e in combinations(S,2)])
 step+=1
 if step%20==0:print('step',step,'cuts',len(seen),'fixed',fixed,'seconds',round(time.monotonic()-start),flush=True)
else:print('time',step,len(seen),fixed,flush=True)
