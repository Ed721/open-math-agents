from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
import sys
from pathlib import Path
from runpy import run_path
scan=run_path('/tmp/ed151-linkscan.py')
def marked(g):
 return scan['obstruction'](len(g), [(i,j) for i,ns in enumerate(g) for j in ns if i<j]) is not None
def link(c,types):
 # v=0, C=1..c, X is the final P3, numbered left,middle,right.
 g=[set() for _ in range(c+4)]
 def edge(i,j):
  g[i].add(j);g[j].add(i)
 edge(c+1,c+2);edge(c+2,c+3)
 for j,p in enumerate(types,1):
  edge(0,j)
  for i in range(3):
   if 1<<i&p: edge(j,c+i+1)
 return g
def score(g,v):
 C=g[v];X=set(range(len(g)))-{v}-C
 P={x:len(g[x]&C) for x in X}
 K=[x for x in X if P[x]==0]
 W=sum(F(p,1+p) for p in P.values() if p)
 # Optional unique vertices. An ambient edge on two of these is forbidden if
 # they have a common neighbor in the core link: adding it would form K4.
 value=999
 for s in range(len(K)+1):
  for S in combinations(K,s):
   alpha=sum(s>=j for j in [1,3,6,9])
   for mask in range(1<<s):
    I=[u for i,u in enumerate(S) if mask>>i&1]
    if len(I)>alpha and all(g[x]&g[y] for x,y in combinations(I,2)):alpha=len(I)
   value=min(value,W+F(len(K)-s,2)+alpha)
 return value
if __name__=='__main__':
 for c in range(4,9):
  best=999;count=0;bestT=[]
  for T in combinations_with_replacement((1,2,4,5),c):
   g=link(c,T)
   if min(map(len,g))<2 or max(map(len,g))>c:continue
   v=score(g,0)
   if v>best:continue
   if marked(g):
    count+=1
    if v<best:bestT=[];best=v
    bestT.append(T)
  print(c,best,bestT[:5],flush=True)
