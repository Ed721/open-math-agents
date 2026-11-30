from collections import Counter
from itertools import combinations
import sys

adj = [int(line.strip()[::-1], 2) for line in open(sys.argv[1])]
n = len(adj)
all_vertices = (1 << n) - 1
full = sum(1 << v for v, mask in enumerate(adj) if mask.bit_count() == 13)
low = all_vertices ^ full
old_edges = [(u, v) for u, v in combinations(range(n), 2) if adj[u] >> v & 1]

def independent(left, size, chosen=0):
    if size == 0:
        yield chosen
        return
    while left.bit_count() >= size:
        v = left & -left
        left ^= v
        yield from independent(left & ~adj[v.bit_length()-1], size-1, chosen | v)

all_13=list(independent(all_vertices,13))
for number in (1,):
    possible=[]
    for omitted in combinations(range(n),number):
        omitted_mask=sum(1<<v for v in omitted)
        slack=[13-(N&~omitted_mask).bit_count() for N in adj]
        active=sum(1<<v for v in range(n) if v not in omitted and slack[v]>0)
        capped=sum(1<<v for v in range(n) if v not in omitted and slack[v]<number+1)
        for I in all_13:
            if I&omitted_mask:
                continue
            trace=I&active
            if not trace or (trace.bit_count()==1 and trace&capped):
                break
        else:
            possible.append(omitted)
    print(number,len(possible),possible[:20])

def bits(mask):
    while mask:
        b=mask&-mask
        mask^=b
        yield b.bit_length()-1

def stop_pairs(active,residual):
    return [1<<u | 1<<v for u,v in combinations(bits(active),2)
            if not adj[u]>>v&1 and not residual[u]&residual[v]]

def stop_triangles(multiple,residual):
    return [1<<u | 1<<v | 1<<w for u,v,w in combinations(bits(multiple),3)
            if not (adj[u]>>v&1 or adj[v]>>w&1 or adj[u]>>w&1)
            and not residual[u]&residual[v]&residual[w]]

def sat_split(clauses):
    if any(not c for c in clauses):
        return False
    if not clauses:
        return True
    a=min(clauses,key=len)[0]
    for value in (a,-a):
        if sat_split([tuple(u for u in c if u!=-value) for c in clauses if value not in c]):
            return True
    return False

def odd_cycle(masks):
    from collections import deque
    near = [set() for _ in range(n)]
    for m in masks:
        if m.bit_count()==2:
            a,b=bits(m)
            near[a].add(b)
            near[b].add(a)
    for root in range(n):
        queue=deque([root])
        paths={root:[root]}
        while queue:
            v=queue.popleft()
            for w in sorted(near[v]):
                if w not in paths:
                    paths[w]=paths[v]+[w]
                    queue.append(w)
                elif len(paths[v])%2==len(paths[w])%2:
                    i=0
                    while paths[v][i]==paths[w][i]:
                        i+=1
                    return paths[v][i-1:]+paths[w][i:][::-1]
    return None

for u in (20,44,51):
    residual=[N&~(1<<u) for N in adj]
    slack=[13-N.bit_count() if v!=u else 0 for v,N in enumerate(residual)]
    active=sum(1<<v for v in range(n) if slack[v]>=1)
    multiple=sum(1<<v for v in range(n) if slack[v]>=2)
    stoppers=stop_pairs(active,residual)+stop_triangles(multiple,residual)
    required={I&active for I in all_13 if not I>>u&1}
    immutable=sorted(I for I in required if not any(I&s==s for s in stoppers))
    scarce=[I for I in immutable if not I&multiple]
    print('omission',u,'immutable masks',len(immutable),'min capacity',min(sum(slack[v] for v in bits(I)) for I in immutable),'scarce',len(scarce))
    clauses=[tuple(sign*(v+1) for v in bits(I)) for I in scarce for sign in (-1,1)]
    print('2-colourable',sat_split(clauses), 'odd cycle certificate:', odd_cycle(scarce))
