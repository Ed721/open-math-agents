from argparse import ArgumentParser
from collections import defaultdict
from itertools import combinations,combinations_with_replacement
from pathlib import Path
from local_audit import induced,indices,iso,parse,signature

def main():
    parser=ArgumentParser()
    parser.add_argument('input',type=Path)
    parser.add_argument('--minimum-mask',type=int,default=7)
    args=parser.parse_args()
    marked=defaultdict(list)
    for code in Path('marked8.g6').read_text().splitlines():
        adj=parse(code)
        marked[signature(adj)].append((code,adj))
    viable=[]
    for line in args.input.read_text().splitlines():
        code=line.split()[0]
        U=parse(code)
        n=len(U)
        assert (n,sum(row.bit_count() for row in U)//2) in [(11,30),(12,38)]
        targets=tuple(8-row.bit_count() for row in U)
        old_triangle=[(1<<a)|(1<<b)|(1<<c) for a,b,c in combinations(range(n),3)
                      if ((U[a]>>b)&(U[a]>>c)&(U[b]>>c))&1]
        valid_masks=[m for m in range(1<<n) if args.minimum_mask<=m.bit_count()<=7 and not any(m&t==t for t in old_triangle)]
        pair_by_degrees=defaultdict(list)
        for a,b in combinations_with_replacement(valid_masks,2):
            c=a&b
            if any(U[v]&c for v in indices(c)):continue
            deg=tuple((a>>i&1)+(b>>i&1) for i in range(n))
            if any(d>t for d,t in zip(deg,targets)):continue
            pair_by_degrees[deg].append((a,b))
        for desc,choices in pair_by_degrees.items():
            complimentary=tuple(t-d for d,t in zip(desc,targets))
            for first in choices:
                for second in pair_by_degrees.get(complimentary,[]):
                    if first>second:continue
                    masks=first+second
                    G=list(U)+[0]*4
                    for i,m in enumerate(masks):
                        G[n+i]=m|(1<<(n+(i^1)))
                        for j in indices(m):G[j]|=1<<(n+i)
                    unmarked=[]
                    for u in range(n):
                        assert G[u].bit_count()==8
                        L=induced(G,G[u])
                        if not any(iso(L,X) for _,X in marked[signature(L)]):
                            unmarked.append(u)
                    if not unmarked:print(code,masks,'all U links marked')
                    else:print(code,masks,'unmarked at U vertices',unmarked)
                    viable.append((code,masks))
    print('feasible attachment quadruples before final link check',len(viable))
if __name__=='__main__':main()
