from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
import runpy
from pathlib import Path
D=runpy.run_path(str(Path(__file__).with_name('ed151-linkscan.py')))
MS=runpy.run_path(str(Path(__file__).with_name('multistar.py')))
graph=MS['graph'];minimals=MS['minimals'];precolors=MS['precolors']
M8=['G?`F`w','G?bF`w','G?rF`w','G?q`qg','GCQb`o','GCR`r_','GCrb`o']
def encode(n,E):
 E=set(E);bits=''.join(str(int((i,j) in E)) for j in range(n) for i in range(j))
 bits+='0'*(-len(bits)%6)
 return chr(63+n)+''.join(chr(63+int(bits[i:i+6],2)) for i in range(0,len(bits),6))

@lru_cache(None)
def accept(h):
 out=set()
 mask=(1<<h)-1
 for code in M8:
  g=graph(code)
  for r,Y in enumerate(g):
   if len(Y)!=h:continue
   order=sorted(Y)+sorted(set(range(8))-Y-{r})
   for ff in precolors(g,order):
    local={x&mask for x in ff}
    p=0
    for j in range(1<<h):
     if any(not (x&j) for x in local):p|=1<<((1<<h)+j)
     if any(not ((~x)&(~j)&mask) for x in local):p|=1<<j
    out.add(p)
 base=minimals(out); out=set()
 for p in base:
  for perm in permutations(range(h)):
   q=0
   for i in range(1<<(h+1)):
    j=(i&(1<<h))|sum(((i>>a)&1)<<b for a,b in enumerate(perm))
    if (p>>i)&1:q|=1<<j
   out.add(q)
 return minimals(out)

@lru_cache(None)
def lift(n,x,Y):
 h=len(Y)
 sig=[0]*(1<<(h+1))
 for s in range(1<<n):
  t=(((s>>x)&1)<<h)|sum(((s>>y)&1)<<j for j,y in enumerate(Y))
  sig[t]|=1<<s
 return [sum(sig[t] for t in range(len(sig)) if p>>t&1) for p in accept(h)]

@lru_cache(None)
def edgeset_masks(n,E):
 allv=(1<<(1<<n))-1
 v0=[sum(1<<s for s in range(1<<n) if not (s>>x)&1) for x in range(n)]
 v1=[allv^p for p in v0]
 return [(allv^(v0[x]&v0[y]),allv^(v1[x]&v1[y])) for x,y in E]

def universal(g,L,E):
 n=len(g); L=set(L)
 E=tuple((x,y) for x,y in E if x not in L and y not in L)
 edge_masks=edgeset_masks(n,E)
 families=[lift(n,x,tuple(sorted(g[x]))) for x in sorted(L)]
 leafcaps=[(1<<(1<<n))-1]
 for family in families:
  leafcaps=minimals(a&b for a,b in product(leafcaps,family))
  if not leafcaps[0]:return False
 def walk(h,p):
  if h==len(edge_masks):
   return all(p&m for m in leafcaps)
  A,B=edge_masks[h]
  return walk(h+1,p&A) and walk(h+1,p&B)
 return walk(0,(1<<(1<<n))-1)

def required_high(code,max_trials=4):
 g=graph(code);n=len(g)
 _,E=D['decode'](code)
 base=sum(1<<i for i in range(n) if len(g[i])>=5)
 poss=[i for i in range(n) if len(g[i])<=4]
 forbidden=[]
 for k in range(1,min(max_trials,len(poss))+1):
  for L in combinations(poss,k):
   if any(g[i]&set(L) for i in L):continue
   mask=sum(1<<i for i in L)
   if any((m&mask)==m for m in forbidden):continue
   if universal(g,L,E):
    forbidden.append(mask)
 for r in range(len(poss)+1):
  if any(all(m&sum(1<<i for i in S) for m in forbidden) for S in combinations(poss,r)):
   return base.bit_count()+r,len(forbidden),[tuple(i for i in poss if (m>>i)&1) for m in forbidden]

