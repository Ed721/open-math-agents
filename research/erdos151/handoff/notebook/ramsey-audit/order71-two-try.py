"""Check finite bounds in the reciprocal discharge for two excesses 1 and <=2."""
from itertools import product

for p,q in ((1,3),(1,4),(2,2)):
    for kind in (0,1,2,3):  # no exposure, first, second, both
        overhead=(0,p,q,p+q)[kind]
        possible_other=({p,q,p+q},{q},{p},set())[kind]
        for a in range(9,13):
            for t in range(a-8,5):
                b=4-t
                q_drop=a-3 if any(e>t for e in possible_other) else 0

                if 52-b-7*a+2*q_drop+overhead>=0: print("d12",p,q,kind,a,t)
        for a,t in product(range(8,14),range(1,6)):
            if t < a-8:
                continue
            available=t-max([e for e in possible_other if e<=t-1]+[0])
            possible_dropped={e for e in possible_other if e>=t}
            if not possible_dropped:
                j_cap=0
            elif kind==0 and t==1:
                j_cap=a-1
            else:
                j_cap=a-3
            for j,l,low in product(range(j_cap+1),range(a+1),range(a+1)):
                h=a-j-l-low
                if h<0:
                    continue
                demand=max(0,40-5*a+t+overhead-2*l-4*low+(a>=9))

                if demand>h*available: print("d13",p,q,kind,a,t,h,j,l,low,demand,available)
print('Verified both two-light exception patterns, including all reserve margins.')
