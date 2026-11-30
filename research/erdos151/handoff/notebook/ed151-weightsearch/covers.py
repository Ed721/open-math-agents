import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
unit=1000000;rng=np.random.default_rng(1917)
for path in sorted(Path('.').glob('*.matrix')):
 rows=path.read_text().split();n=len(rows)
 data=np.fromfile(str(path)+'.bin',dtype=np.uint8).reshape(-1,16)
 A=np.unpackbits(data,axis=1,bitorder='little')[:,:n];sizes=A.sum(axis=1);maxsize=sizes.max()
 indices=np.flatnonzero(sizes==maxsize);certs={};lost=[]
 for erase in (range(n) if n*13>=67*maxsize else [-1]):
  active=[i for i in range(n) if i!=erase];eligible=indices if erase<0 else indices[A[indices,erase]==0]
  for count in (900,4000,16000):
   pick=rng.choice(eligible,size=min(count,len(eligible)),replace=False);L=A[pick][:,active]
   lp=linprog(np.ones(len(pick)),A_ub=csr_matrix(-L.astype(float).T),b_ub=-np.ones(len(active)),method='highs')
   if not lp.success:continue
   nums=np.ceil(lp.x*unit).astype(np.int64);cover=nums@L
   if cover.min()>0 and int(nums.sum())*13<67*int(cover.min()):
    certs[str(erase)]=[[int(num),np.flatnonzero(A[ii]).tolist()] for ii,num in zip(pick,nums) if num]
    break
  else:lost.append(erase)
 print(path,n,maxsize,len(certs),'failed',lost,flush=True)
 Path(str(path)+'.covers').write_text(json.dumps(certs,separators=(',',':')))
