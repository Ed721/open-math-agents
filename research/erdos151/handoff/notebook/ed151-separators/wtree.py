from scan import U,L
from bisect import bisect_left
def calc(t,cap=480):
 s=t+1
 lo=[0]
 for n in range(1,cap+1):
  lower=max(lo[-1],min(13,bisect_left(U,n)))
  # permitted for ALL orders, by monotonicity and the comparison through H<=13.
  if n>s:
   m=n-s; half=(m+1)//2
   best=[0]+[10**9]*m
   for i in range(1,m+1):
    best[i]=min(best[i-j]+lo[j] for j in range(1,min(i,half)+1))
   lower=max(lower,best[m])
  lo.append(lower)
 return lo
if __name__=='__main__':
 import sys
 for t in map(int,sys.argv[1:]):
  lo=calc(t,350);bad=[(i,lo[i]) for i in range(67,351) if L[lo[i]]<i]
  print(t,len(bad),bad[:24],list(enumerate(lo[65:80],65)))
