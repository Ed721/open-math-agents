"""Generate and verify one universal edge-coloring template per uncovered K4-free graph."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import subprocess
from time import monotonic

def vertices(mask):
    while mask:
        low=mask&-mask
        yield low.bit_length()-1
        mask^=low

def labeled_graph(code):
    n=ord(code[0])-63
    assert len(code)==1+(n*(n-1)//2+5)//6
    adj=[0]*n
    index=0
    for v in range(1,n):
        for u in range(v):
            if (ord(code[1+index//6])-63)&(1<<(5-index%6)):
                adj[u]|=1<<v
                adj[v]|=1<<u
            index+=1
    return adj

def masks(adj):
    full=(1<<len(adj))-1
    em=[]
    tm=[]
    for u in range(len(adj)):
        for v in vertices(adj[u]&~((1<<(u+1))-1)):
            em.append((1<<u)|(1<<v))
            for w in vertices(adj[u]&adj[v]&~((1<<(v+1))-1)):
                tm.append((1<<u)|(1<<v)|(1<<w))
                assert not (adj[u]&adj[v]&adj[w]),'K4'
    complete=[0]+[1<<u for u in range(len(adj))]+em+tm
    independent=[True]*(full+1)
    triangle_free=[True]*(full+1)
    for s in range(1,full+1):
        vertex=s&-s
        v=vertex.bit_length()-1
        previous=s^vertex
        linked=adj[v]&previous
        independent[s]=independent[previous] and not linked
        triangle_free[s]=triangle_free[previous] and independent[linked]
    return full,em,tm,complete,independent,triangle_free

def excluded(adj,full,complete,tf):
    for clique in reversed(complete):
        remaining=full^clique
        if tf[remaining]:
            return 'triangle-free remainder'
        for v in vertices(remaining):
            if remaining&~(adj[v]|(1<<v))==0:
                return 'closed neighborhood remainder'
    return None

def cnf(adj,em,tm,independent,allowed):
    ids={e:i+1 for i,e in enumerate(em)}
    next_var=len(em)
    spoke={}
    for m in allowed:
        names={}
        for u in vertices(m):
            next_var+=1
            names[u]=next_var
        spoke[m]=names
    clauses=[]
    def nae(*names):
        clauses.append(names)
        clauses.append(tuple(-x for x in names))
    for t in tm:
        nae(*(v for e,v in ids.items() if t&e==e))
    for m,names in spoke.items():
        for e,v in ids.items():
            if m&e==e:
                u,w=vertices(e)
                nae(v,names[u],names[w])
    pair_codes=[]
    for i,a in enumerate(allowed):
        for b in allowed[:i+1]:
            shared=a&b
            if shared.bit_count()<2 or not independent[shared]:
                continue
            pair_codes.append((a,b,shared))
            x,y=spoke[a],spoke[b]
            if a==b:
                for u,v in combinations(vertices(shared),2):
                    clauses.extend(((x[u],-x[v]),(x[v],-x[u])))
            else:
                for u,v in combinations(vertices(shared),2):
                    clauses.extend(((x[u],y[u],-x[v],-y[v]),(x[v],y[v],-x[u],-y[u])))
    return next_var,clauses,ids,spoke,pair_codes

def verify(adj,record):
    _,_,_,_,independent,triangle_free=masks(adj)
    edge_colors={tuple(e):r for e,r in record['edges']}
    expected={(u,v) for u in range(len(adj)) for v in range(u+1,len(adj)) if (adj[u]>>v)&1}
    assert set(edge_colors)==expected
    palette={mask:red for mask,red in record['spokes']}
    assert set(palette)=={m for m,valid in enumerate(triangle_free) if valid}
    for u,v in expected:
        for w in range(v+1,len(adj)):
            if (u,w) in expected and (v,w) in expected:
                assert len({edge_colors[u,v],edge_colors[u,w],edge_colors[v,w]})>1
    for mask,red in palette.items():
        assert red&~mask==0
        for (u,v),inside in edge_colors.items():
            incident=(1<<u)|(1<<v)
            if mask&incident==incident:
                assert red&incident != (incident if inside else 0)
    for a,red_a in palette.items():
        for b,red_b in palette.items():
            common=a&b
            if not independent[common]:
                continue
            both_red=red_a&red_b
            both_blue=common&~(red_a|red_b)
            assert not (both_red and both_blue)

def check_graph(code,solver,out,limit):
    adj=labeled_graph(code)
    full,em,tm,complete,independent,tf=masks(adj)
    why=excluded(adj,full,complete,tf)
    if why:
        return why,None
    allowed=[m for m,ok in enumerate(tf) if ok]
    num,clauses,ids,spoke,pair_codes=cnf(adj,em,tm,independent,allowed)
    inp=f'p cnf {num} {len(clauses)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in clauses)
    s=monotonic()
    result=subprocess.run([solver,'-q','-t',str(limit)],input=inp,capture_output=True,text=True)
    duration=round(monotonic()-s,3)
    details={'code':code,'allowed':len(allowed),'variables':num,'clauses':len(clauses),'pair_constraints':len(pair_codes),'duration':duration}
    if result.returncode==10:
        model={abs(int(x)):int(x)>0 for line in result.stdout.splitlines() if line.startswith('v ') for x in line.split()[1:] if int(x)}
        assert set(model)==set(range(1,num+1))
        assert all(any(model[abs(x)]==(x>0) for x in row) for row in clauses)
        details['edges']=[(list(vertices(e)),int(model[i])) for e,i in ids.items()]
        details['spokes']=[(m,sum(1<<v for v,i in names.items() if model[i])) for m,names in spoke.items()]
        verify(adj,details)
        return 'SAT',details
    else:
        assert result.returncode in (0,20),(result.returncode,result.stdout,result.stderr)
        tag=code.encode().hex()
        (out/f'{tag}.cnf').write_text(inp)
        return ('UNSAT' if result.returncode==20 else 'TIMEOUT'),details

def main():
    p=argparse.ArgumentParser()
    p.add_argument('solver')
    p.add_argument('graphs',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--limit',type=int,default=10)
    p.add_argument('--start',type=int,default=0)
    p.add_argument('--stop',type=int,default=None)
    q=p.parse_args()
    q.output.mkdir(parents=True,exist_ok=True)
    counts={}
    started=monotonic()
    with (q.output/'models.jsonl').open('w') as models, (q.output/'results.jsonl').open('w') as results:
        for ix,code in enumerate(q.graphs.read_text().splitlines()[q.start:q.stop],q.start+1):
            status,record=check_graph(code,q.solver,q.output,q.limit)
            counts[status]=counts.get(status,0)+1
            if record:
                results.write(json.dumps({k:v for k,v in record.items() if k not in ('edges','spokes')}|{'status':status})+'\n')
                results.flush()
                if status=='SAT':
                    models.write(json.dumps(record)+'\n')
                    models.flush()
                elif status=='UNSAT':
                    print(status,code,record['duration'],flush=True)
            if ix%5000==0:
                print('seen',ix,counts,'seconds',round(monotonic()-started,2),flush=True)
    print('complete',sum(counts.values()),counts,'seconds',round(monotonic()-started,2),flush=True)
if __name__=='__main__':
    main()
