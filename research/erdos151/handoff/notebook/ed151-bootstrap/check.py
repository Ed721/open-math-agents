from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path
from fractions import Fraction

with redirect_stdout(StringIO()):
    d=run_path('/tmp/ed151-dual-comparators/density.py')
    e=run_path('/tmp/ed151-core-extension/sample.py')
charge,charges=d['charge'],e['charges']

def bound(a,b,r):
    m=67-a-2*b
    g18,g26,s18,s26=charge(m)
    g17=charges(m)[17]
    return (m-r-19*b)*g18+19*b*g17+r*g26+s18*(8*a+14*b)

print('Type A, type B, upper off-support size excluded, total possible')
for a in range(4):
    for b in range(4-a):
        if not a+b:
            continue
        limit=67-21*(a+b)
        allowed=max([r for r in range(limit+1) if bound(a,b,r)>0]+[-1])
        print(a,b,allowed,limit)
        if a+b==3 and (a,b)!=(0,3):
            assert allowed==limit
assert bound(0,3,4)==-177
assert Fraction(63)*(Fraction(3,28)**2)<1
assert bound(0,3,4)+6*charge(61)[3]>0

# Single component with <=5 independent high vertices.
# With a natural cascade start, delete all high vertices. Otherwise delete one
# adjacent low vertex. In the latter case there are 10h distinct low neighbors
# of the high set, all of component degree 9, and only one is deleted.
print('Single component, independent high vertices: raw outside allowance')
for h in range(1,6):
    line=[]
    for needs_extra in (False,True):
        t=h+needs_extra
        m=67-t
        g18,g26,s18,_=charge(m)
        g17=charges(m)[17]
        cut=10*h+(7 if needs_extra else 0)
        improved=10*h-1 if needs_extra else 0
        limit=min(m-improved,67-21)
        bounds=[r for r in range(limit+1)
                if (m-r-improved)*g18+improved*g17+r*g26+s18*cut>0]
        line.append(max(bounds,default=-1))
    print(h,line)
    assert min(line)>=0
