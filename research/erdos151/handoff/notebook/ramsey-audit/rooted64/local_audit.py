from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import argparse

def parse(code):
    n=ord(code[0])-63
    data=''.join(f'{ord(x)-63:06b}' for x in code[1:])
    A=[0]*n
    for bit,(u,v) in zip(data,((u,v) for v in range(n) for u in range(v))):
        if bit=='1':
            A[u]|=1<<v
            A[v]|=1<<u
    return tuple(A)

def indices(s):
    while s:
        q=s&-s
        yield q.bit_length()-1
        s^=q

def induced(A,s):
    use=list(indices(s))
    return tuple(sum(1<<i for i,u in enumerate(use) if (A[v]>>u)&1) for v in use)

def signature(A):
    degree=[row.bit_count() for row in A]
    return tuple(sorted((degree[u],tuple(sorted(degree[v] for v in indices(A[u])))) for u in range(len(A))))

@lru_cache(None)
def iso(A,B):
    n=len(A)
    degree=[x.bit_count() for x in A]
    other=[x.bit_count() for x in B]
    cand=[{r for r in range(n) if other[r]==degree[i]} for i in range(n)]
    def search(todo,chosen):
        if not todo:return True
        u=min(todo,key=lambda i:len(cand[i]))
        for v in cand[u]-set(chosen.values()):
            if all((A[u]>>s)&1==(B[v]>>t)&1 for s,t in chosen.items()):
                chosen[u]=v
                if search(todo-{u},chosen):return True
                del chosen[u]
        return False
    return search(set(range(n)),{})

def main():
    p=argparse.ArgumentParser()
    p.add_argument('candidates',type=Path)
    q=p.parse_args()
    catalog={8:defaultdict(set),9:defaultdict(set)}
    for n in (8,9):
        for c in Path(f'marked{n}.g6').read_text().splitlines():
            graph=parse(c)
            for mask in range(1<<n):
                view=induced(graph,mask)
                catalog[n][signature(view)].add(view)
    @lru_cache(None)
    def minimum(view):
        ident=signature(view)
        for n in (8,9):
            if any(iso(view,other) for other in catalog[n][ident]):
                return n
        return None
    seen=kept=0
    for l in q.candidates.read_text().splitlines():
        code=l.split()[0]
        A=parse(code)
        k=len(A)
        seen+=1
        order=[minimum(induced(A,row)) for row in A]
        if None in order:continue
        m=sum(row.bit_count() for row in A)//2
        for s in range(4,10):
            if any(x>p.bit_count()+s for x,p in zip(order,A)):continue
            if 4*k+3*s>64:continue
            e_max=64-s-sum(order)+m
            if e_max>=(s+1)//2:
                print(code,s,sum(order),m,e_max)
                kept+=1
    print('checked',seen,'kept',kept)
if __name__=='__main__':main()
