"""Expand terminal lattice cores and certify all ordinary finite palettes."""
from itertools import combinations
from collections import Counter
from math import gcd
from pathlib import Path
from subprocess import run
import json
import sys


def reduce(v, rows):
    v=list(v)
    for row in rows:
        pivot=next(i for i,x in enumerate(row) if x)
        q=v[pivot]//row[pivot]
        for i,x in enumerate(row):
            v[i]-=q*x
    return tuple(v)


def coordinates(m, rows, mask, order):
    zero=(0,)*m
    unit=[tuple(int(i==j) for j in range(m))for i in range(m)]
    gens=[reduce(unit[i],rows) for i in range(m) if mask>>i&1]

    def add(a,b):
        return reduce((x+y for x,y in zip(a,b)),rows)

    group={zero}
    stack=[zero]
    while stack:
        a=stack.pop()
        for b in gens:
            c=add(a,b)
            if c in group:
                continue
            group.add(c)
            stack.append(c)
        assert len(group)<=order
    assert len(group)==order
    for g in group:
        idx={}
        a=zero
        while a not in idx:
            idx[a]=len(idx)
            a=add(a,g)
        if len(idx)==order:
            return tuple(idx[g] for g in gens)
    raise ValueError('claimed group is not cyclic')


def audit_terminal(m, rows):
    previous = -1
    for i, row in enumerate(rows):
        pivot = next(j for j, x in enumerate(row) if x)
        assert pivot > previous and row[pivot] > 0
        assert all(0 <= upper[pivot] < row[pivot] for upper in rows[:i])
        previous = pivot
    literals = [
        reduce(tuple(sign * int(i == j) for j in range(m)), rows)
        for i in range(m) for sign in (1, -1)
    ]
    assert (0,) * m not in literals and len(set(literals)) == 2 * m
    location = {literal: i for i, literal in enumerate(literals)}
    neighbors = [set() for _ in literals]
    clauses = set()
    for i, j in combinations(range(2 * m), 2):
        k = location.get(reduce((a-b for a,b in zip(literals[i], literals[j])),rows))
        if k is not None:
            neighbors[i].add(j)
            neighbors[j].add(i)
            clauses.add((1 << (i//2)) | (1 << (j//2)) | (1 << (k//2)))
    assert not any(neighbors[u] & neighbors[v] for u in range(2*m) for v in neighbors[u])
    assert all(any(mask&color in (0, mask) for mask in clauses) for color in range(1 << (m-1)))


def normalize(n, steps):
    return min(tuple(sorted(min(a*s%n, (-a*s)%n) for s in steps))
               for a in range(1,n) if gcd(a,n)==1)


def candidate_graphs(paths):
    candidates=set()
    cores=Counter()
    for path in paths:
        m=int(Path(path).stem) if Path(path).stem.isdigit() else {'six':6,'seven':7,'eight':8}[Path(path).stem.split('-')[0]]
        records=0
        for line in Path(path).read_text().splitlines():
            if not line.startswith('BAD '):
                continue
            records+=1
            rank, mask, order, _, *data=map(int,line.split()[1:])
            assert mask.bit_count()>=5 and len(data)==m*rank
            rows=[data[i*m:(i+1)*m] for i in range(rank)]
            audit_terminal(m,rows)
            core=coordinates(m,rows,mask,order)
            for n in range(5,order+1):
                if order%n:
                    continue
                steps=set(min(s%n,(-s)%n) for s in core)
                if 0 in steps or len(steps)!=len(core):
                    continue
                core_steps=normalize(n,steps)
                cores[n,core_steps]+=1
                free=[a for a in range(1,(n+1)//2) if a not in steps]
                for k in range(min(len(free),m-len(core))+1):
                    for extra in combinations(free,k):
                        candidates.add((n,normalize(n,steps|set(extra))))
                if m==8 and len(core)==5:
                    assert n==31
                    # Order-5 quotient exceptional case, normalized u=1.
                    # Membership of generator 5 after scaling is the only mixed condition.
                    for a in range(1,n):
                        enlarged={1,2,4}
                        enlarged.update(min(5*a*s%(5*n),(-5*a*s)%(5*n)) for s in steps)
                        if 5 in enlarged:
                            candidates.add((5*n,normalize(5*n,enlarged)))
        assert records=={2:0,3:0,4:0,5:1,6:2,7:11,8:107}[m]
    for k,v in sorted(cores.items()):
        print('core',k,v,file=sys.stderr)
    return sorted(candidates)


def link_graph(n, steps):
    S=set(steps)|{n-s for s in steps}
    L={s:{r for r in S if (s-r)%n in S} for s in S}
    return S, any(L[s]&L[r] for s in S for r in L[s])


def build_clauses(n, steps):
    S,k4=link_graph(n,steps)
    if k4:
        return None
    E={(x,y):i+1 for i,(x,y) in enumerate((x,y)for x in range(n)for y in range(x+1,n)if (y-x)%n in S)}
    clauses=[]
    for (x,y),a in E.items():
        for z in range(y+1,n):
            if (x,z) in E and (y,z) in E:
                tri=(a,E[x,z],E[y,z])
                clauses.extend((tri,tuple(-w for w in tri)))
    return E,clauses


def verify(n, steps, colors):
    S, k4 = link_graph(n, steps)
    assert not k4 and set(colors) <= {'0','1'}
    colored = {}
    index = 0
    for a,b in combinations(range(n),2):
        if (b-a)%n in S:
            colored[a,b] = colors[index]
            index += 1
    assert index == len(colors)
    for a,b,c in combinations(range(n),3):
        ab, ac, bc = (colored.get(k) for k in ((a,b),(a,c),(b,c)))
        if ab is not None and ac is not None and bc is not None:
            assert len({ab,ac,bc}) == 2


def main():
    if not __debug__:
        raise SystemExit('enable assertions')
    command,*args=sys.argv[1:]
    if command=='verify':
        palfile,*paths=args
        candidates=set(candidate_graphs(paths))
        expected={g for g in candidates if not link_graph(*g)[1]}
        tested=set()
        for line in Path(palfile).read_text().splitlines():
            rec=json.loads(line)
            g=(rec['n'],tuple(rec['s']))
            assert g not in tested
            tested.add(g)
            verify(*g,rec['colors'])
        assert tested==expected
        print(f'Verified all {len(tested)} ordinary palettes.')
        return
    solver,*paths=args
    candidates=candidate_graphs(paths)
    stats=Counter()
    for n,steps in candidates:
        instance=build_clauses(n,steps)
        if instance is None:
            stats['K4']+=1
            continue
        E,C=instance
        cnf=f'p cnf {len(E)} {len(C)}\n'+''.join(' '.join(map(str,row))+' 0\n' for row in C)
        result=run([solver,'-q'],input=cnf,text=True,capture_output=True)
        if result.returncode!=10:
            print('FAILED',n,steps,result.returncode,file=sys.stderr,flush=True)
            stats['failed']+=1
            continue
        true={int(x) for line in result.stdout.splitlines() if line.startswith('v ') for x in line.split()[1:] if int(x)>0}
        colors=''.join('1' if j in true else '0' for j in range(1,len(E)+1))
        verify(n,steps,colors)
        print(json.dumps({'n':n,'s':steps,'colors':colors}),flush=True)
        stats['colored']+=1
    print('candidate count',len(candidates),dict(stats),file=sys.stderr)
    if stats['failed']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
