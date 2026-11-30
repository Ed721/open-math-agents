"""Exact (3,13) comparator charges from Goedgebeur–Radziszowski Table 8."""

from functools import lru_cache
E12=dict(enumerate(
    [67,73,79,86,93,100,109,119,128,138,148,158,167,179,191,203,
     216,229,241,255,269,283,299,316],35))

@lru_cache(None)
def charges(m):
    c={d:2*(d*d+E12[m-1-d])-m*d for d in range(13)}
    g=[min(c[a]+c[w-a] for a in c if w-a in c) for w in range(25)]
    assert all(a>b for a,b in zip(g,g[1:]))
    return g

def baseline(m,r,l=13):
    g=charges(m)
    return min((l-u)*g[16]+(m-r-l+u)*g[14]+u*g[24]+(r-u)*g[22]
               for u in range(max(0,l-(m-r)),min(r,l)+1))

print('pivot two-comparator charge by deletion and outsider count')
for t in range(6):
    m=53-t
    g=charges(m)
    slope=min(a-b for a,b in zip(g[:16],g[1:17]))
    allowed=max([r for r in range(m+1) if baseline(m,r)+8*t*slope>0]+[-1])
    no_singles=max([r for r in range(m+1) if baseline(m,r,0)+8*t*slope>0]+[-1])
    print(t,allowed,no_singles)
    if t<=2:
        assert (allowed,no_singles)==[(4,8),(1,4),(-1,1)][t]

def classified_baseline(m, r, p, singles):
    # A: cap 18 in G. B: cap 17. C: cap 26.
    g=charges(m)
    size=(m-r-p,p,r)
    assert min(size)>=0
    # First entry of each pair means mask size >=2.
    caps=((14,16),(13,15),(22,24))
    caps=min((sum((n-one)*g[lo]+one*g[hi]
                  for n, one, (lo,hi) in zip(size,(x,y,singles-x-y),caps))
              for x in range(min(size[0],singles)+1)
              for y in range(min(size[1],singles-x)+1)
              if 0<=singles-x-y<=size[2]), default=float("inf"))
    return caps

print('One nongood residual triangle component of max component degree 9.')
for singles in (13,0):
    for a,b in ((1,0),(0,1)):
        m=53-a-2*b
        g=charges(m)
        s16=min(x-y for x,y in zip(g[:16],g[1:17]))
        s24=min(x-y for x,y in zip(g,g[1:]))
        p=19*b
        valid=[]
        for r in range(m-p+1):
            # Type B's two extra component incidences may reach off-active.
            surcharge=8*a*s16+14*b*s16+2*b*(s16 if r==0 else s24)
            if classified_baseline(m,r,p,singles)+surcharge>0:
                valid.append(r)
        actual=max(valid,default=-1)
        print(singles,a,b,actual)
        assert actual=={(13,1):1,(13,0):0,(0,1):4,(0,0):4}[singles,a]

print('Two nongood components and all vertices active, no singleton masks')
for a,b in ((2,0),(1,1),(0,2)):
    m=53-a-2*b
    g=charges(m)
    s14=min(x-y for x,y in zip(g[:14],g[1:15]))
    value=(m-19*b)*g[14]+19*b*g[13]+s14*(8*a+14*b)
    print(a,b,value)
    assert value=={(2,0):414,(1,1):322,(0,2):192}[a,b]
