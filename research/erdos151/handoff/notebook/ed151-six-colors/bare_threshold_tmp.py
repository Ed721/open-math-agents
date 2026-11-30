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

def possible(n,b):
    live=[]
    for a in (12,13):
        minimum=2*n-(52 if a==12 else 39)
        # If b=13 the a=12 worst branch permits the two pure-bare O vertices.
        if a==12 and b<13:minimum+=1
        for x in range(1,min(a,(b*a-minimum)//(b-5))+1):
            m=n-x
            if m>=77:continue
            B=max(0,minimum-b*(a-x))
            loss=8*x+2*B
            Wmax=18*m+(b-5)*(n-21)-loss-2
            if m in E14 and Wmax<4*E14[m]:continue
            live.append((a,x,m))
    return live

if __name__=='__main__':
    for n in range(67,79):
        print(n,*(max((b for b in range(7,14) if not possible(n,b)),default=6),))
    print('gap n71/b9',possible(71,9))
