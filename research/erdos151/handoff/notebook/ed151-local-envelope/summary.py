from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parent
f=list(map(int,(root/'flow.txt').read_text().split()))
targets={67:14,74:15,75:15,76:15,82:16,83:16,111:20,112:20,137:23,167:27}
counts=Counter()
for name in ['candidates','improved']:
 for line in (root/(name+'.dat')).open():
  q,*D,code=line.split();q=int(q);D=list(map(int,D))
  for n,k in targets.items():
   if all(r+f[max(n-c,0)]<k for r,c in enumerate(D,1) if c<1000):
    counts[name,n]+=1
    if name=='improved' and n in (76,83,112):print(n,q,code)
for n in targets:print(n,counts['candidates',n],counts['improved',n])
