from itertools import combinations
from pathlib import Path
s=Path('kolodyazhny66.matrix').read_text().splitlines()
n=len(s)
k=14
C=[(-u-1,-v-1) for u,v in combinations(range(n),2) if s[u][v]=='1']
def v(i,j):return n+i*k+j
for j in range(1,k+1):
    C.append((-v(0,j),))
for i in range(1,n+1):
    for j in range(1,k+1):
        x,y=v(i-1,j),v(i,j)
        if j==1:
            C.extend(((-x,y),(-i,y),(-y,x,i)))
        else:
            z=v(i-1,j-1)
            C.extend(((-x,y),(-i,-z,y),(-y,x,i),(-y,x,z)))
C.append((v(n,k),))
Path('witnessSAT.cnf').write_text(f'p cnf {v(n,k)} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C))
