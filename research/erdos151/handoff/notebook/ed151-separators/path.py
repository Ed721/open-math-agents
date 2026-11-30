from scan import U,L
from bisect import bisect_left
def table(t,nmax):
 result=[0]
 for n in range(1,nmax+1):
  lo=max(result[-1],min(13,bisect_left(U,n)))
  if n>t+1:lo=max(lo,max(result[a]+result[n-t-a] for a in range(1,n-t)))
  result.append(lo)
 return result
if __name__=='__main__':
 for t in range(19,26):
  nmax=t+2*(U[t-1]+1)
  f=table(t,nmax)
  bad=[(n,k) for n,k in enumerate(f) if n>=67 and L[k]<n]
  print(t,bad[:20],len(bad))
