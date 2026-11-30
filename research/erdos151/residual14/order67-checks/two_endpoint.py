from itertools import permutations
from functools import lru_cache
from mixed_star import D
decode = D['decode']
from pathlib import Path

@lru_cache(None)
def projected(code,removed):
 n,E=decode(code)
 shared=[v for v in range(n) if tuple(sorted((v,removed))) in E]
 rest=[v for v in range(n) if v!=removed and v not in shared]
 order=shared+rest;h=len(shared)
 edges=[(order.index(x),order.index(y)) for x,y in E if removed not in (x,y)]
 m=len(edges);dim=1<<m;univ=(1<<dim)-1
 # For each spoke assignment, keep bitset of all compatible edge-colorings.
 red=[]
 for i in range(m):
  step=1<<i
  red.append((univ//((1<<step)+1))<<step)
 results=[0]*(1<<h)
 for mask in range(1<<(n-1)):
  ok=univ
  for i,(x,y) in enumerate(edges):
   b=(mask>>x)&1
   if b==((mask>>y)&1):ok &= (univ^red[i]) if b else red[i]
  results[mask%len(results)]|=ok
 # Obtain the possible sets of feasible shared masks over all precolorings.
 types={0:univ}
 for i,choices in enumerate(results):
  nxt={}
  for sig,colors in types.items():
   if a:=colors&choices:nxt[sig|(1<<i)]=a
   if a:=colors&(univ^choices):nxt[sig]=a
  types=nxt
 # keep only inclusion-minimal signatures: worst adversarial precolorings.
 mins=[s for s in sorted(types,key=int.bit_count) if not any(t!=s and (s&t)==t for t in types)]
 return h,tuple(mins)

@lru_cache(None)
def conflict(h,sig):
 full=(1<<h)-1
 # q conflicts with all patterns p iff BOTH colors occur jointly for each p
 return sum(1<<q for q in range(1<<h) if all((p&q)!=0 and (p|q)!=full for p in range(1<<h) if (sig>>p)&1))
@lru_cache(None)
def symm(h,masks):
 out=set()
 for perm in permutations(range(h)):
  ren=[sum((1<<perm[i]) for i in range(h) if (p>>i)&1) for p in range(1<<h)]
  for sig in masks:out.add(sum(1<<ren[i] for i in range(1<<h) if (sig>>i)&1))
 return sorted(out)

def edge_compatible(a,b):
 h,A=a;g,B=b
 if h!=g:return False
 for p in A:
  q=conflict(h,p)
  if any(x&~q==0 for x in symm(h,B)):return True
 return False

