import struct,sys,random,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
name=sys.argv[1];n=len(Path(name).read_text().split())
data=np.fromfile(name+'.bin',dtype=np.uint8).reshape(-1,16)
A=np.unpackbits(data,axis=1,bitorder='little')[:,:n]
sizes=A.sum(axis=1)
A=csr_matrix(A);rng=np.random.default_rng(16)
ids=list(rng.choice(A.shape[0],size=min(1400,A.shape[0]),replace=False));t=0
while True:
 t+=1;L=A[ids]
 lp=linprog(-np.ones(n),A_ub=L,b_ub=np.full(len(ids),13.),bounds=(0,None),method='highs')
 totals=A@lp.x;order=np.argsort(-totals)[:250]
 bottom=totals[order[0]];omega=-lp.fun
 print(name,t,len(ids),'max',round(omega,7),'worst',round(bottom,7),flush=True)
 if bottom<13.0000001 or omega<67-1e-7:
  used=lp.ineqlin.marginals<-1e-9
  with open(name+'.dual','w') as f:
   for i,w in zip(np.array(ids)[used],-lp.ineqlin.marginals[used]):print(w,*A[i].indices,file=f)
  break
 ids+=list(order[totals[order]>13.0000001])
