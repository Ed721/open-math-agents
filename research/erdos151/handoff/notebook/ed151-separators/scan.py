import sys
from functools import lru_cache
from itertools import accumulate
from bisect import bisect_left
U=[0,2,5,8,13,17,22,27,35,41,49,58,67,76,86,97]
L=[0,2,5,8,13,17,22,27,35,39,46,52,60,66,73,81,91,94,105,110,121,130,133,150]
for j in range(len(U),200):U.append(U[-1]+j+1)
for j in range(1,200):
 if j==len(L):L.append(0)
 L[j]=max([L[j]]+[L[a]+L[j-a]+min(a,j-a) for a in range(1,j)])
def scan(t):
 s=t+1
 # Balanced groups with >=M(s-1)+1 vertices each allow Ramsey gluing.
 # If all individual pieces < that number, greedily combine until reaching it.
 # More simply m>=3*(U[s-1]+1) and largest <=ceil(m/2).
 cap=3*(U[s-1]+1)
 bad=[]
 for m in range(1,cap):
  n=m+s
  if n<67:continue
  k=bisect_left(L,n)-1
  if k<13:continue
  # n>M(k) requires k>=13. Worst potential is largest k with lower bound <n.
  mx=(m+1)//2
  best=[0]*(k+1)
  for x in range(1,k+1):
   best[x]=max(best[x-j]+min(mx,U[j]) for j in range(1,x+1))
  if best[k]>=m:bad.append((n,k,m,best[k]))
 return bad
if __name__=='__main__':
 for t in map(int,sys.argv[1:]):
  bad=scan(t);print(t,len(bad),bad[:45])
