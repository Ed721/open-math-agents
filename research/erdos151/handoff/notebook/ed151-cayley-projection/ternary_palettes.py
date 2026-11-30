"""Generate and independently validate labelled ternary palettes."""
from itertools import product
from pathlib import Path
from subprocess import run, DEVNULL
from tempfile import TemporaryDirectory

WORK=Path('/tmp/ed151-cayley-projection')
MINISAT='/tmp/ed151-geng-degree61/usr/bin/minisat'

def add(a,b):
    return tuple((x+y)%3 for x,y in zip(a,b))

def neg(a):
    return tuple((-x)%3 for x in a)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))%3

def read_vectors(rank, integers):
    return [tuple(v//3**i%3 for i in range(rank)) for v in integers]

def project_options(vectors):
    r=len(vectors[0])
    forms=[l for l in product(range(3),repeat=r) if next((a for a in l if a),0)==1]
    q=[(tuple(dot(v,l) for v in vectors),l) for l in forms]
    q.sort(key=lambda row:row[0].count(0))
    for u,lu in q:
        for v,lv in q:
            if all(a or b for a,b in zip(u,v)):
                yield tuple(zip(u,v)),(lu,lv)

def edge_var(index, signed, pos, steps):
    j,sign = index[signed]
    if sign<0:pos=add(pos,neg(steps[j]))
    return 1+9*j+3*pos[0]+pos[1]

def encode(vectors,steps):
    index={}
    proj={}
    for i,v in enumerate(vectors):
        index[v]=(i,1)
        index[neg(v)]=(i,-1)
        proj[v]=steps[i]
        proj[neg(v)]=neg(steps[i])
    triangles=[]
    for a in index:
        for b in index:
            if a>=b: continue
            d=add(b,neg(a))
            if d in index:triangles.append((a,b,d))
    clauses=set()
    for a,b,d in triangles:
        for t in product(range(3),repeat=2):
            clause=tuple(sorted({edge_var(index,a,t,steps),
                                 edge_var(index,b,t,steps),
                                 edge_var(index,d,add(t,proj[a]),steps)}))
            assert len(clause)==3
            clauses.add(clause)
    return tuple(sorted(clauses))

def main():
    cache={}
    with TemporaryDirectory() as scratch, (WORK/'ternary-palette-certs.txt').open('w') as certificates:
        input_file=Path(scratch)/'input.cnf'
        output_file=Path(scratch)/'model'
        cases=0
        for row in (WORK/'ternary-unresolved.txt').read_text().splitlines():
            words=row.split()
            r=int(words[2])
            labels=tuple(map(int,words[5:]))
            vectors=read_vectors(r,labels)
            solved=False
            for step,forms in project_options(vectors):
                positive=encode(vectors,step)
                num_variables=9*len(labels)
                key=num_variables,positive
                if key not in cache:
                    clauses=positive+tuple(tuple(-x for x in ls) for ls in positive)
                    input_file.write_text(f'p cnf {num_variables} {len(clauses)}\n'+''.join(' '.join(map(str,ls))+' 0\n' for ls in clauses))
                    solver=run([MINISAT,str(input_file),str(output_file)],stdout=DEVNULL,stderr=DEVNULL)
                    if solver.returncode==20:
                        cache[key]=None
                    elif solver.returncode==10:
                        result=[int(x) for x in output_file.read_text().split()[1:] if int(x)]
                        cache[key]=sum(1<<(x-1) for x in result if x>0)
                    else:
                        raise RuntimeError(solver.returncode)
                model=cache[key]
                if model is None:continue
                for clause in positive:
                    colors={(model>>(x-1))&1 for x in clause}
                    assert colors=={0,1}
                certificates.write(f'{r} {" ".join(map(str,labels))} / '+ ' '.join(''.join(map(str,f)) for f in forms)+f' / {model:x}\n')
                solved=True
                break
            if not solved:raise ValueError(row)
            cases+=1
            if cases % 1000==0:print(cases,len(cache),flush=True)
    print('verified',cases,'cached instances',len(cache))

if __name__=='__main__':
    main()
