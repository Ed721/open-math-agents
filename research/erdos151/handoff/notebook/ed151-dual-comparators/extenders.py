"""Strict H=14 bounds for critical triangle blocks and bare extenders."""
from fractions import Fraction

f = [Fraction(1)]
for d in range(1, 15):
    f.append((1+d*(d-1)*f[-1])/(d*d+1))

def F(d):
    i = d.numerator // d.denominator
    return (1-(d-i))*f[i] + (d-i)*f[i+1]

s9, s13 = f[8]-f[9], f[12]-f[13]
U = [int(j / F(Fraction(j, 2))) for j in range(14)]

def lower(n, t, r):
    m = n-t
    if r == 0:
        return max(m*f[9] + 9*t*s9,
                   m*F(Fraction(2*((18*m-18*t)//4), m)))
    return (m-r)*f[9] + r*f[13] + t*(8*s9+10*s13)/2

def side_cap(r, t):
    total = 26-r
    return r+t+max(U[j]+U[total-j]
                   for j in range(max(0,total-13), min(13,total)+1))

print("All-core orders with beta >=14")
for t in (1,2,3):
    print(t, [n for n in range(67,74) if lower(n,t,0)>13])
print("Remaining bare-only outside counts for bipartite skeleton")
for n in range(67,74):
    for t in (1,2,3):
        possible = [r for r in range(min(26,n-21*t)+1)
                    if lower(n,t,r)<=13 and side_cap(r,t)>=n]
        print(n,t,possible)
assert lower(67,2,0)>13
assert lower(68,3,0)>13
assert all(side_cap(r,t)<67 for t in (1,2,3) for r in range(14,27))

def x_cap(q, c, j, r_opp):
    size = q-c
    if not size:
        return 13*r_opp
    # Saturating at 0 remaining edges covers losses on deleted vertices.
    valid = [x for x in range(min(13*q, 13*r_opp)+1)
             if size*F(Fraction(13*q-x,2*size))<=j]
    return max(valid, default=-1)

def split_survives(n,t,r):
    q=n-r
    if r == 0:
        return lower(n,t,r)<=13
    cap=(13-lower(n,t,r))/s13
    for r0 in range(max(0,r-13),min(r,13)+1):
        rs=(r0,r-r0)
        js=(13-r0,13-r+r0)
        for q0 in range(q+1):
            qs=(q0,q-q0)
            for c0 in range(min(t,q0//21)+1):
                for c1 in range(min(t-c0,(q-q0)//21)+1):
                    cs=(c0,c1)
                    if any(qi>ci+U[ji] for qi,ci,ji in zip(qs,cs,js)):
                        continue
                    limits=[x_cap(qs[i],cs[i],js[i],rs[1-i]) for i in range(2)]
                    if min(limits)<0:
                        continue
                    need=sum(max(0,js[i]*rs[1-i]-limits[i]) for i in range(2))
                    if need<=cap:
                        return True
    return False

print("Remaining after degree accounting across the bipartition")
for n in range(67,74):
    for t in (1,2,3):
        possible = [r for r in range(min(26,n-21*t)+1)
                    if lower(n,t,r)<=13 and side_cap(r,t)>=n and split_survives(n,t,r)]
        print(n,t,possible)

assert (Fraction(20*74,21)-16)*f[9]+16*f[13]>13
