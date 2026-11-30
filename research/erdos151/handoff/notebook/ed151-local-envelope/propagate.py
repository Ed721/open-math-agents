from pathlib import Path
p=Path('/tmp/ed151-local-envelope')
s=(p/'conditional.py').read_text()
s=s.replace('def calc(N,K):', '''
allrows={tuple(map(int,l.split())) for l in fname.open()}
worstcap={}
for d0 in range(9,13):
 caprows=set(tuple(v-r*(12-d0) if v<1000 else 1000 for r,v in enumerate(row[1:],1)) for row in allrows if row[0]<=d0)
 new=[]
 for row in sorted(caprows,key=lambda x:-sum(x)):
  if not any(all(x>=y for x,y in zip(old,row)) for old in new):new.append(row)
 worstcap[d0]=new
sf=[Fraction(1)]
for t in range(1,13):sf.append((1+t*(t-1)*sf[-1])/(1+t*t))
def calc(N,K):''')
s=s.replace(' f=[0]\n',' f=[0];prevbad=0; first=[1000]*55\n')
s=s.replace('  f.append(max(f[-1],min(bad,col)))','''  bad=max(bad,prevbad)
  while bad<40:
   # At this trial threshold a smaller order m has no free set of size trial
   # only when its induced maximum degree is at most trial-1.
   trial=bad+1
   if trial<=9:bad=trial;continue
   D=min(12,trial-1)
   if min(max(j+1+f[max(0,m-cost)] for j,cost in enumerate(r) if cost<1000) for r in worstcap[D])<trial:break
   bad=trial
  for i in range(2,min(bad,50)+1):first[i]=min(first[i],m)
  # Minimal induced obstruction wholly active. Among its proper m-subsets,
  # choose one with weighted mean no greater than the sampling expectation.
  if m*sf[8]>bad-1:prevbad=bad
  else:prevbad=max([prevbad]+[i for i in range(2,bad+1) if m*sf[8]>i-1])
  f.append(max(f[-1],min(bad,col)))''')
s=s.replace("for N in range(67,168):","for N in [74,77,82,83,84,85,86,92,93,94,100,101,106,107,111,112,113,114,122,123,137,167]:")
s=s.replace('return f,bad','return f,bad')
s=s.replace("conditional.inputs","propagate.inputs")
(p/'propagated.py').write_text(s)
