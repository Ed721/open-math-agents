from pathlib import Path
from itertools import combinations
from collections import Counter
from tempfile import TemporaryDirectory
from subprocess import run, DEVNULL
import os

work=Path(__file__).resolve().parent
solver='/tmp/ed151-geng-degree61/usr/bin/minisat'
env=os.environ.copy()
env['LD_LIBRARY_PATH']='/tmp/ed151-geng-degree61/usr/lib'

def instance(n, gens):
    q=n//3
    steps=set(gens)|{(-d)%n for d in gens}
    offset={}
    idx=0
    for a,b in combinations(range(q),2):
        cloud=sorted(d for d in steps if d%q==(b-a)%q)
        if not cloud:continue
        assert len(cloud)<=2
        idx+=1
        for local,d in enumerate(cloud):
            offset[(a,b,d)] = idx if local==0 else -idx
    def get(a,b):
        if a%q>b%q: a,b=b,a
        return offset[(a%q,b%q,(b-a)%n)]
    clauses=set()
    for a,b in combinations(steps,2):
        if (b-a)%n not in steps or len({0,a%q,b%q})<3:continue
        for x in range(q):
            u=(a+x)%n
            v=(b+x)%n
            s=tuple(sorted((get(x,u),get(x,v),get(u,v))))
            clauses.add(s)
            clauses.add(tuple(sorted(-y for y in s)))
    return idx, sorted(clauses)
counts=Counter()
examples={}
with TemporaryDirectory() as scratch:
    inp=Path(scratch)/'test.cnf'
    out=Path(scratch)/'model'
    for line in (work/'diagnose-bad.txt').read_text().splitlines():
        n,*gens=map(int,line.split())
        m,cls=instance(n,gens)
        inp.write_text(f'p cnf {m} {len(cls)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cls))
        ret=run([solver,str(inp),str(out)],stdout=DEVNULL,stderr=DEVNULL,env=env).returncode
        assert ret in {10,20}
        if ret==10:
            model=set(map(int, out.read_text().split()[1:]))
            assert all(model.intersection(c) for c in cls)
        else:examples.setdefault(n,[]).append(gens)
        counts[n,ret]+=1
print(counts)
for n,opts in examples.items():print(n,len(opts),opts[:5])
