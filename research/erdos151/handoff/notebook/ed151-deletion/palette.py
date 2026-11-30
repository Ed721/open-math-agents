from itertools import combinations,combinations_with_replacement
from pathlib import Path
from collections import Counter
import sys
def members(s):
 while s:
  v=(s&-s).bit_length()-1
  yield v
  s&=s-1
def data(code):
 d=ord(code[0])-63
 adj=[0]*d
 e=[]
 p=0
 for j in range(d):
  for i in range(j):
   if (ord(code[1+p//6])-63)&(32>>(p%6)):
    e.append((1<<i)|(1<<j));adj[i]|=1<<j;adj[j]|=1<<i
   p+=1
 tri=[(1<<a)|(1<<b)|(1<<c) for a,b,c in combinations(range(d),3) if (adj[a]>>b)&(adj[a]>>c)&(adj[b]>>c)&1]
 return d,adj,e,tri
def old(d,adj,edges,tri):
 full=(1<<d)-1
 if len(tri)<=3:return True
 for c in [0]+[1<<v for v in range(d)]+edges+tri:
  rest=full^c
  if all(c&t for t in tri):return True
  if any((rest&~(adj[v]|(1<<v)))==0 for v in members(rest)):return True
 choices=[]
 for v in range(d):
  targets=[t for t in tri if t>>v&1]
  if targets and any(all(e&t==e for t in targets) for e in edges if e>>v&1):
   choices.append(v)
 for mask in range(1<<len(choices)):
  centers=sum(1<<choices[j] for j in members(mask))
  if not any(e&centers==e for e in edges) and all(t&centers for t in tri):return True
 return False
def palette(d,adj,edges,tri):
 from pysat.solvers import Solver
 from pysat.formula import IDPool
 pool=IDPool();h=lambda e:pool.id(('root',e));r=lambda m,i:pool.id(('s',m,i))
 masks=[m for m in range(1<<d) if not any(t&m==t for t in tri)]
 independent={m for m in masks if not any(e&m==e for e in edges)}
 with Solver(name='cadical195') as s:
  for t in tri:
   row=[h(e) for e in edges if e&t==e];s.add_clause(row);s.add_clause([-x for x in row])
  if edges:s.add_clause([h(edges[0])])
  for m in masks:
   for e in edges:
    if e&m==e:
     i,j=members(e);row=[h(e),r(m,i),r(m,j)];s.add_clause(row);s.add_clause([-x for x in row])
  for m,n in combinations_with_replacement(masks,2):
   shared=m&n
   if shared not in independent:continue
   for i,j in combinations(members(shared),2):
    row=[r(m,i),r(n,i),-r(m,j),-r(n,j)]
    s.add_clause(row);s.add_clause([-x for x in row])
  s.conf_budget(200000)
  ans=s.solve_limited()
  return ans
if __name__=='__main__':
 out=Counter();count=0
 for line in sys.stdin:
  code=line.strip();args=data(code)
  if old(*args):out['covered']+=1;continue
  if '--list' in sys.argv:print(code,flush=True);continue
  res=palette(*args);out[str(res)]+=1
  if res!=True:print('remaining',code,res,flush=True)
 print('summary',dict(out),file=sys.stderr)
