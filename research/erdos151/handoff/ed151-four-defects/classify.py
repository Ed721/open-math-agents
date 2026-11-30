from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
from pysat.solvers import Solver
import sys
r=int(sys.argv[1])
def masks(tris):
 return tuple(sorted(sum(1<<i for i,t in enumerate(tris) if x in t) for x in set().union(*tris)))
@lru_cache(maxsize=None)
def canon(key,l):
 return min(tuple(sorted(sum(1<<p[i] for i in range(l) if x>>i&1) for x in key)) for p in permutations(range(l)))
def expand(key,l):
 return [frozenset(j for j,x in enumerate(key) if x>>i&1) for i in range(l)]
keys={(1,1,1)}
for l in range(1,r):
 nxt=set()
 for key in keys:
  tris=expand(key,l);n=len(key)
  for q in range(4):
   for left in combinations(range(n),q):
    tri=frozenset(left+tuple(range(n,n+3-q)))
    if tri not in tris:nxt.add(canon(masks(tris+[tri]),l+1))
 keys=nxt
 print('triangle systems',l+1,len(keys),flush=True)
def e(i,j):return tuple(sorted((i,j)))
def check(tris,sides):
 n=len(sides);pairs=list(combinations(range(n),2));var={k:i+1 for i,k in enumerate(pairs)}
 edges={e(i,j) for T in tris for i,j in combinations(T,2)}
 sets=[set()]
 blocks=set()
 def rec(rest,centers):
  if not rest:
   blocks.add(frozenset(var[x] for x in combinations(sorted(centers),2)))
   return
  T=rest[0]
  for i,j in permutations(T,2):
   if i in centers or any(e(i,k) in edges for k in centers):continue
   rec([t for t in rest if not {i,j}<=t],centers|{i})
 rec(tris,set())
 if frozenset() in blocks:return
 with Solver(name='cadical195') as s:
  for ij in edges:s.add_clause([var[ij]])
  for T in combinations(range(n),3):
   if len({sides[i] for i in T})==1 and set(T) not in tris:s.add_clause([-var[ij] for ij in combinations(T,2)])
  for Q in combinations(range(n),4):s.add_clause([-var[ij] for ij in combinations(Q,2)])
  for b in blocks:s.add_clause(list(b))
  if s.solve():
   pos={i for i in s.get_model() if i>0}
   return sorted(k for k,v in var.items() if v in pos)
count=Counter();wrote=0
for key in sorted(keys):
 tris=expand(key,r)
 for rest in product(range(2),repeat=r-1):
  colors=(0,)+rest
  side=[{colors[i] for i in range(r) if x>>i&1} for x in key]
  if any(len(v)!=1 for v in side):continue
  side=[v.pop() for v in side];res=check(tris,side)
  typ=tuple(sorted(Counter(colors).values()))
  count[(typ,bool(res))]+=1
  if res:
   with open(f'exceptions-{r}.dat','a') as f:print(key,colors,res,file=f)
   wrote+=1
print(count, 'bad',wrote,flush=True)
