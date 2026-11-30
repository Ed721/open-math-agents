"""Delete n-67 vertices and allow addition of triangle-safe edges among the rest."""
from itertools import combinations
from pathlib import Path
from subprocess import run
from sys import argv
from time import monotonic
f=Path(argv[1])
rows=f.read_text().splitlines()
n=len(rows)
k=n-67
C=[]
nv=n
def newvar():
    global nv
    nv+=1
    return nv
def atmost(xs,lim,condition=()):
    """Sequential counter for at most lim of xs, when condition literals vanish."""
    first=[None]*(lim+2)
    for i,x in enumerate(xs):
        dp=[None]+[newvar() for _ in range(min(lim+1,i+1))]+[None]*max(0,lim-i)
        for j in range(1,min(i+1,lim+1)+1):
            y=dp[j]
            if j==1:C.append((-x,y))
            elif first[j-1] is not None:C.append((-x,-first[j-1],y))
            if first[j] is not None:C.append((-first[j],y))
        first=dp
    if first[-1] is not None:C.append((*condition,-first[-1]))
atmost(list(range(1,n+1)),k)
pairs=list(combinations(range(n),2))
old={(u,v) for u,v in pairs if rows[u][v]=='1'}
N=[{v for v in range(n) if rows[u][v]=='1'} for u in range(n)]
added={}
for u,v in pairs:
    if (u,v) in old:continue
    common=N[u]&N[v]
    if len(common)>k:continue
    x=newvar()
    added[u,v]=x
    C.extend(((-x,-u-1),(-x,-v-1)))
    C.extend((-x,z+1) for z in common)
for u,v,w in combinations(range(n),3):
    es=((u,v),(u,w),(v,w))
    if any(e not in old and e not in added for e in es):continue
    a=tuple(-added[e] for e in es if e in added)
    if len(a)>=2:C.append(a)
for u in range(n):
    incidence=[x for (v,w),x in added.items() if u in (v,w)]
    atmost([-j-1 for j in N[u]]+incidence,13,(u+1,))
if f.name.startswith('furini'):C.append((1,))
path=Path('repairDelete.cnf')
cuts=set()
started=monotonic()
print(f,'variables',nv,'clauses',len(C),'potential added edges',len(added),flush=True)
for t in range(150):
    if monotonic()-started>120:
        print(f,'120 second cap',t,len(cuts),flush=True)
        break
    with path.open('w') as g:
        g.write(f'p cnf {nv} {len(C)+len(cuts)}\n')
        g.writelines(' '.join(map(str,c))+' 0\n' for c in C)
        g.writelines(' '.join(map(str,c))+' 0\n' for c in cuts)
    solv=run(['./cadical','-q','-t','15',str(path)],capture_output=True,text=True)
    if solv.returncode!=10:
        print(f,'solver status',solv.returncode,'iterations',t,'clauses',len(cuts),'seconds',round(monotonic()-started,2),flush=True)
        break
    true={int(x) for line in solv.stdout.splitlines() if line.startswith('v ') for x in line.split()[1:] if int(x)>0}
    rem={x for x in true if x<=n}
    assert len(rem)<=k
    mat=[list(a) for a in rows]
    for (u,v),x in added.items():
        if x in true:mat[u][v]=mat[v][u]='1'
    trial=run(['./cutind','800',*map(str,sorted(rem))],input='\n'.join(''.join(a) for a in mat),capture_output=True,text=True,check=True)
    if not trial.stdout:
        I=[i for i in range(n) if i+1 not in rem]
        Path('r314-67-repair.matrix').write_text('\n'.join(''.join(mat[i][j] for j in I) for i in I)+'\n')
        print(f,'hit',sorted(rem),'iterations',t,'clauses',len(cuts),flush=True)
        break
    for line in trial.stdout.splitlines():
        independent=tuple(int(x) for x in line.split()[:-1])
        cuts.add(independent+tuple(added[a-1,b-1] for a,b in combinations(independent,2) if (a-1,b-1) in added))
    if t%5==4:print(f,'checked SAT models',t+1,'cuts',len(cuts),'seconds',round(monotonic()-started,2),flush=True)
