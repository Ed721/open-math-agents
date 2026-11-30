from functools import cache

E13 = dict(enumerate((84,91,97,104,112,120,128,136,146,157,167,177,189,200,212,223,
                     234,247,260,275,289,303,319,334,350,365,381,398),40))
E14 = dict(enumerate((321,334,350,365,381,398,415,432,449,468,486),66))
E14[64],E14[65]=295,308

@cache
def charge(m):
    c={d:2*(d*d+E13[m-1-d])-m*d for d in range(14) if m-1-d in E13}
    g={}
    for w in range(27):
        vals=[c[d]+c[w-d] for d in c if w-d in c]
        if vals:g[w]=min(vals)
    slope={w:min((g[i-1]-g[i] for i in range(1,w+1) if i in g and i-1 in g),default=0) for w in g}
    return g,slope

def possible(n,b, outside_cap=None):
    live=[]
    r=min(n-21, outside_cap) if outside_cap is not None else n-21
    for a in (12,13):
        minimum=2*n-(52 if a==12 else 39)
        # If b=13 the a=12 worst branch permits the two pure-bare O vertices.
        if a==12 and b<13:minimum+=1
        for x in range(1,min(a,(b*a-minimum)//(b-5))+1):
            m=n-x
            if m>=77:continue
            B=max(0,minimum-b*(a-x))
            loss=8*x+2*B
            Wmax=18*m+(b-5)*r-loss-2
            if m in E14 and Wmax<4*E14[m]:continue
            if m>=54:
                g,slope=charge(m)
                if 18 in g and 13+b in g and slope[18]>0 and slope[13+b]>0:
                    if g[18]*(m-r)+g[13+b]*r+8*x*slope[18]+2*B*slope[13+b]>0:
                        continue
            live.append((a,x,m))
    return live

if __name__=='__main__':
    for n in range(67,79):
        print(n,*(max((b for b in range(7,14) if not possible(n,b)),default=6),))
    assert not possible(71,9)
    for n, r in ((67,20),(68,38)):
        assert not possible(n,8,r-1)
        assert possible(n,8,r)
        print(n, 'minimum outside with cap eight in this test:',r)
