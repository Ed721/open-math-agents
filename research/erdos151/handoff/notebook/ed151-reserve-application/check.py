from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path
from fractions import Fraction

with redirect_stdout(StringIO()):
    d=run_path('/tmp/ed151-pivot-mask/charges.py')
charge=d['charges']
base=d['classified_baseline']

pairs=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
expected=((4,1,0,-1,-1,-1),(9,5,4,2,1,1),
          (13,10,9,6,6,5),(18,14,14,11,10,10),(23,19,17,15,15,14))
for n in range(67,72):
    row=[]
    for a,b in pairs:
        m=n-14-a-2*b
        g=charge(m)
        s16=min(x-y for x,y in zip(g[:16],g[1:17]))
        allowance=[]
        for r in range(m-19*b+1):
            # One type-B component has exactly one root pair, so both
            # additional component incidences count when all survivors active.
            extra=2*b*s16 if a+b==1 and r==0 else 0
            if base(m,r,19*b,13)+s16*(8*a+14*b)+extra>0:
                allowance.append(r)
        row.append(max(allowance,default=-1))
    assert tuple(row)==expected[n-67]
    print(n,row)

# The slight improvement at the hard n=71, two type-B, r=15 corner.
g=charge(53)
drop=lambda cap:min(x-y for x,y in zip(g[:cap],g[1:cap+1]))
baseline=base(53,15,38,13)+28*drop(16)
assert baseline==-122
assert Fraction(42)*Fraction(3,28)**2<1
assert baseline+4*drop(22)>0
assert baseline+40+4*drop(24)>0
print('Order 71, two type-B components, r=15, verified.')

# Matching capacity when all 53..57 vertices are active.
assert (936-3*55)//7==110
assert 55*23-936>4*(55*3//2)
for m in (56,57):
    assert 2*m>(936-3*m)//7
assert 12*5+23*52-936>6+6*52
print('Order 69–71 no-singleton all-active tests and order-71 six-singleton lower bound verified.')
