from argparse import ArgumentParser
from collections import defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from local_audit import induced, indices, iso, parse, signature

def main():
    parser=ArgumentParser()
    parser.add_argument('input',type=Path)
    parser.add_argument('--minimum-mask',type=int,default=7)
    args=parser.parse_args()
    marked=defaultdict(set)
    for code in Path('marked8.g6').read_text().splitlines():
        L=parse(code)
        for mask in range(1<<8):
            S=induced(L,mask)
            marked[signature(S)].add(S)
    @cache
    def fits(A):
        return any(iso(A,L) for L in marked[signature(A)])
    total_valid=passed_pair=total_quadruples=actual_marked=0
    for line in args.input.read_text().splitlines():
        code=line.split()[0]
        U=parse(code)
        n=len(U)
        assert (n,sum(row.bit_count() for row in U)//2) in [(11,30),(12,38)]
        required=tuple(8-row.bit_count() for row in U)
        if any(d<0 or d>4 for d in required):continue
        allowed_vertices=sum(1<<i for i,d in enumerate(required) if d)
        old_triangle=[(1<<a)|(1<<b)|(1<<c) for a,b,c in combinations(range(n),3)
                      if ((U[a]>>b)&(U[a]>>c)&(U[b]>>c))&1]
        masks=[m for m in range(1<<n) if not m&~allowed_vertices
               and args.minimum_mask<=m.bit_count()<=7 and not any(m&t==t for t in old_triangle)]
        restrictions={}
        for m in masks:
            degrees={u:(U[u]&m).bit_count() for u in indices(m)}
            if all(degrees.values()):
                restrictions[m]=sum(1<<u for u,d in degrees.items() if d==1)
        masks=list(restrictions)
        def full_trace(u,pairs):
            old=list(indices(U[u]))
            rows=[sum(1<<i for i,x in enumerate(old) if (U[v]>>x)&1) for v in old]
            for ma,mb in pairs:
                both=bool(ma>>u&1 and mb>>u&1)
                for mask in (ma,mb):
                    if not (mask>>u)&1:continue
                    k=len(rows)
                    link=sum(1<<i for i,x in enumerate(old) if mask>>x&1)
                    if both:
                        link|=1<<(k+1)
                        both=False
                    elif k>len(old) and rows[k-1]>>k&1:
                        link|=1<<(k-1)
                    rows.append(link)
                    for i,x in enumerate(old):
                        if mask>>x&1:rows[i]|=1<<k
            return tuple(rows)
        masks=[m for m in masks if all(fits(full_trace(u,((m,0),))) for u in indices(m))]
        by_degree=defaultdict(list)
        for a,b in combinations_with_replacement(masks,2):
            c=a&b
            if not c or (restrictions[a]|restrictions[b])&~c:continue
            if any(U[v]&c for v in indices(c)):continue
            deg=tuple((a>>i&1)+(b>>i&1) for i in range(n))
            if any(d>t for d,t in zip(deg,required)):continue
            total_valid+=1
            pair=(a,b)
            if not all(fits(full_trace(u,(pair,))) for u in indices(a|b)):continue
            by_degree[deg].append(pair)
            passed_pair+=1
        test_vertices=sorted(range(n),key=lambda u:(required[u],u),reverse=True)
        for deg,P in by_degree.items():
            rest=tuple(d-p for d,p in zip(required,deg))
            for first in P:
                for second in by_degree.get(rest,[]):
                    if first>second:continue
                    total_quadruples+=1
                    if all(fits(full_trace(u,(first,second))) for u in test_vertices):
                        print('ALL_MARKED',code,first+second)
                        actual_marked+=1
    print('pair candidates',total_valid,'passing induced-link pair test',passed_pair,
          'joined quadruples',total_quadruples,'all marked',actual_marked)
if __name__=='__main__':main()
