from collections import Counter
from fractions import Fraction
from pathlib import Path
from argparse import ArgumentParser
def run(d=11):
 S=[tuple(map(int,l.split())) for l in Path(__file__).with_name('ed151-d12-allprofiles-newstar.dat').read_text().splitlines() if not l.startswith("8 ")]
 # A larger capped boundary is worse; missing options have value infinity.
 rows=sorted({r[1:] for r in S},key=lambda r:-sum(r));worst=[]
 for r in rows:
  if not any(all(x>=y for x,y in zip(old,r)) for old in worst):worst.append(r)
 print('distinct and worst',len(rows),len(worst))
 print(worst[:35])
 nmax=350;bound={0:0,1:2,2:5,3:8,4:13,5:17,6:22,7:27,8:35,9:39,10:46,11:52,12:60,13:66,14:73,15:81,16:91,17:99,18:105,19:110,20:121,21:130,22:136,23:150,24:159,25:162,27:180,28:193,29:198,30:209,31:218,32:229,33:238,34:252,35:260,36:271,37:280,38:293,39:304,40:316,41:326,42:339,43:347,44:363,45:370,46:384,47:390,48:410}
 M=[0]
 for k in range(1,201):
  M.append(max([bound.get(k,0),M[-1]+1]+[M[k-j]+M[j]+j for j in range(1,k//2+1)]))
 Hdown=lambda n:sum(n>=t for t in (1,3,6,9,14,18,23,28,36,41,50,59,68,77,87,97))
 Hup=lambda n:next(k for k,t in enumerate(M) if t>=n)
 p=Fraction(1)
 for t in range(1,d+1):p=(1+t*(t-1)*p)/(1+t*t)
 f=[0];fails=[]
 for n in range(1,nmax+1):
  col=max(15 if n>=81 else 14 if n>=74 else 0,Hdown(n),-(-n*p.numerator//p.denominator))
  noncol=min(max([0]+[j+1+f[n-c] for j,c in enumerate(r) if c<=n]+[j+1 for j,c in enumerate(r) if c<1000]) for r in worst)
  f.append(max(f[-1],min(col,noncol),max(Hdown(n) if n<=66 else 0,14 if n>=74 else 0)))
  # Strong induction on the first failing order. The residual always satisfies the
  # numeric bound f, even when numerical lower and upper bounds on H differ.
  target=Hup(n)
  if noncol<target and n>66 :fails.append((n,noncol,target))
 print('possible failures',fails)
 print('gluing gaps for linear ratio',[(k,M[k]) for k in range(23,46) if M[k]<63*k//10])
 return f
if __name__=='__main__':run(12)
