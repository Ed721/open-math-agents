"""Transparent independent replay of the final three-leaf extension."""
import json
from itertools import combinations,product
from functools import cache
from pathlib import Path
from pairs import graph

def color_families(adj, vertices, keep):
    edges=[(i,j) for i,j in combinations(vertices,2) if i in adj[j]]
    shifts={u:i for i,u in enumerate(vertices)}
    projected=[sum((s>>shifts[v]&1)<<i for i,v in enumerate(keep)) for s in range(1<<len(vertices))]
    permitted=[]
    for spokes in range(1<<len(vertices)):
        red=blue=0
        for i,(u,v) in enumerate(edges):
            first,second=(spokes>>shifts[u])&1,(spokes>>shifts[v])&1
            if first==second:
                if first:blue|=1<<i
                else:red|=1<<i
        permitted.append((red,blue,projected[spokes]))
    return {frozenset(v for red,blue,v in permitted if (old&red)==red and not old&blue)
            for old in range(1<<len(edges))}

def main():
    source=json.loads(Path('triangle-independent9-pairs.json').read_text())
    codes=source['codes']
    A=[graph(c) for c in codes]
    x=codes.index('H?q'+chr(96)+'qjo')
    leaves=[4,5,8]
    old=sorted(set(range(9))-set(leaves))
    assert all(v not in A[x][u] for u,v in combinations(leaves,2))
    T={tuple(r):alternatives for r,alternatives in source['pairs']}
    @cache
    def leaf(j,r):
        outside=sorted(set(range(8))-{r})
        overlap=sorted(A[j][r])
        d=len(overlap)
        mask=(1<<d)-1
        families=color_families(A[j],outside,overlap)
        return {frozenset((h<<d)|s for h in (0,1) for s in range(1<<d)
                          if any((h==1 and (s&t)==0) or (h==0 and (s|t)==mask) for t in family))
                for family in families}
    depths=[]
    center={frozenset(s for s in range(1<<9) if sum((s>>r&1)<<i for i,r in enumerate(old)) in colors)
            for colors in color_families(A[x],old,old)}
    depths.append(len(center))
    def tight(states):
        keep=[]
        for state in sorted(set(states),key=len):
            if not any(k<=state for k in keep):
                keep.append(state)
        return keep
    states=tight(center)
    for u in leaves:
        common=sorted(A[x][u])
        d=len(common)
        all_masks=set()
        for (j,r),p in T[x,u]:
            assert len(A[j])==8
            for good in leaf(j,r):
                all_masks.add(frozenset(s for s in range(1<<9) if (sum((s>>v&1)<<p[i] for i,v in enumerate(common)) | ((s>>u&1)<<d)) in good))
        assert all_masks
        depths.append(len(all_masks))
        after=set()
        for first,second in product(states,tight(all_masks)):
            overlap=first&second
            assert overlap
            after.add(overlap)
        states=tight(after)
    print('verified universal extension, family sizes',depths,'last distinct states',len(states))
if __name__=='__main__':main()
