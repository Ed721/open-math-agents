from functools import lru_cache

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
