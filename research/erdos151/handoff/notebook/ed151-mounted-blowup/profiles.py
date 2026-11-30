from fractions import Fraction
from math import ceil
from bisect import bisect_left
from functools import lru_cache

seed=[0,2,5,8,13,17,22,27,35,39,46,52,60,66,73,81,91,94,105,110,
      121,130,133,150]
M=list(seed)
for k in range(len(M),540):
    M.append(max(M[k-j]+M[j]+min(j,k-j)
                 for j in range(1,min(k//2,23)+1)))
# Exact classical small Ramseys. Valid for all selected quotient subsets,
# using the established threshold up to H=12.
R=[0,1,3,6,9,14,18,23,28,36,41,50,59]
def trivial_lower(weights):
    best=0
    for i, r in enumerate(R[1:],1):
        if len(weights)>=r:
            best=max(best,sum(weights[r-i:r]))
    return best

@lru_cache(None)
def exterior_lower(weights):
    # The general vertex-neighborhood argument assumes a triangle-free
    # comparator, which exists here by the edge-Folkman bound when l<21.
    initial=trivial_lower(weights)
    l=len(weights)
    if not weights or l>=21:
        return initial
    a,h=weights[-1],weights[0]
    b=initial
    while True:
        unit_budget=b//a
        heavy_count=sum(w==h for w in weights)
        if h>a and (unit_budget-1)*a+h>b:
            clones=2 if heavy_count*h>b else 1
            if unit_budget+1<len(R) and l+clones>=R[unit_budget+1]:
                b+=1
                continue
        max_degree=1+(b-h)//a
        residual=max(0,l-1-max_degree)
        if a+trivial_lower(weights[-residual:] if residual else ())<=b:
            return b
        if h+trivial_lower(weights[1:])<=b:
            return b
        b+=1

@lru_cache(None)
def multisets(n,s,minbulk,maxbulk):
    if n==0:
        return ((),) if minbulk<=0<=maxbulk else ()
    res=[]
    for w in range(min(s,maxbulk-n+1),max(1,(minbulk+n-1)//n)-1,-1):
        for nxt in multisets(n-1,w,minbulk-w,maxbulk-w):
            res.append((w,)+nxt)
    return tuple(res)

for q in range(21,36):
    print('template',q)
    for k in range(13,512):   # earlier budgets covered by the known H<=13 theorem
        s=bisect_left(M,k)-1
        if s==0 or q*s-21*max(0,s-Fraction(k,8))<M[k]+1:
            continue
        survivor=None
        count=0
        for f in range(21,q+1):
            l=q-f
            for ex in multisets(l,s,M[k]+1-(f*k//8),l*s):
                if exterior_lower(ex)>k:
                    continue
                outside_weight=sum(ex)
                B=[exterior_lower(tuple(w for w in ex if w>=a)) for a in range(1,s+1)]
                for co in multisets(f,s,M[k]+1-outside_weight,f*k//8):
                    if trivial_lower(tuple(sorted(co+ex,reverse=True)))>k:
                        continue
                    W=sum(co)
                    cap=min([k]+[k-a for a,b in enumerate(B,1) if b>=k])
                    D=f*cap-8*W
                    if D<0:
                        continue
                    for a,b in enumerate(B,1):
                        if cap<k-a+1:
                            continue
                        bad=min(f,D//(cap-k+a))
                        weights=co[bad:]
                        bound=max(ceil(Fraction(8*sum(weights),f)),trivial_lower(weights))
                        if b+bound>k:
                            break
                    else:
                        count+=1
                        survivor=(k,f,ex,co,B,D)
        print(' k',k,'profiles',count,'example',survivor)
        if q <= 34:
            assert count == 0

# For every k>=512 the seed-23 tail disagrees with the twin cap, even q=35.
# The difference is increasing in k.
assert Fraction(173,23)>35*Fraction(23,173)
assert Fraction(173,23)*512-195>35*(Fraction(23,173)*512+26)
