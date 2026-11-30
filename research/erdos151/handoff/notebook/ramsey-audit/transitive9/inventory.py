"""Replay local orbit inventories for the two rank-3/4 links.

Adapted from Ed's local stabilizer-orbit enumeration.
"""
from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from fractions import Fraction

def graph(code):
    n=ord(code[0])-63
    L=[set() for _ in range(n)]
    data=''.join(f'{ord(c)-63:06b}' for c in code[1:])
    for (i,j),b in zip(((i,j) for j in range(n) for i in range(j)),data):
        if b=='1':
            L[i].add(j)
            L[j].add(i)
    return L
def automs(L):
    group=defaultdict(list)
    for i in range(len(L)):group[(len(L[i]),tuple(sorted(len(L[j]) for j in L[i])))].append(i)
    blocks=list(group.values());n=len(L);E=[(i,j) for i in range(n) for j in L[i] if i<j]
    for imgs in product(*[permutations(block) for block in blocks]):
        p=list(range(n))
        for block,im in zip(blocks,imgs):
            for i,j in zip(block,im):p[i]=j
        if all(p[j] in L[p[i]] for i,j in E):yield tuple(p)
def subgroups(A):
    idx={a:i for i,a in enumerate(A)};idn=idx[tuple(range(len(A[0])))]
    mul=[[idx[tuple(a[j] for j in b)] for b in A] for a in A];sub={frozenset([idn])};stack=list(sub)
    while stack:
        G=stack.pop()
        for g in range(len(A)):
            if g in G:continue
            H=set(G);front=[g]
            while front:
                x=front.pop()
                if x in H: continue
                H.add(x);front.extend(mul[x][y] for y in [*G,g])
            K=frozenset(H)
            if K not in sub:sub.add(K);stack.append(K)
    return [[A[i] for i in h] for h in sub]
def orbs(S,H):return list(sorted({tuple(sorted({tuple(h[i] for i in x) for h in H})) for x in S}))
def invs(opts):
    if not opts:yield {};return
    u=min(opts)
    for v in opts[u]:
        if v not in opts:continue
        if v==u:
            for s in invs({a:b for a,b in opts.items() if a!=u}):yield {u:u,**s}
        else:
            for s in invs({a:b for a,b in opts.items() if a not in (u,v)}):yield {u:v,v:u,**s}
def test(code):
    L=graph(code);n=len(L);A=list(automs(L))
    summary=Counter(); inventories=Counter()
    for H in subgroups(A):
        V=orbs([(i,) for i in range(n)],H); E=orbs([(i,j) for i,row in enumerate(L) for j in row],H)
        vi={i:k for k,orb in enumerate(V) for (i,) in orb};ei={e:k for k,orb in enumerate(E) for e in orb}
        F=[(vi[orb[0][0]],vi[orb[0][1]]) for orb in E]
        rev=[ei[j,i] for orb in E for i,j in orb[:1]]
        opts={i:[j for j,w in enumerate(V) if len(w)==len(v) and len(L[w[0][0]])==len(L[v[0][0]])] for i,v in enumerate(V)}
        WE=range(len(E))
        for s in invs(opts):
            cls=[min(u,s[u]) for u in range(len(V))];ids=sorted(set(cls));cls=[ids.index(i) for i in cls]
            tabs={}
            a_side=set(L[8])
            labels=[]
            for i,orb in enumerate(V):
                src,dst=orb[0][0],V[s[i]][0][0]
                labels.append('M' if src==8 else ('X' if dst in a_side else 'O') if src in a_side else ('I' if dst in a_side else 'Z'))
            aa=sum(len(v) for i,v in enumerate(V) if labels[i]=='X')

            for f,(x,y) in enumerate(F):
                for g,(z,u) in enumerate(F):
                    if s[y]!=z or len(E[f])!=len(E[g]):continue
                    for h,(v,w) in enumerate(F):
                        if s[u]!=v or s[w]!=x or len(E[h])!=len(E[f]):continue
                        rotation=[(f,g),(g,h),(h,f),(rev[f],rev[h]),(rev[h],rev[g]),(rev[g],rev[f])]
                        if len(set(rotation))!=len(dict(rotation)):continue
                        block=frozenset(dict(rotation))
                        pat=sum(1<<p for p in {cls[x],cls[y],cls[u]})
                        typ=''.join(sorted(labels[k].replace('I','Y').replace('O','Y') for k in (x,y,u)))
                        tabs[block,pat]=typ
            options=[[] for orb in E]
            for (block,pat),typ in tabs.items():
                mask=sum(1<<p for p in block)
                for e in block:options[e].append((mask,pat,typ,sum(len(E[e]) for e in block)))
            def go(left,inventory):
                if not left:
                    key=(len(H),aa)
                    summary[key]+=1
                    inventories[aa,tuple(sorted((t,Fraction(w,6)) for t,w in inventory.items()))]+=1
                    return
                op=min(([p for p in options[e] if p[0]&left==p[0]] for e in WE if left>>e&1),key=len)
                for mask,pat,typ,weight in op:
                    child=inventory.copy()
                    child[typ]+=weight
                    go(left^mask,child)
            go((1<<len(E))-1,Counter())
    expected = {
        (0, (('MYY', Fraction(2)), ('YYY', Fraction(8, 3)))),
        (2, (('MXY', Fraction(2)), ('XZZ', Fraction(1)),
             ('YYY', Fraction(2, 3)), ('YYZ', Fraction(1)))),
    }
    assert set(inventories) == expected, inventories
    print(code,'counts',sorted(summary.items()),flush=True)
    for row,count in sorted(inventories.items()):
        a,counts=row
        print('AA',a,'inventory',[(t,str(y)) for t,y in counts],'systems',count)
    return Counter({a:sum(c for (a2,_),c in inventories.items() if a==a2) for a,_ in inventories})

if __name__=='__main__':
    assert test('H?q`qjo')=={0:14,2:8}
    assert test('H?opuJo')=={0:61,2:16}
