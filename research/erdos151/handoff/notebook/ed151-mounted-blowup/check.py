from fractions import Fraction
from math import ceil
from bisect import bisect_left
M=[0,2,5,8,13,17,22,27,35,39,46,52,60,66,73,81,91,99,105,110,
   121,130,136,150]
LIMIT=10000
for k in range(len(M),LIMIT+1):
    M.append(max(M[k-j]+M[j]+min(j,k-j)
                 for j in range(1,min(k//2,23)+1)))

rows=[]
for k in range(12,5000):
    s=bisect_left(M,k)-1
    lower=ceil((M[k]+1 + 21*max(0,s-Fraction(k,8)))/s)
    rows.append((lower,k,s,M[k]))
print(sorted(rows)[:30])
