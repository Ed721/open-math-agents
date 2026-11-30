"""Exact arithmetic for the dual-comparator degree bound."""
from fractions import Fraction

# Lower bounds on M(k)=R(3,k+1)-1. Entries 26 and 33 also follow by Xu gluing.
M = [0,2,5,8,13,17,22,27,35,39,46,52,60,66,73,81,91,99,105,110,
     121,130,136,150,159,162,166,180,193,198,209,218,240,243]
f = [Fraction(1)]
for d in range(1,35):
    f.append((1+d*(d-1)*f[-1])/(d*d+1))
assert all(x>y for x,y in zip(f,f[1:]))
assert all(f[i]-f[i+1]>=f[i+1]-f[i+2] for i in range(len(f)-2))

def interpolate(d):
    i=d.numerator//d.denominator
    return (1-(d-i))*f[i]+(d-i)*f[i+1]

for k in range(2,len(M)):
    m=M[k]
    if k==31:
        # For m≥219 discard degree loss. At m=218, use d(a)≥8.
        assert (m+1)*interpolate(Fraction(k,2))>k
        assert m*interpolate(Fraction(2*((k*m-8)//4),m))>k
    else:
        assert m*interpolate(Fraction(k,2))>k
print("bare-free: counterexample budgets 2 through 33 excluded")

# For H(n)=14 and a spanning nonbare core, each weighted ambient degree ≤18.
# If the critical vertex has d(a)+b(a)≥8, test m=66 exactly; at m≥67 avg 9 suffices.
assert 66*interpolate(Fraction(2*((18*66-8)//4),66))>13
assert 67*f[9]>13
for m in range(66,74):
    limit=max(r for r in range(m+1)
              if m*interpolate(Fraction(2*((18*m+8*r-8)//4),m))>13
              if Fraction(2*((18*m+8*r-8)//4),m)<len(f)-1)
    print("order",m+1,"maximum off-core allowance",limit)
