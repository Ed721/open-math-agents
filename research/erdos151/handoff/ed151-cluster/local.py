from itertools import combinations,product,permutations
from pysat.solvers import Solver
from pysat.formula import IDPool
from pathlib import Path
from collections import Counter
import sys
def read(code):
 n=ord(code[0])-63;p=0;E=set()
 for j in range(n):
  for i in range(j):
   if (ord(code[1+p//6])-63)&(32>>(p%6)):E.add((i,j))
   p+=1
 return n,E
def col(n,E):
 autos=[p for p in permutations(range(n)) if {tuple(sorted((p[i],p[j]))) for i,j in E}==E]
 edges=sorted(E);seen=set()
 for bits in product(range(2),repeat=len(E)):
  red={e for e,x in zip(edges,bits) if x}
  if frozenset(red) in seen:continue
  if any(all(e in red for e in combinations(t,2)) or all(e in E-red for e in combinations(t,2)) for t in combinations(range(n),3)):continue
  for p in autos:
   seen.add(frozenset(tuple(sorted((p[i],p[j]))) for i,j in red))
  yield red
def bad(A,B,allcases=False):
 m,U,R=A;n,V,S=B
 usable=[mask for mask in range(1<<n) if not any(all(e in V for e in combinations(t,2)) and all(mask>>i&1 for i in t) for t in combinations(range(n),3))]
 ind={mask for mask in usable if not any(mask>>i&mask>>j&1 for i,j in V)}
 v=lambda i,j:1+i*n+j
 ct=0
 with Solver(name='cadical195') as sat:
  for i in range(m):
   for j,k in V:
    z=1 if (j,k) in S else -1
    # force not both z, only when both cross edges present
    pass
  # CEGAR over cross adjacencies. A valid edge coloring on any current host
  # forbids every host on which that same coloring still works.
  for i in range(m):
   for t in combinations(range(n),3):
    if all(e in V for e in combinations(t,2)):sat.add_clause([-v(i,j) for j in t])
  for j in range(n):
   for t in combinations(range(m),3):
    if all(e in U for e in combinations(t,2)):sat.add_clause([-v(i,j) for i in t])
  for i,k in U:
   for j,l in V:sat.add_clause([-v(i,j),-v(i,l),-v(k,j),-v(k,l)])
  clauses=[]
  for i in range(m):
   for j,k in V:clauses.append((v(i,j),v(i,k),-1 if (j,k) in S else 1))
  for j in range(n):
   for i,k in U:clauses.append((v(i,j),v(k,j),-1 if (i,k) in R else 1))
  # Positive witnesses for pairwise red/blue completion failures.
  pairs={tuple(sorted((a,b))) for a,b,z in clauses}
  gate={e:1+m*n+x for x,e in enumerate(sorted(pairs))}
  for (a,b),g in gate.items():
   sat.add_clause([-g,a]);sat.add_clause([-g,b]);sat.add_clause([-a,-b,g])
  sat.set_phases(list(range(1,m*n+1)))
  while sat.solve():
   present=set(sat.get_model());ct+=1
   with Solver(name='cadical195') as color:
    for a,b,z in clauses:
     if a in present and b in present:color.add_clause([z*a,z*b])
    if not color.solve():return ct,tuple(vv for vv in range(1,m*n+1) if vv in present)
    colors={i for i in color.get_model() if i>0}
    sat.add_clause([gate[tuple(sorted((a,b)))] for a,b,z in clauses if (a not in colors if z==1 else a in colors) and (b not in colors if z==1 else b in colors)])
  return ct,None
if __name__=='__main__':
 n=int(sys.argv[1]);typ=[]
 for code in Path(f'graphs-{n}.g6').read_text().split():
  _,E=read(code)
  choices=list(col(n,E))
  # Fixed red/blue graph expanded by fake missing edge: maximal order templates suffice
  typ.append((code,E,choices))
 print('types',[(a,len(c)) for a,b,c in typ],flush=True)
 print('total',sum(len(c) for a,b,c in typ),flush=True)
 for code,E,choices in typ:
  for i,R in enumerate(choices):
   for code2,F,cs in typ:
    if code2<code:continue
    for j,S in enumerate(cs):
     if code==code2 and j<i:continue
     cnt,w=bad((n,E,R),(n,F,S))
     print(code,i,code2,j,cnt,w,flush=True)
