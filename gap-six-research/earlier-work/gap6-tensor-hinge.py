import numpy as np
import itertools,os,sys
J=int(sys.argv[1]); nquad=int(sys.argv[2]); shape=sys.argv[3] if len(sys.argv)>3 else 'tri'
r=np.arange(1,2*J+1)/(4*J)
B=1/np.maximum.outer(r,r); E=np.ones_like(B); C=B-E
m=np.zeros_like(B)
z=(np.arange(nquad)+.5)/nquad
def add(ts,w):
    t=np.stack(ts,axis=1); A=np.ones((len(w),len(r)))
    for k in range(1,t.shape[1]+1):
        for v in itertools.combinations(range(t.shape[1]),k):
            u=t[:,v].sum(axis=1)
            A+=(-1)**k*np.maximum(0,1-u[:,None]/r)
    global m
    m+= A.T@(A*w[:,None])
a=z/2
add([a,1-a],.5/nquad/(a*(1-a)))
isq=[(i,j) for i in range(len(r)) for j in range(i,len(r)) if (r[i]+r[j]<=.500000001 if shape=='tri' else r[j]<=.25)]
I,Jc=np.array(isq).T; n=len(I)
et=np.ones(n)
for k in [2,3,4]:
    if k==3:
        for a in z/3:
            h=(1-3*a)/2; b=a+h*z; c=1-a-b
            add([a*np.ones_like(b),b,c],h/(3*nquad**2*a*b*c))
    if k==4:
        if nquad>700:break
        g=max(30,nquad//6)
        grid=(np.arange(g)+.5)/g
        for a in grid/4:
            w1=(1-4*a)/3
            for b in a+w1*grid:
                w2=(1-a-3*b)/2; c=b+w2*grid; d=1-a-b-c
                add([a*np.ones(g),b*np.ones(g),c,d],w1*w2/(4*g**3*a*b*c*d))
    def mat(A):
        return (A[np.ix_(I,I)]*A[np.ix_(Jc,Jc)]+A[np.ix_(I,Jc)]*A[np.ix_(Jc,I)])/2
    H=mat(C)-mat(m)
    axis=np.stack([((I==i).astype(float)+(Jc==i).astype(float))/2 for i in range(len(r)) if r[i]>.25 and ((I==i)|(Jc==i)).any()]) if max(Jc)>=len(r)//2 else np.empty((0,n))
    cond=np.vstack([et,axis])
    want=np.zeros(len(cond));want[0]=1
    U=np.linalg.solve(H+1e-11*np.eye(n),cond.T)
    sol=U@np.linalg.solve(cond@U,want)
    loss=sol@H@sol; wi=sol@mat(B)@sol; mi=sol@((E[np.ix_(I,I)]*B[np.ix_(Jc,Jc)]+E[np.ix_(I,Jc)]*B[np.ix_(Jc,I)]+B[np.ix_(I,I)]*E[np.ix_(Jc,Jc)]+B[np.ix_(I,Jc)]*E[np.ix_(Jc,I)])/2)@sol
    print(k,'margin',1-loss,'low-mass',sol@mat(m)@sol,'pure',wi,'sum-mixed',mi,'L1',sum(abs(sol)),flush=True)
    if k==3 and len(sol)<45:print(list(zip(isq,np.round(sol,8))),flush=True)
