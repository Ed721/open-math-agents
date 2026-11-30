from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import json
from linkscan import decode,color_masks

def graph(code):
    n,edges=decode(code)
    A=[set() for _ in range(n)]
    for u,v in edges:
        A[u].add(v)
        A[v].add(u)
    return A

def listed(a):
    while a:
        lo=a&-a
        yield lo.bit_length()-1
        a^=lo

def proj(A,r):
    C=sorted(A[r])
    old=sorted(set(range(len(A)))-{r})
    edges=[(u,v) for u in old for v in A[u] if u<v and v!=r]
    lim,one=color_masks(len(edges))
    zero=[lim^b for b in one]
    permitted=[0]*(1<<len(C))
    for spoke in range(1<<len(old)):
        color=sum(((spoke>>i)&1)<<v for i,v in enumerate(old))
        good=lim
        for i,(a,b) in enumerate(edges):
            x,y=(color>>a)&1,(color>>b)&1
            if x==y:
                good&=zero[i] if x else one[i]
        projection=sum(((color>>v)&1)<<i for i,v in enumerate(C))
        permitted[projection]|=good
    all_ok=0
    for z in permitted:
        all_ok|=z
    if all_ok!=lim:
        return (0,)
    # Uniform spokes on the shared vertices can always be extended across uv;
    # remove the old precolors permitting one uniform assignment.
    pending=lim&~(permitted[0]|permitted[-1])
    if not pending:
        return ()
    sets=[(pending,0)]
    for j,accept in enumerate(permitted[1:-1],1):
        nxt=[]
        for old,poss in sets:
            yes=old&accept
            no=old^yes
            if no:nxt.append((no,poss))
            if yes:nxt.append((yes,poss|1<<j))
        sets=nxt
    minimal=[]
    for family in sorted({poss for _,poss in sets},key=int.bit_count):
        if all(x&family!=x for x in minimal):
            minimal.append(family)
    return tuple(minimal)

def transform_permutation(s,d,p):
    out=0
    for old in listed(s):
        new=sum(((old>>p[v])&1)<<v for v in range(d))
        out|=1<<new
    return out

@lru_cache(None)
def bad_pair(left,right,d):
    if left==(0,) or right==(0,):return True
    if not left or not right:return False
    full=(1<<d)-1
    for s in left:
        for t in right:
            if all((a&b) and (a|b)!=full for a in listed(s) for b in listed(t)):
                return True
    return False

def main():
    codes=sum([Path(f'marked{n}.g6').read_text().splitlines() for n in (8,9)],[])
    A=[graph(code) for code in codes]
    data={}
    degree=Counter()
    for i,L in enumerate(A):
        for r in range(len(L)):
            C=sorted(L[r])
            data[i,r]=(C,tuple(len(L[c]) for c in C),proj(L,r))
            degree[len(C)]+=1
    print('positions',degree,'projection multiplicities',Counter(len(t[2]) for t in data.values()),flush=True)
    buckets=defaultdict(list)
    for x,(cs,degs,fam) in data.items():
        buckets[len(cs)].append(x)
    all_pairs=defaultdict(list)
    project_pairs=defaultdict(list)
    for i,(x,(cs,degs,fam)) in enumerate(data.items()):
        d=len(cs)
        for y in buckets[d]:
            if y<x:continue
            ys,other,second=data[y]
            good_project=[]
            has_degree=False
            for p in permutations(range(d)):
                if any(degs[j]+other[p[j]]>9 for j in range(d)):continue
                has_degree=True
                second_mapped=tuple(sorted(transform_permutation(s,d,p) for s in second))
                if bad_pair(fam,second_mapped,d):
                    good_project.append(p)
            if has_degree:
                all_pairs[x].append(y)
                if x!=y:all_pairs[y].append(x)
            if good_project:
                for p in good_project:
                    project_pairs[x].append((y,p))
                    if x!=y:project_pairs[y].append((x,tuple(p.index(j) for j in range(d))))
    for title,ee in [('degree',all_pairs),('two-root',project_pairs)]:
        links=set(range(len(codes)))
        print(title,'configured pairs',sum(len(xs) for xs in ee.values()),flush=True)
        while True:
            old=set(links)
            for i in old:
                for r in range(len(A[i])):
                    matches=ee[i,r]
                    if title=='two-root':matches=[val[0] for val in matches]
                    if not any(j in old for j,s in matches):
                        links.remove(i)
                        break
            print(title,Counter((len(A[i]),sum(len(x) for x in A[i])//2) for i in links),flush=True)
            if old==links:break
        Path(f'{title}-surviving.g6').write_text('\n'.join(codes[i] for i in sorted(links))+'\n')
    # Represent each ordered gluing as (opposite link id, opposite root position, shared permutation).
    Path('pairs.json').write_text(json.dumps({'codes':codes,'pairs':[[list(x),ys] for x,ys in project_pairs.items()]}))
if __name__=='__main__':main()
