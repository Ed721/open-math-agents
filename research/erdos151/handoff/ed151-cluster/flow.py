from itertools import combinations
from pysat.formula import IDPool,CNF
from pysat.solvers import Solver
from pathlib import Path
import sys
m,n=map(int,sys.argv[1:3]);root=tuple(map(int,sys.argv[4:6])) if len(sys.argv)>5 else (0,0);mode=sys.argv[3] if len(sys.argv)>3 else 'free'
p=IDPool();cnf=CNF()
def clause(*xs):cnf.append(list(xs))
def v(*x):return p.id(x)
def pair(i,j):return (min(i,j),max(i,j))
def inner(side,i,j,color):return v('inner',side,*pair(i,j),color)
def cross(i,j):return v('cross',i,j)
def edge(i,j):return v('edge',*pair(i,j))
for i,j in combinations(range(m+n),2):
 if (i<m)==(j<m):
  a=int(i>=m);x,y=(i,j) if not a else (i-m,j-m)
  red,blue=(inner(a,x,y,c) for c in (0,1))
  clause(-red,-blue);clause(-red,edge(i,j));clause(-blue,edge(i,j));clause(-edge(i,j),red,blue)
  if mode=='hub':clause(-inner(a,x,y,1 if x==0 else 0))
  if mode=='matching' and (x,y) not in [(0,1),(2,3),(4,5),(6,7)]:clause(-inner(a,x,y,0))
  if mode=='cycle':
   # labels 0..4 carry a good K5 red cycle
   c=int((x-y)%5 not in (1,4));clause(-inner(a,x,y,1-c))
 else:
  clause(-edge(i,j),cross(i,j-m));clause(edge(i,j),-cross(i,j-m))
for Q in combinations(range(m+n),4):clause(*[-edge(i,j) for i,j in combinations(Q,2)])
for a,k in enumerate((m,n)):
 for T in combinations(range(k),3):
  for c in (0,1):clause(*[-inner(a,i,j,c) for i,j in combinations(T,2)])
rows=[(i,j,c) for i in range(m) for j in range(n) for c in (0,1)]
def atmostone(row):
 for x,y in combinations(row,2):clause(-x,-y)
for s in range(2):
 incoming={x:[] for x in rows};outgoing={x:[] for x in rows}
 for x in rows:
  i,j,c=x
  for y in [(k,j,1-c) for k in range(m) if k!=i]+[(i,l,1-c) for l in range(n) if l!=j]:
   k,l,_=y;arc=v('unit',s,x,y)
   clause(-arc,cross(i,j));clause(-arc,cross(k,l))
   clause(-arc,inner(0,i,k,c) if i!=k else inner(1,j,l,c))
   incoming[y].append(arc);outgoing[x].append(arc)
 for x in rows:
  fi,fo=incoming[x],outgoing[x];atmostone(fi);atmostone(fo)
  if x==(*root,s):
   clause(*fo)
   for e in fi:clause(-e)
  elif x==(*root,1-s):
   clause(*fi)
   for e in fo:clause(-e)
  else:
   for e in fi:clause(-e,*fo)
   for e in fo:clause(-e,*fi)
path=f'flow-{m}-{n}-{mode}-{root[0]}-{root[1]}'
cnf.to_file(path+'.cnf')
with Solver(name='cadical195',bootstrap_with=cnf) as sol:
 sol.conf_budget(300000);ans=sol.solve_limited()
 print(m,n,mode,p.top,len(cnf.clauses),ans,flush=True)
 if ans:
  pos={i for i in sol.get_model() if i>0}
  for a,k in enumerate((m,n)):
   print([(i,j,c) for i,j in combinations(range(k),2) for c in (0,1) if inner(a,i,j,c) in pos],flush=True)
  print([(i,j) for i in range(m) for j in range(n) if cross(i,j) in pos],flush=True)
