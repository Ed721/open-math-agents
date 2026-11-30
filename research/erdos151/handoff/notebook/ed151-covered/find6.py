from itertools import combinations
n=6
pairs=list(combinations(range(n),2))
for bits in range(1<<len(pairs)):
 e={p for i,p in enumerate(pairs) if bits>>i&1}
 T=[set(S) for S in combinations(range(n),3) if set(combinations(S,2))<=e]
 B={s for s in e if not any(set(s)<=t for t in T)}
 if not T or any(set(combinations(S,2))<=e for S in combinations(range(n),4)): continue
 def best(b,t):
  sets=[set(S) for i in range(n+1) for S in combinations(range(n),i) if not any(set(v)<=set(S) for v in b) and not any(v<=set(S) for v in t)]
  k=max(map(len,sets)); return k,[s for s in sets if len(s)==k]
 a, ia=best(e,[]); b,ib=best(B,T); c,ic=best(B,[])
 if a==b<c:
  print(e,'bare',B,'alpha',a,ia,'beta',b,ib,'aB',c,ic)
  break
