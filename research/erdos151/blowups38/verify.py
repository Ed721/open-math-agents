from fractions import Fraction
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from bisect import bisect_left
from functools import lru_cache

seed=[0,2,5,8,13,17,22,27,35,39,46,52,60,66,73,81,91,94,105,110,
      121,130,133,150]
M=list(seed)
for k in range(len(M),540):
    M.append(max(M[k-j]+M[j]+min(j,k-j)
                 for j in range(1,min(k//2,23)+1)))
# Upper thresholds for small Ramsey numbers. Valid for all selected quotient subsets,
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
def exterior_budget_upper(weights, k):
    grouped=tuple(Counter(weights).items())
    upper=[0]*(k+1)
    for counts in product(*(range(c+1) for w,c in grouped)):
        sub=tuple(w for (w,c),b in zip(grouped,counts) for _ in range(b))
        j=exterior_lower(sub)
        if j<=k:
            upper[j]=max(upper[j],sum(sub))
    for j in range(k):
        upper[j+1]=max(upper[j+1],upper[j])
    return tuple(min(b,R[j+1]-1) if j+1<len(R) else b for j,b in enumerate(upper))

@lru_cache(None)
def multisets(n,s,minbulk,maxbulk):
    if n==0:
        return ((),) if minbulk<=0<=maxbulk else ()
    res=[]
    for w in range(min(s,maxbulk-n+1),max(1,((minbulk+n-1)//n))-1,-1):
        for nxt in multisets(n-1,w,minbulk-w,maxbulk-w):
            res.append((w,)+nxt)
    return tuple(res)

parser = ArgumentParser()
parser.add_argument('maximum_order', nargs='?', type=int, default=36, choices=(35, 36, 37, 38))
parser.add_argument('--start', type=int, default=21, choices=range(21, 39))
parser.add_argument('--show-survivors', action='store_true')
args = parser.parse_args()
expected37 = {
    (21, (6,7,2,1), (0,0,3,18)),
    (21, (6,6,4,0), (0,0,3,18)),
    (21, (5,8,3,0), (0,0,3,18)),
    (22, (6,7,2,0), (0,0,3,19)),
}
actual37 = set()
for q in range(args.start, args.maximum_order + 1):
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
                allowed=exterior_budget_upper(ex,k)
                B=[exterior_lower(tuple(w for w in ex if w>=a)) for a in range(1,s+1)]
                for co in multisets(f,s,M[k]+1-outside_weight,f*k//8):
                    if trivial_lower(tuple(sorted(co+ex,reverse=True)))>k:
                        continue
                    W=sum(co)
                    cap=min([k]+[k-a for a,b in enumerate(B,1) if b>=k])
                    # Bound the total weight on each nested set of labels with high core degree.
                    upper=0
                    best_weight=W
                    for h in range(1,cap+1):
                        for a,b in enumerate(B,1):
                            j=k-b
                            if h>=k-a+1 and j+1<len(R):
                                best_weight=min(best_weight,R[j+1]-1)
                        weight=count_small=0
                        for w in reversed(co):
                            if weight+w>best_weight: break
                            weight+=w
                            count_small+=1
                        upper+=min(count_small,sum(h<=k-outside_weight+allowed[k-w] for w in co))
                    # Each F-neighborhood is free and can be combined with its
                    # anticomplete exterior. The latter must have weight ≤ M(k-d).
                    def potential(d):
                        j=k-d
                        U=allowed[j]
                        C=max(0,outside_weight-U)
                        return d*(k-d)-C
                    # The potential bound only needs a valid common affine majorant.
                    opts=range(8,cap+1)
                    failed=False
                    for slope in range(-2*k,1):
                        intercept=max((potential(d)-slope*d for d in opts),default=-10**9)
                        if f*intercept+slope*(8*W+2)<(k-cap)*8*(W-f):
                            failed=True
                            break
                    # Weighting each source row by its fiber weight gives exact
                    # right-hand side sum d*(k-d), not a sum involving a.
                    for slope in range(-3*k,1):
                        intercept=0
                        for w in set(co):
                            lim=min(cap,k-outside_weight+allowed[k-w])
                            local=max((d*(k-d)-w*(outside_weight-allowed[k-d])-slope*d
                                      for d in range(8,lim+1)),default=-10**9)
                            intercept+=co.count(w)*local
                        if intercept+slope*(8*W+2)<0:
                            failed=True
                            break
                    if failed: continue
                    D=upper-8*W-2
                    if D<0:
                        continue
                    for a,b in enumerate(B,1):
                        if cap<k-a+1:
                            continue
                        bad=min(f,(f*cap-8*W)//(cap-k+a))
                        weights=co[bad:]
                        bound=max((8*sum(weights)+f-1)//f,trivial_lower(weights))
                        if b+bound>k:
                            break
                    else:
                        count+=1
                        survivor=(k,f,ex,co,B,D)
                        if args.show_survivors:
                            print('PROFILE', q, k, f, ex, co)
                        if q == 37:
                            assert k == 14 and max(ex+co) <= 4
                            actual37.add((f,tuple(ex.count(w) for w in (4,3,2,1)),
                                          tuple(co.count(w) for w in (4,3,2,1))))

        print(' k',k,'profiles',count,'example',survivor)
        if q <= 36:
            assert count == 0

# Uniform large-k cutoff, even at the maximum permitted template size.
assert Fraction(173,23) > args.maximum_order * Fraction(23,173)
assert Fraction(173,23)*512-195 > args.maximum_order*(Fraction(23,173)*512+26)

if args.start <= 37 <= args.maximum_order:
    assert actual37 == expected37
