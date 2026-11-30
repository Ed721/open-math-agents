from itertools import combinations, product
from subprocess import run,PIPE,TimeoutExpired
from collections import defaultdict
import random,os,sys
D='/tmp/ed151-covered'
SOLVER=D+'/solver/usr/bin/cadical'
def solve(n,B,k,tag=''):
    B={tuple(sorted(e)) for e in B}
    nb=[set() for _ in range(n)]
    for i,j in B: nb[i].add(j);nb[j].add(i)
    if any(nb[i]&nb[j] for i,j in B):return
    # Consider all potential added edges; edges closing a bare wedge are impossible.
    E={p:i+1 for i,p in enumerate(e for e in combinations(range(n),2)
                                 if e not in B and not nb[e[0]]&nb[e[1]])}
    paths=[(i,j,k) for i,j in B for k in range(n) if i!=k!=j
           and tuple(sorted((i,k))) in E and tuple(sorted((j,k))) in E]
    c=[[-E[tuple(sorted((i,k)))],-E[tuple(sorted((j,k)))]] for i,j,k in paths]
    base=len(E)
    edgetr=defaultdict(list);T={}
    for t in combinations(range(n),3):
        e=tuple(combinations(t,2))
        if not all(p in E for p in e): continue
        base+=1;T[t]=base
        for p in e:
            edgetr[p].append(base)
            c.append([-base,E[p]])
        c.append([base]+[-E[p] for p in e])
    for p,e in E.items():c.append([-e]+edgetr[p])
    for K in combinations(range(n),4):
        p=tuple(combinations(K,2))
        if all(e in E for e in p): c.append([-E[e] for e in p])
    def independent(I):return all(not (nb[i]&set(I)) for i in I)
    witness=defaultdict(list)
    for I in combinations(range(n),k):
        if not independent(I):continue
        if len(set(I).union(*(nb[i] for i in I)))<n:continue
        base+=1
        for i in I:witness[i].append(base)
        for p in combinations(I,2):
            if p in E:c.append([-base,-E[p]])
    if any(not witness[i] for i in range(n)):return
    for i in range(n):c.append(witness[i])
    for r in range(1,k):
        for I in combinations(range(n),r):
            if not independent(I):continue
            missing=set(range(n))-set(I).union(*(nb[i] for i in I))
            ext=[]
            for v in missing:
                prohib=[E[tuple(sorted((i,v)))] for i in I if tuple(sorted((i,v))) in E]
                if not prohib:
                    break
                base+=1
                ext.append(base)
                for w in prohib:c.append([-base,-w])
            else:
                c.append([E[p] for p in combinations(I,2) if p in E]+ext)
    found=False
    for I in combinations(range(n),k+1):
        if not independent(I):continue
        found=True
        q=[T[t] for t in combinations(I,3) if t in T]
        if not q:return
        c.append(q)
    if not found:return
    with open(D+'/well.cnf','w') as f:
        f.write(f'p cnf {base} {len(c)}\n')
        for q in c: f.write(' '.join(map(str,q))+' 0\n')
    try:r=run([SOLVER,'-q',D+'/well.cnf'],stdout=PIPE,text=True,timeout=6)
    except TimeoutExpired:
        print('timeout',n,k,tag,flush=True)
        return
    if r.returncode==10:
        chosen=set(map(int,' '.join(line[1:] for line in r.stdout.splitlines() if line.startswith('v ')).split()))
        A=[e for e in E if E[e] in chosen]
        print('SAT',n,k,tag,'bare',sorted(B),'added',A,flush=True)
        with open(D+'/well-witness.txt','w') as f:f.write(repr((n,k,sorted(B),A))+'\n')
        raise SystemExit()
    if sys.argv[-1]=='verbose':print('unsat',n,k,tag,flush=True)
def cycle(m,h=0):return [(h+i,h+(i+1)%m) for i in range(m)]
def completebip(a,b,h=0):return [(h+i,h+a+j) for i in range(a) for j in range(b)]
def path(m,h=0):return [(h+i,h+i+1) for i in range(m-1)]
if sys.argv[1]=='cycles':
    for n in range(9,19):
        for k in range((n+2)//3,n//2):
            solve(n,cycle(n),k,'cycle')
            solve(n,path(n),k,'path')
    for a,b in product(range(4,9),repeat=2):
        n=a+b
        for k in range((a+2)//3+(b+2)//3,a//2+b//2):
            solve(n,cycle(a)+cycle(b,a),k,'twocy')
    for n in range(9,18):
        # Partition into small complete bipartite components.
        def rec(h,ls,E):
            if h==n:
                for k in range(sum(a for a,b in ls),sum(b for a,b in ls)):
                    solve(n,E,k,str(ls))
                return
            for a in range(1,4):
                for b in range(a,5):
                    if h+a+b<=n and (not ls or (a,b)>=ls[-1]):
                        rec(h+a+b,ls+[(a,b)],E+completebip(a,b,h))
        rec(0,[],[])
else:
    random.seed(182)
    for t in range(1200):
        n=random.choice(range(10,17))
        N=[set() for _ in range(n)]
        order=list(combinations(range(n),2));random.shuffle(order)
        m=random.randrange(n-3,2*n)
        B=[]
        for i,j in order:
            if len(B)==m: break
            if N[i]&N[j]:continue
            N[i].add(j);N[j].add(i);B.append((i,j))
        if not all(N):continue
        for k in range(3,min(8,n)):
            solve(n,B,k,'rnd'+str(t))
