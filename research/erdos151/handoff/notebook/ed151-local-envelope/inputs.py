from pathlib import Path
p=Path(__file__).resolve().parent
t={67:14,74:15,75:15,76:15,82:16,83:16,111:20}
f=list(map(int,(p/'betterflow.txt').read_text().split()))
with (p/'protected.inputs').open('w') as out:
 for line in (p/'improved.dat').open():
  q,*D,c=line.split();D=list(map(int,D))
  for n,k in t.items():
   if all(r+f[max(n-v,0)]<k for r,v in enumerate(D,1) if v<1000):
    print(n,k,line,end='',file=out)
