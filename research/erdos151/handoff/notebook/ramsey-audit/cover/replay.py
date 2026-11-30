"""Verify coverage and semantics against a stated graph6 list without running SAT."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import argparse
import json

def parse(code):
    order=ord(code[0])-63
    payload=''.join(f'{ord(c)-63:06b}' for c in code[1:])
    pairs=[(u,v) for v in range(order) for u in range(v)]
    edge={pair for i,pair in enumerate(pairs) if payload[i]=='1'}
    triangle={t for t in combinations(range(order),3) if set(combinations(t,2))<=edge}
    assert not any(set(combinations(c,2))<=edge for c in combinations(range(order),4))
    return order,edge,triangle

def easy(order,edge,triangle):
    whole=set(range(order))
    cliques=[()]+[(v,) for v in whole]+list(edge)+list(triangle)
    for clique in cliques:
        complement=whole-set(clique)
        if not any(set(t)<=complement for t in triangle):
            return True
        if any(all(v==w or tuple(sorted((v,w))) in edge for w in complement) for v in complement):
            return True
    return False

def verify(order,edge,triangle,data):
    colors={tuple(pair):value for pair,value in data['edges']}
    assert set(colors)==edge and all(c in (0,1) for c in colors.values())
    assert all(len({colors[e] for e in combinations(t,2)})==2 for t in triangle)
    raw=dict(data['spokes'])
    allowed={}
    for selected in range(1<<order):
        roots={v for v in range(order) if (selected>>v)&1}
        if any(set(t)<=roots for t in triangle):
            continue
        red=raw.pop(selected)
        assert red>=0 and red&~selected==0
        assert all(len({colors[u,v],(red>>u)&1,(red>>v)&1})==2
                   for u,v in edge if {u,v}<=roots)
        allowed[selected]=(roots,{v for v in roots if (red>>v)&1})
    assert not raw
    for (a,red),(b,other_red) in combinations_with_replacement(allowed.values(),2):
        common=a&b
        if any({u,v}<=common for u,v in edge):
            continue
        assert not ((red&other_red) and (common-(red|other_red)))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('graphs',type=Path)
    parser.add_argument('templates',type=Path)
    args=parser.parse_args()
    data={}
    for line in args.templates.read_text().splitlines():
        template=json.loads(line)
        assert template['code'] not in data
        data[template['code']]=template
    easy_count=model_count=0
    seen=set()
    for code in args.graphs.read_text().splitlines():
        assert code not in seen
        seen.add(code)
        order,edge,triangle=parse(code)
        if easy(order,edge,triangle):
            easy_count+=1
        else:
            verify(order,edge,triangle,data.pop(code))
            model_count+=1
    assert not data
    print('verified',easy_count+model_count,'graphs, of which',model_count,'used palette certificates')
if __name__=='__main__':
    main()
