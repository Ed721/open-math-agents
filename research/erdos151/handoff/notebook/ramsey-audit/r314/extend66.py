"""For the 66-vertex witness, test one-vertex extension and all one-for-two replacements."""
import argparse
from pathlib import Path
from subprocess import run

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('solver')
    args=parser.parse_args()
    rows=Path('kolodyazhny66.matrix').read_text().splitlines()
    n=len(rows)
    edges=[(i,j) for i in range(n) for j in range(i+1,n) if rows[i][j]=='1']
    neighbors=[{j for j in range(n) if rows[i][j]=='1'} for i in range(n)]
    ind={12:[],13:[]}
    for line in Path('ind66.dat').open():
        k,*vertices=map(int,line.split())
        ind[k].append(vertices)
    print('Independent set counts:',[(k,len(ss)) for k,ss in ind.items()],flush=True)
    ab=2*n+1

    def write_case(omit):
        deg=[len(a-{omit}) for a in neighbors]
        available=[i for i in range(n) if i!=omit and deg[i]<13]
        choices=set(available)
        count=1 if omit is None else 2
        c=[]
        for j in range(count):
            shift=1+j*n
            c.extend([-shift-i,-shift-k] for i,k in edges if i in choices and k in choices)
            c.extend([-shift-i] for i in range(n) if i not in choices)
            case13=[[shift+i for i in s if i in choices] for s in ind[13] if omit not in s]
            c.extend(set(map(tuple,case13)))
        if count==2:
            c.extend([-ab,-i-1,-i-1-n] for i in available)
            c.extend([-i-1,-i-1-n] for i in available if deg[i]==12)
            case12=set(tuple(i for i in s if i in choices) for s in ind[12] if omit not in s)
            c.extend([ab]+[i+1 for i in s]+[i+1+n for i in s] for s in case12)
        path=Path('extend66.cnf')
        with path.open('w') as f:
            f.write(f'p cnf {count*n+(count==2)} {len(c)}\n')
            f.writelines(' '.join(map(str,s))+' 0\n' for s in c)
        return path,available

    for omit in [None]+list(range(n)):
        path,available=write_case(omit)
        result=run([args.solver,'-q','-t','30',str(path)],capture_output=True,text=True)
        print('omit',omit,'choices',len(available),'exit',result.returncode,flush=True)
        if result.returncode==10:
            true={int(v) for line in result.stdout.splitlines() if line.startswith('v ') for v in line.split()[1:] if int(v)>0}
            old=[x for x in range(n) if omit!=x]
            order=len(old)+1+(omit is not None)
            adj=[['0']*order for _ in range(order)]
            for u,i in enumerate(old):
                for v,j in enumerate(old):
                    adj[u][v]=rows[i][j]
                for k in range(order-len(old)):
                    if i+1+n*k in true:
                        adj[u][len(old)+k]=adj[len(old)+k][u]='1'
            if ab in true and omit is not None:adj[-1][-2]=adj[-2][-1]='1'
            Path('r314-67.matrix').write_text('\n'.join(''.join(a) for a in adj)+'\n')
            return
        if result.returncode not in (0,20):print(result.stdout,result.stderr)
if __name__=='__main__':
    main()
