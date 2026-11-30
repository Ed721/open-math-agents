from pathlib import Path
from subprocess import run
import sys,time
f=Path(sys.argv[1])
rows=f.read_text().splitlines()
n=len(rows)
k=n-67
p=Path('deleteHit.cnf')
C=[]
def m(i,j):return n+i*(k+2)+j+1
for i in range(n+1):
    C.append((m(i,0),))
for j in range(1,k+2):
    C.append((-m(0,j),))
for i in range(1,n+1):
    for j in range(1,k+2):
        C.extend(((-m(i-1,j),m(i,j)),(-i,-m(i-1,j-1),m(i,j))))
C.append((-m(n,k+1),))
if str(f).startswith('furini'):
    # Vertex transitivity: at least one removal is needed, so choose one to be vertex 0.
    C.append((1,))
cuts=set()
started=time.monotonic()
for t in range(250):
    with p.open('w') as g:
        g.write(f'p cnf {m(n,k+1)} {len(C)+len(cuts)}\n')
        g.writelines(' '.join(map(str,c))+' 0\n' for c in C)
        g.writelines(' '.join(map(str,c))+' 0\n' for c in cuts)
    solv=run(['./cadical','-q','-t','20',str(p)],capture_output=True,text=True)
    if solv.returncode!=10:
        print(f,'solver status',solv.returncode,'iterations',t,'clauses',len(cuts),'seconds',round(time.monotonic()-started,2),flush=True)
        break
    rem={int(x) for line in solv.stdout.splitlines() if line.startswith('v ') for x in line.split()[1:] if 0<int(x)<=n}
    assert len(rem)<=k
    new=run(['./cutind','800',*map(str,sorted(rem))],input='\n'.join(rows),capture_output=True,text=True,check=True)
    if not new.stdout:
        I=[i for i in range(n) if i+1 not in rem]
        Path('r314-67-del.matrix').write_text('\n'.join(''.join(rows[i][j] for j in I) for i in I)+'\n')
        print(f,'hit',sorted(rem),'iterations',t,'clauses',len(cuts),flush=True)
        break
    for line in new.stdout.splitlines():
        cuts.add(tuple(map(int,line.split()[:-1])))
    if t%25==24:print(f,'running',t+1,len(cuts),flush=True)
else: print(f,'hit iteration cap',len(cuts),flush=True)
