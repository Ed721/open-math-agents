"""Arc rules varying with the color of a vertex of the exterior."""
from rooted_templates import decode
from itertools import combinations, permutations
from subprocess import run
from pathlib import Path
import sys

def formula(code,group_edges):
 n,E=decode(code)
 r=max(max(e) for e in group_edges)+1
 edges=sorted(E); group=range(r)
 edge_id={e:i+1 for i,e in enumerate(edges)}
 def edge(a,b):return edge_id.get(tuple(sorted((a,b))))
 ids=dict(edge_id)
 def var(key):
  if key not in ids:ids[key]=len(ids)+1
  return ids[key]
 clauses=[]; triples=[set(q) for q in combinations(range(n),3) if all(e in E for e in combinations(q,2))]
 for t in triples:
  flags=[edge(a,b) for a,b in combinations(t,2)];clauses.extend([flags,[-f for f in flags]])
 for g in group:
  arcs=[]
  for a,b in edges:
   blue=edge(a,b);f=var((g,a,b));rev=var((g,b,a))
   clauses.extend([[blue,-f],[blue,-rev],[-blue,f,rev],[-f,-rev]])
   arcs.extend([(a,b,f),(b,a,rev)])
  for (t,u,f),(w,v,h) in combinations(arcs,2):
   uv=edge(u,v)
   if uv is None:continue
   if any(tri<={t,u,w,v} for tri in triples):continue
   clauses.append([-f,-h,uv])
 for g,j in group_edges:
  for h in range(n):
   N=[v for v in range(n) if edge(h,v)]
   for a,b in permutations(N,2):clauses.append([-var((g,a,h)),-var((j,b,h))])
 return ids,clauses

def solve(code,group_edges):
 ids,C=formula(code,group_edges)
 cnf=f'p cnf {len(ids)} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C)
 res=run([sys.argv[1],'-q'],input=cnf,text=True,capture_output=True)
 assert res.returncode in [10,20]
 return res.returncode==10

if __name__=='__main__':
 for code in Path(sys.argv[2]).read_text().splitlines():
  edges=[(0,1)] if sys.argv[3]=='2' else [(i,(i+1)%5) for i in range(5)]
  print(code,int(solve(code,edges)),flush=True)
