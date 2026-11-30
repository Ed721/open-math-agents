from fractions import Fraction
from math import comb
from runpy import run_path

E13=run_path('/tmp/ed151-dual-comparators/density.py')['E13']
def charges(m):
    c={d:2*(d*d+E13[m-1-d])-m*d for d in range(14) if m-1-d in E13}
    return [min((c[a]+c[w-a] for a in c if w-a in c),default=None)
            for w in range(27)]

def expected(m,n,b,u):
    g=charges(m)
    assert all(x>=y for x,y in zip(g,g[1:]))
    total=0
    for bb in range(b+1):
        for uu in range(u+1):
            r=m-1-bb-uu
            if 0<=r<=n-1-b-u:
                total+=comb(b,bb)*comb(u,uu)*comb(n-1-b-u,r)*g[2*bb+uu]
    return Fraction(total,comb(n-1,m-1))

for m in range(54,67):
    active=expected(m,67,5,8)
    other=expected(m,67,13,0)
    result=max([r for r in range(68) if (67-r)*active + r*other>0]+[-1])
    print(m, float(active), float(other), result)
