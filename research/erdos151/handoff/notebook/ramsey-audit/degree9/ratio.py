from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

def decode(code):
    n=ord(code[0])-63
    bits=''.join(f'{ord(c)-63:06b}' for c in code[1:])
    edges=[(u,v) for (u,v),b in zip(((i,j) for j in range(n) for i in range(j)), bits) if b=='1']
    rank=[sum(u in edge for edge in edges) for u in range(n)]
    return n,len(edges),Counter((n,*sorted((rank[a],rank[b]))) for a,b in edges)

class LP:
    def __init__(self,A,b,c):
        self.m,self.n=len(b),len(c)
        m,n=self.m,self.n
        self.B=[n+i for i in range(m)]
        self.N=list(range(n))+[-1]
        self.D=[[Q(x) for x in row]+[Q(-1),Q(y)] for row,y in zip(A,b)]
        self.D += [[Q(-x) for x in c]+[Q(0),Q(0)],[Q(0)]*n+[Q(1),Q(0)]]
    def pivot(self,r,s):
        D=self.D
        inv=1/D[r][s]
        for i,row in enumerate(D):
            if i==r or not row[s]:continue
            a=row[s]*inv
            for j,p in enumerate(D[r]):
                if j!=s and p:
                    row[j]-=a*p
            row[s]=-a
        for j in range(len(D[r])):
            if j!=s:D[r][j]*=inv
        D[r][s]=inv
        self.B[r],self.N[s]=self.N[s],self.B[r]
    def simplex(self,phase):
        m,n=self.m,self.n
        D=self.D
        row=m+1 if phase==1 else m
        while True:
            eligible=[j for j in range(n+1) if (phase==1 or self.N[j]!=-1) and D[row][j]<0]
            if not eligible:return True
            s=min(eligible,key=lambda j:self.N[j])  # Bland's rule
            rs=[i for i in range(m) if D[i][s]>0]
            if not rs:return False
            r=min(rs,key=lambda i:(D[i][-1]/D[i][s],self.B[i]))
            self.pivot(r,s)
    def run(self):
        m,n=self.m,self.n
        r=min(range(m),key=lambda i:self.D[i][-1])
        if self.D[r][-1]<0:
            self.pivot(r,n)
            if not self.simplex(1) or self.D[m+1][-1]:
                return None
            for r in range(m):
                if self.B[r]==-1:
                    eligible=[s for s in range(n+1) if self.D[r][s]]
                    if eligible:self.pivot(r,min(eligible,key=lambda s:self.N[s]))
        if not self.simplex(2):raise ValueError('unbounded')
        out=[Q(0)]*n
        for i,k in enumerate(self.B):
            if k<n and k>=0:out[k]=self.D[i][-1]
        return self.D[m][-1],out

def main():
    codes=[code for n in (8,9) for code in Path(f'marked{n}.g6').read_text().splitlines()]
    info=[decode(c) for c in codes]
    pairs=sorted(set().union(*(profiles for _,_,profiles in info)))
    triangle_types={}
    for ranks in combinations_with_replacement(range(2,6),3):
        for degrees in product((8,9),repeat=3):
            if any(sum(ranks[j] for j in range(3) if j!=i)>degrees[i] for i in range(3)):
                continue
            wedges=Counter((degrees[i],*sorted(ranks[j] for j in range(3) if j!=i)) for i in range(3))
            if all(w in pairs for w in wedges):
                triangle_types.setdefault(tuple(sorted(wedges.items())),(ranks,degrees))
    types=[dict(x) for x in triangle_types]
    rows=[[W[p] for _,_,W in info]+[-T.get(p,0) for T in types] for p in pairs]
    rows.append([1]*len(codes)+[0]*len(types))
    b=[0]*len(pairs)+[1]
    A=rows+[[-x for x in row] for row in rows]
    B=b+[-v for v in b]
    objective=[31*(2*m-3*n)-15*n for n,m,_ in info]+[0]*len(types)
    solver=LP(A,B,objective)
    optimum, point=solver.run()
    m=len(B); n=len(objective)
    dual=[Q(0)]*m
    for j,k in enumerate(solver.N):
        if n<=k<n+m:
            dual[k-n]=solver.D[m][j]
    assert all(y>=0 for y in dual)
    assert all(sum(y*a for y,a in zip(dual,col))>=c for col,c in zip(zip(*A),objective))
    assert sum(y*b for y,b in zip(dual,B))==optimum
    D=[dual[i]-dual[i+len(rows)] for i in range(len(rows))]
    factors=dict(zip(pairs,D))
    print('wedge weights and constant',factors,D[-1])
    print('tight links',[code for code,(n,m,w) in zip(codes,info)
                           if 31*(2*m-3*n)-15*n==D[-1]+sum(w[k]*factors[k] for k in w)])
    print('tight triangle types',[triangle_types[key] for key in triangle_types
                           if not sum(factors[k]*h for k,h in key)])
    assert all(x>=0 for x in point)
    assert all(sum(x*y for x,y in zip(row,point))==goal for row,goal in zip(rows,b))
    assert sum(x*y for x,y in zip(objective,point))==optimum
    print('links',len(codes),'types',len(types),'wedges',len(pairs),'maximum exact surplus',optimum)
    for label, x in zip([*codes,*triangle_types.values()],point):
        if x:print(label,x)
if __name__=='__main__':main()
