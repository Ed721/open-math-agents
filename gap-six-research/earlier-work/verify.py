from array import array
from math import isqrt,log
N=2000006
spf=array('I',range(N+1))
for p in range(2,isqrt(N)+1):
 if spf[p]==p:
  for n in range(p*p,N+1,p):
   if spf[n]==n: spf[n]=p
omega=bytearray(N+1)
for n in range(2,N+1): omega[n]=1+omega[n//spf[n]]
for x in [10000,100000,1000000]:
 y=2*x+6
 ans=[0]*8
 for n in range(x+7,y+1):
  q=spf[n]
  u=q**12>y
  h=q**9>y**2
  w=int(u and not h)+2*int(h and omega[n]%2==0)
  j=int(h and omega[n]==3)
  assert w-int(u)==int(h)*(-1 if omega[n]%2 else 1)
  assert not (w and j)
  assert not ((w or j) and spf[n]==n)
  isp=spf[n-6]==n-6
  for i,val in enumerate((w,j)):
   ans[2*i]+=val*isp
   ans[2*i+1]+=val
  ans[4]+=int(h and omega[n]==4 and isp)
  if j and isp:
   s=n
   while s>1:
    r=spf[s]
    s//=r
   ans[5]+=int(r**15>=y**8)
   ans[6]+=int(q**10>y**3)
   ans[7]+=1
 print(x, 'C4,large-edge,balanced,all-triples',*ans[4:],'W/J weighted and raw counts',ans[:4],flush=True)
