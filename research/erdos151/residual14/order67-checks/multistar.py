from itertools import permutations, product, combinations

def graph(code):
    n=ord(code[0])-63
    bits=''.join(f'{ord(char)-63:06b}' for char in code[1:])
    adj=[set() for _ in range(n)]
    for (i,j),c in zip(((i,j) for j in range(n) for i in range(j)),bits):
        if c=='1': adj[i].add(j);adj[j].add(i)
    return adj

def minimals(items):
    work=[]
    for x in sorted(set(items),key=int.bit_count):
        if all(y&x!=y for y in work):work.append(x)
    return work

def edgesets(A,vs):
    return [(x,y) for x,y in combinations(vs,2) if x in A[y]]

def precolors(A,vs):
    edges=edgesets(A,vs)
    triples=[(1<<vs.index(x),1<<vs.index(y)) for x,y in edges]
    for colors in range(1<<len(edges)):
        yield [s for s in range(1<<len(vs)) if all(bool(s&a)!=bool(s&b) or bool(s&a)!=bool((colors>>i)&1) for i,(a,b) in enumerate(triples))]

def acceptance():
    patterns=set()
    for code in ['G?`F`w','G?bF`w','G?rF`w']:
        A=graph(code)
        for r in range(8):
            if len(A[r])!=4:continue
            non=list(set(range(8))-{r}-A[r])
            vs=sorted(A[r])+non
            local={tuple(sorted({s&15 for s in allowed})) for allowed in precolors(A,vs)}
            for sol in local:
                pat=0
                for j in range(16):
                    if any(s&j==0 for s in sol):pat |= 1<<(16+j) # center edge color 1, equal bits j must be zero
                    if any((~s)&(~j)&15==0 for s in sol):pat |= 1<<j # center color 0, its zero bits must all 1
                patterns.add(pat)
    base=minimals(patterns)
    perms=set()
    for pat in base:
        for p in permutations(range(4)):
            val=0
            for t in range(32):
                old=(t&16)+sum(((t>>p[j])&1)<<j for j in range(4))
                if (pat>>old)&1:val|=1<<t
            perms.add(val)
    return minimals(perms)

def lifted(pat,ys,x,n):
    result=0
    for s in range(1<<n):
        t=((s>>x)&1)*16+sum(((s>>y)&1)<<j for j,y in enumerate(ys))
        if pat>>t&1:result|=1<<s
    return result

def check(code,leaves,pats):
    A=graph(code);n=len(A)
    outside=sorted(set(range(n))-set(leaves))
    perm=[sum(((t>>x)&1)<<i for i,x in enumerate(outside)) for t in range(1<<n)]
    central=[sum(1<<s for s,proj in enumerate(perm) if proj in set(good)) for good in precolors(A,outside)]
    alpha=[sorted(A[x]) for x in leaves]
    choices=[[lifted(pat,ys,x,n) for pat in pats] for ys,x in zip(alpha,leaves)]
    stats=[0,0]
    for i,c in enumerate(central):
        states=[c]
        for allowed in choices:
            states=minimals(old&new for old,new in product(states,allowed))
        stats[0 if min(states)==0 else 1]+=1
    print(code,leaves,alpha,'precolors obstruction/always extend',stats,flush=True)

if __name__=='__main__':
    pats=acceptance()
    print('minimal local patterns',len(pats),[p.bit_count() for p in pats],flush=True)
    check('I?`DF`YN?',(7,8,9),pats)
    check('I?`FBqsF_',(6,7,8),pats)
    check('I?`FBqsF_',(7,8,9),pats)
