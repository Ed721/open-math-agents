"""Look for a 67-vertex witness by replacing a fixed pair of old vertices with three new vertices."""
from itertools import combinations
from pathlib import Path
from subprocess import run

def find_independent(neighbors, left, k):
    if k == 0:
        return []
    while left.bit_count() >= k:
        first = left & -left
        left ^= first
        v=first.bit_length()-1
        witness=find_independent(neighbors,left&~neighbors[v],k-1)
        if witness is not None:
            return [v,*witness]
    return None

def main():
    adj=Path('kolodyazhny66.matrix').read_text().splitlines()
    n=len(adj)
    masks=[sum(1<<i for i,p in enumerate(s) if p=='1') for s in adj]
    edges=[(i,j) for i in range(n) for j in range(i+1,n) if adj[i][j]=='1']
    full=(1<<n)-1
    I={12:[],13:[]}
    for line in Path('ind66.dat').open():
        k,*S=map(int,line.split())
        I[k].append(sum(1<<v for v in S))
    p=Path('replace_two.cnf')

    def bits(s):
        while s:
            b=s&-s
            s^=b
            yield b.bit_length()-1

    def tight_obligations(family, omit, available):
        projected={s&available for s in family if not s&omit}
        if 0 in projected:return [0]
        ordered=sorted(projected,key=int.bit_count)
        kept=[]
        # Small implication scan. The cap avoids quadratic cost for deep antichains.
        for s in ordered:
            if not any(s&t==t for t in kept[:160]):
                kept.append(s)
        return kept

    omits=[(i,j) for i,j in combinations(range(n),2)]
    # Prefer pairs that expose the most possible old endpoints for attachment.
    omits.sort(key=lambda P:(-sum(d.bit_count()-(d&((1<<P[0])|(1<<P[1]))).bit_count()<13 for i,d in enumerate(masks) if i not in P),P))
    for u,v in omits[:48]:
        omit=(1<<u)|(1<<v)
        D=[(m&~omit).bit_count() for m in masks]
        A=sum(1<<i for i in range(n) if i not in (u,v) and D[i]<13)
        avail=list(bits(A))
        hits12=tight_obligations(I[12],omit,A)
        hits13=tight_obligations(I[13],omit,A)
        if hits13==[0]:
            print(u,v,'no single extension',flush=True)
            continue
        rootPairs=list(combinations(range(3),2))
        for rootEdgeCount in (2,1,0):
            rootEdges=set(rootPairs[:rootEdgeCount])
            constraints=[]
            for ix in range(3):
                shift=1+n*ix
                constraints.extend((-shift-i,-shift-j) for i,j in edges if (A>>i)&(A>>j)&1)
                constraints.extend((-shift-i,) for i in range(n) if not (A>>i)&1)
                constraints.extend(tuple(shift+x for x in bits(s)) for s in hits13)
            for i in avail:
                if D[i]==11:
                    constraints.append(tuple(-1-n*k-i for k in range(3)))
            for a,b in rootPairs:
                constraints.extend((-1-n*a-i,-1-n*b-i) for i in avail if D[i]==12 or (a,b) in rootEdges)
                if (a,b) not in rootEdges:
                    constraints.extend(tuple(1+n*k+i for k in (a,b) for i in bits(s)) for s in hits12)
            for cut in range(500):
                with p.open('w') as f:
                    f.write(f'p cnf {3*n} {len(constraints)}\n')
                    f.writelines(' '.join(map(str,c))+' 0\n' for c in constraints)
                run_result=run(['./cadical','-q','-t','6',str(p)],capture_output=True,text=True)
                if run_result.returncode!=10:
                    print(u,v,'new edges',rootEdgeCount,'exit',run_result.returncode,'cuts',cut,flush=True)
                    break
                true={int(x)-1 for line in run_result.stdout.splitlines() if line.startswith('v ') for x in line.split()[1:] if int(x)>0}
                spoke=[sum(1<<i for i in avail if n*k+i in true) for k in range(3)]
                if not rootEdgeCount:
                    witness=find_independent(masks,full&~(omit|spoke[0]|spoke[1]|spoke[2]),11)
                    if witness is not None:
                        constraints.append(tuple(1+n*k+i for k in range(3) for i in witness if (A>>i)&1))
                        continue
                old=[i for i in range(n) if i not in (u,v)]
                matrix=[['0']*67 for _ in range(67)]
                for i,x in enumerate(old):
                    for j,y in enumerate(old):
                        matrix[i][j]=adj[x][y]
                    for k in range(3):
                        if (spoke[k]>>x)&1:
                            matrix[i][64+k]=matrix[64+k][i]='1'
                for a,b in rootEdges:matrix[64+a][64+b]=matrix[64+b][64+a]='1'
                Path('r314-67.matrix').write_text('\n'.join(''.join(row) for row in matrix)+'\n')
                print(u,v,'new edges',rootEdgeCount,'SAT verified model',(u,v),flush=True)
                return
            else:
                print(u,v,'new edges',rootEdgeCount,'reached cut cap',flush=True)
if __name__=='__main__':
    main()
