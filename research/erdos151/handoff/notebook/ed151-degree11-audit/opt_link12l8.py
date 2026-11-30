from pathlib import Path
from fractions import Fraction

data=[tuple(map(int,l.split())) for l in Path('/tmp/ed151-degree11-audit/link_occupancy12l8.dat').read_text().splitlines()]

def profiles(bmax):
 for q,z,w in data:
  for a in range(min(bmax,12-q)+1):
   for b in range(min(bmax-a,12-q-a)+1):
    for s0 in range(2):
     P=17**a * 9**b
     denom=8+(P+8*s0)*z
     yield (denom, w*(P+8*s0), z*(16*a*P//17+8*b*P//9), 8*s0*z)

def test(target,bmax,a,t,c):
 # Horizontal nonbare x, bare y, vertical z.
 norm = 1 + 12*a + bmax * max(0,2*t-a) + c
 return min((8+a*w+t*wb+c*wv)/denom/norm for denom,w,wb,wv in profiles(bmax))

if __name__=='__main__':
 from sys import argv
 for bmax in map(int,argv[1:]):
  P=list(profiles(bmax))
  best=(0,)
  for h in range(1,151,3):
   a=h/300
   for scale in [.5,.7,.85,1]:
    t=a*scale
    for cscale in [0,.5,1]:
     c=a*cscale
     norm=1+12*a+bmax*max(0,2*t-a)+c
     high=best[0]*norm
     low=2
     for d,w,wb,wv in P:
      val=(8+a*w+t*wb+c*wv)/d
      if val<low:
       low=val
       if low<high:break
     cand=low/norm
     if cand>best[0]:best=(cand,a,t,c)
  print(bmax,best,flush=True)
