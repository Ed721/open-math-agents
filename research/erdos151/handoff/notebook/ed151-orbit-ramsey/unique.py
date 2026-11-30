from pysat.solvers import Solver
from itertools import combinations
from time import monotonic
from pathlib import Path
import sys
for n,k in [(6,2),(9,3),(14,4),(18,5),(23,6)]:
 E={e:i+1 for i,e in enumerate(combinations(range(n),2))}
 with Solver(name='cadical195') as s:
  for i,j in combinations(range(3),2):s.add_clause([E[i,j]])
  for T in combinations(range(n),3):
   if T!=(0,1,2):s.add_clause([-E[p] for p in combinations(T,2)])
  for I in combinations(range(n),k+1):s.add_clause([E[p] for p in combinations(I,2)])
  if n>=9:s.add_clause([E[0,3]])
  s.conf_budget(200000)
  b=s.solve_limited()
  print(n,k,b,flush=True)
  if b:
   M=set(p for p in s.get_model() if p>0)
   Path(f'unique-{n}.matrix').write_text('\n'.join(''.join(str(int(i!=j and E[tuple(sorted((i,j)))] in M)) for j in range(n)) for i in range(n))+'\n')
