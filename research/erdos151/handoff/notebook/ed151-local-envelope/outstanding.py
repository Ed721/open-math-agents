from collections import Counter
from pathlib import Path
d=Path(__file__).resolve().parent
f=list(map(int,(d/'betterflow.txt').read_text().split()))
targets={83:16,111:20}
counts=Counter()
with (d/'cases.dat').open('w') as out:
 for line in (d/'improved.dat').open():
  q,*D,code=line.split();q=int(q);D=list(map(int,D))
  for n,k in targets.items():
   if all(r+f[max(n-c,0)]<k for r,c in enumerate(D,1) if c<1000):
    counts[n,q]+=1
    print(n,code,*D,file=out)
print(counts)
