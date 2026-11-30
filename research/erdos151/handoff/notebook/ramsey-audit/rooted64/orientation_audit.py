from itertools import combinations
from pathlib import Path
import sys
from local_audit import parse
missing=set()
positive=0
for line in Path(sys.argv[1]).read_text().splitlines():
    code,raw=line.split()
    if raw=='?':
        missing.add(code)
        continue
    A=parse(code)
    n=len(A)
    assert len(raw)==n
    arcs=[(ord(c)-ord('B'),i) for i,c in enumerate(raw) if c!='A']
    edges={(u,v) for u,v in combinations(range(n),2) if A[u]>>v &1}
    blue={tuple(sorted(a)) for a in arcs}
    assert len(arcs)==len(blue) and blue<=edges
    tri=[set(t) for t in combinations(range(n),3) if set(combinations(t,2))<=edges]
    assert all(0<len({e for e in blue if set(e)<=t})<3 for t in tri)
    for (a,b),(c,d) in combinations(arcs,2):
        end_edge=tuple(sorted((b,d)))
        if end_edge in edges and end_edge not in blue:
            assert any(t<={a,b,c,d} for t in tri)
    positive+=1
assert missing==set(Path(sys.argv[2]).read_text().splitlines())
print('verified orientations',positive,'matching failure list',len(missing))
