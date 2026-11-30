from fractions import Fraction
from pathlib import Path
from sys import argv
d=Path(__file__).parent
data=Path('/tmp/ed151-d12-allprofilegraphs-newstar.dat')
fname=d/'partial-profiles.dat'
p=Fraction(1)
for t in range(1,13):p=(1+t*(t-1)*p)/(1+t*t)
bounds=[0,2,5,8,13,17,22,27,35,39,46,52,60,66,73,81,91,99,105,110,121,130,136,150,159,162,0,180,193,198,209,218,229,238,252,260,271,280,293,304,316,326,339,347,363,370,384,390,410]
def close(M):
 M=M[:]
 for k in range(1,len(M)):
  M[k]=max([M[k],M[k-1]+1]+[M[j]+M[k-j]+j for j in range(1,k//2+1)])
 return M
M=close(bounds)
thresh=[1,3,6,9,14,18,23,28,36,41,50,59,68,77,87,98]
raw={tuple(map(int,line.split()))[1:] for line in fname.open()}
worst=[]
for r in sorted(raw,key=lambda r:-sum(r)):
 if not any(all(x>=y for x,y in zip(old,r)) for old in worst):worst.append(r)
def calc(N,K):
 # In the branch H(N)>=K an order-m witness of independence only i is impossible
 # whenever that witness can be glued with itself and known witnesses to reach N at budget K-1.
 cap=[]
 for i in range(K):
  lo,hi=0,N
  while lo<hi:
   m=(lo+hi+1)//2
   B=M[:K];B[i]=max(B[i],m)
   if close(B)[-1]>=N:hi=m-1
   else:lo=m
  cap.append(lo)
 cap[0]=0
 f=[0]
 for m in range(1,N+1):
  h=max(sum(m>=t for t in thresh),sum(m>c for c in cap))
  col=max(h,15 if m>=81 else 14 if m>=74 else 0,-(-m*p.numerator//p.denominator))
  bad=min(max(j+1+f[max(0,m-D)] for j,D in enumerate(r) if D<1000) for r in worst)
  # Independent written no-good-coloring arguments work at every sufficiently large order by induced monotonicity of beta: if an uncolorable core survives at large n may apply H14 star directly; the supplied H14 proof applies to any n>=67 in its nongood branch.
  if m>=67:bad=max(bad,14)
  if m<=66:bad=max(bad,h if h<=13 else 13)
  if m in (75,76):bad=max(bad,15)
  f.append(max(f[-1],min(bad,col)))
 return f,bad
tables={}
for N in range(67,168):
 k=next(i for i,n in enumerate(M) if n>=N)
 for K in range(15,k+1):
  f,b=calc(N,K)
  if b<K and N not in (75,76):tables[N,K]=f
print('gaps',list(tables),flush=True)
if len(argv)>1:
 tuned={}
 for line in (d/'improved.dat').open():
  ratings,code=line.rstrip().rsplit(' ',1);tuned[code]=ratings
 with (d/'conditional.inputs').open('w') as out:
  for line in data.open():
   ratings,code=line.rstrip().rsplit(' ',1)
   q,*D=map(int,tuned.get(code,ratings).split())
   for (N,K),f in tables.items():
    if all(r+f[max(0,N-v)]<K for r,v in enumerate(D,1) if v<1000):print(N,K,q,*D,code,file=out)
