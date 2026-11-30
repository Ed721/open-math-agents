from itertools import combinations
from pathlib import Path
import sys
from local_audit import indices,parse
k333=joined=0
for code in Path(sys.argv[1]).read_text().splitlines():
    graph=parse(code)
    n=len(graph)
    assert n==10
    full=(1<<n)-1
    for removed in range(n):
        rest=full^(1<<removed)
        classes=set(rest&~graph[v] for v in indices(rest))
        assert set().union(*[set(indices(c)) for c in classes])==set(indices(rest))
        if len(classes)==3 and all(c.bit_count()==3 and all(not graph[v]&c for v in indices(c)) for c in classes):
            k333+=1
            print(code,'K333 after removing',removed)
            break
    else:
        for seq in combinations(range(n),3):
            left=sum(1<<v for v in seq)
            right=full^left
            if any(graph[v]!=right for v in seq):continue
            assert not any(graph[a]>>b&1 and graph[a]>>c&1 and graph[b]>>c&1 for a,b,c in combinations(indices(right),3))
            print(code,'independent complete join',seq)
            joined+=1
            break
        else:raise AssertionError(code)
print(k333,'K333 plus one',joined,'join with 7-vertex triangle-free')
