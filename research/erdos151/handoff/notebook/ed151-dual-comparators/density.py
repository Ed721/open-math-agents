"""Goedgebeur–Radziszowski Tables 9/10 and residual critical block accounting."""
from fractions import Fraction

E13 = dict(enumerate(
    [84,91,97,104,112,120,128,136,146,157,167,177,189,200,212,223,
     234,247,260,275,289,303,319,334,350,365,381,398],40))
E14 = dict(enumerate([321,334,350,365,381,398,415,432,449,468,486],66))

def minimum_deficit_sum(m, degree_sum):
    # Relax integer vertex counts: an optimum supported on at most 2 degrees.
    costs = {d:d*d+E13[m-d-1] for d in range(14) if m-d-1 in E13}
    candidates = []
    for a in costs:
        if degree_sum == a*m:
            candidates.append(m*costs[a])
        for b in costs:
            if a<b and a*m<=degree_sum<=b*m:
                high=Fraction(degree_sum-a*m,b-a)
                candidates.append((m-high)*costs[a]+high*costs[b])
    return min(candidates, default=float("inf"))

for m in range(64,66):
    E14[m] = next(e for e in range(13*m//2+1)
                  if m*e>=minimum_deficit_sum(m,2*e))
print('e14',sorted(E14.items()))

def feasible(n,t,r):
    m=n-t
    if m>=77:
        return False
    return (18*m+8*r-18*t)//4>=E14[m]

print("First possible outside count, with maximum allowed by order in brackets")
for n in range(67,80):
    print(n,[(min([r for r in range(n-21*t+1) if feasible(n,t,r)],default=None),
              n-21*t) for t in range(1,n//21+1)])

# Necessary for a bipartition: deleting a vertex from each critical block
# wholly inside a side yields a triangle-free comparator on that side.
namespace={}
exec(open('/tmp/ed151-dual-comparators/extenders.py').read().split('print("All-core')[0],namespace)
F,U=namespace['F'],namespace['U']
for n in range(67,74):
    for t in range(1,n//21+1):
        survivors=[]
        for r in range(min(26,n-21*t)+1):
            if not feasible(n,t,r):
                continue
            m=n-t
            allowed=(18*m+8*r-18*t-4*E14[m])//2
            for r0 in range(max(0,r-13),min(13,r)+1):
                js=(13-r0,13-r+r0)
                rs=(r0,r-r0)
                for q0 in range(n-r+1):
                    qs=(q0,n-r-q0)
                    for c0 in range(min(t,qs[0]//21)+1):
                        for c1 in range(min(t-c0,qs[1]//21)+1):
                            cs=(c0,c1)
                            if any(q>c+U[j] for q,c,j in zip(qs,cs,js)):
                                continue
                            for D0 in range(allowed+1):
                                Ds=(D0,allowed-D0)
                                for i in range(2):
                                    q,c,j=qs[i],cs[i],js[i]
                                    x=max(0,j*rs[1-i]-Ds[1-i])
                                    if x>13*q:
                                        break
                                    if q>c and (q-c)*F(Fraction(13*q-x,2*(q-c)))>j:
                                        break
                                else:
                                    survivors.append((r,rs,qs,cs,Ds))
                                    break
        print("bip",n,t,survivors[:5],len(survivors))
        assert not survivors

def charge(m):
    c={d:2*(d*d+E13[m-1-d])-m*d for d in range(14) if m-1-d in E13}
    g={w:min((c[d]+c[w-d] for d in c if w-d in c),default=None) for w in range(27)}
    s9=min(g[w-1]-g[w] for w in range(1,19)
           if g[w] is not None and g[w-1] is not None)
    s13=min(g[w-1]-g[w] for w in range(1,27)
            if g[w] is not None and g[w-1] is not None)
    assert s9>0 and s13>0
    return g[18],g[26],s9,s13

print("Max outside count excluded for general minimal deletion sets")
for n in range(67,74):
    row=[]
    for t in range(1,n-53):
        m=n-t
        g9,g13,s9,s13=charge(m)
        upper=4*E14.get(m,0)-1-18*m+8*t
        valid=[r for r in range(m+1)
               if 8*r<=upper or (m-r)*g9+r*g13+8*t*s9>0]
        row.append(max(valid,default=-1))
    print(n,row)

print("First surviving outside count after joint comparator charge")
for n in range(67,80):
    result=[]
    for t in range(1,n//21+1):
        m=n-t
        if m>=77:
            result.append(None)
            continue
        g9,g13,s9,s13=charge(m)
        result.append(next((r for r in range(n-21*t+1)
                            if feasible(n,t,r) and
                            (m-r)*g9+r*g13+t*(8*s9+10*s13)<=0),None))
    print(n,result)
