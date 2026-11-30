from itertools import combinations
def decode(s):
 n=ord(s[0])-63
 E=set()
 pairs=[(i,j) for j in range(n) for i in range(j)]
 for p,(i,j) in enumerate(pairs):
  if (ord(s[1+p//6])-63)&(32>>(p%6)): E.add((i,j))
 return n,E
def data(n,E):
 N=[set() for _ in range(n)]
 for u,v in E:N[u].add(v);N[v].add(u)
 B=sorted((u,v) for u,v in E if not N[u]&N[v])
 T=[set(S) for S in combinations(range(n),3) if set(combinations(S,2))<=E]
 def sets(e,t):
  for k in reversed(range(n+1)):
   s=[I for I in combinations(range(n),k) if all(p not in e for p in combinations(I,2)) and not any(q<=set(I) for q in t)]
   if s:return k,s
 a,IA=sets(E,[]);b,IB=sets(B,T);c,IC=sets(B,[])
 return a,b,c,IA,IB,IC,B,T
if __name__=='__main__':
 import sys
 for s in sys.argv[1:]:
  n,E=decode(s); a,b,c,IA,IB,IC,B,T=data(n,E)
  print(s,'E',sorted(E),'B',B,'T',T,'α,β,αB',a,b,c,'A',IA)
