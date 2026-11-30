"""Test type-dependent colorings when the complement of a deletion set is triangle-free."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from subprocess import run
import sys

def decode(s):
    n=ord(s[0])-63
    bits=''.join(f'{ord(c)-63:06b}' for c in s[1:])
    return n, {(u,v) for (u,v),b in zip(((i,j) for j in range(n) for i in range(j)),bits) if b=='1'}

def census(n, edges, tri):
    full=(1<<n)-1
    masks=[m for m in range(1<<n) if all(m&t!=t for t in tri)]
    ev=sum(([a,b] for a,b in ()),[])
    rv={e:i for i,e in enumerate(sorted(edges),1)}
    nextvar=len(rv)+1
    spokes={}
    for m in masks:
        for x in range(n):
            if m>>x&1:
                spokes[m,x]=nextvar; nextvar+=1
    clauses=[]
    def add_nae(vars):
        clauses.extend([vars,[-v for v in vars]])
    for t in tri:
        add_nae([v for (x,y),v in rv.items() if t>>x&1 and t>>y&1])
    for m in masks:
        for (i,j),v in rv.items():
            if m>>i&1 and m>>j&1:
                add_nae([v,spokes[m,i],spokes[m,j]])
    edge_masks=[1<<x|1<<y for (x,y) in edges]
    indep=[all(t&e!=e for e in edge_masks) for t in range(1<<n)]
    for a,b in combinations_with_replacement(masks,2):
        both=a&b
        if not indep[both]: continue
        for r in range(n):
            if both >> r & 1:
                clauses.append(list(set([-spokes[a,r],-spokes[b,r]])))
    inp=f'p cnf {nextvar-1} {len(clauses)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in clauses)
    res=run([sys.argv[1],'-q'],input=inp,text=True,capture_output=True)
    assert res.returncode in (10,20),res
    return res.returncode==10

def main():
    counts=[0,0,0]
    for code in Path(sys.argv[2]).read_text().splitlines():
        n,edges=decode(code)
        def clique(vs):
            return all(e in edges for e in combinations(sorted(vs),2))
        if any(clique(q) for q in combinations(range(n),4)): continue
        tris=[q for q in combinations(range(n),3) if clique(q)]
        if not tris: continue
        # All triangles through one vertex have the explicit common-neighbor coloring.
        if set.intersection(*(set(t) for t in tris)):continue
        counts[0]+=1
        yes=census(n,edges,[sum(1<<v for v in q) for q in tris])
        counts[1+int(yes)]+=1
        if not yes: print('no rooted universal coloring',code,len(edges),len(tris),flush=True)
    print('tested, unresolved, certified',counts)
if __name__=='__main__':main()
