from itertools import combinations
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

def possible(weights, budget, timeout=5, executable='minisat', strong=False):
    n = len(weights)
    edges = {(i,j): k for k,(i,j) in enumerate(combinations(range(n),2),1)}
    clauses = [(-edges[i,j],-edges[i,k],-edges[j,k])
               for i,j,k in combinations(range(n),3)]
    # Among equal-weight positions other than vertex 0, rename the
    # neighbors of vertex 0 to come first. This costs no solutions.
    for i in range(1,n-1):
        if weights[i]==weights[i+1]:
            clauses.append((edges[0,i],-edges[0,i+1]))
    variables = len(edges)
    if strong:
        # Choose a lexicographically largest edge vector among permutations
        # within equal-weight classes. In particular, no adjacent swap improves it.
        for i in range(n-1):
            j = i+1
            if weights[i]!=weights[j]:
                continue
            prefix = None
            others = [k for k in range(n) if k not in (i,j)]
            for k in others:
                x = edges[tuple(sorted((i,k)))]
                y = edges[tuple(sorted((j,k)))]
                guard = () if prefix is None else (-prefix,)
                clauses.append(guard+(x,-y))
                if k==others[-1]:
                    break
                variables += 1
                nxt = variables
                if prefix is not None:
                    clauses.append((-nxt,prefix))
                clauses.extend(((-nxt,-x,y),(-nxt,x,-y),guard+(-x,-y,nxt),guard+(x,y,nxt)))
                prefix = nxt
    def require_edge(selected, weight, start):
        if weight>budget:
            if weight-min(weights[i] for i in selected)<=budget:
                clauses.append(tuple(edges[i,j] for i,j in combinations(selected,2)))
                if strong:
                    for v in range(n):
                        if v not in selected:
                            clauses.append(tuple(-edges[tuple(sorted((u,v)))] for u in selected))
            return
        for j in range(start,n):
            require_edge(selected+(j,),weight+weights[j],j+1)
    require_edge((),0,0)
    with TemporaryDirectory() as temp:
        inp=Path(temp)/'p.cnf'
        with inp.open('w') as handle:
            print('p cnf',variables,len(clauses),file=handle)
            for row in clauses:
                print(*row,0,file=handle)
        p=subprocess.run([executable,str(inp)],
                         capture_output=True, timeout=timeout)
    if p.returncode not in (10,20):
        raise RuntimeError(p.returncode,p.stderr)
    return p.returncode==10
