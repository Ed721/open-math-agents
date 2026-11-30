from collections import Counter,defaultdict
import json
from pathlib import Path
from pairs import graph
def main():
    banned=set(Path("matching-banned.g6").read_text().splitlines())
    data=json.loads(Path('pairs.json').read_text())
    codes=data['codes']
    adj=[graph(c) for c in codes]
    area={(i,j): sorted(x[j]) for i,x in enumerate(adj) for j in range(len(x))}
    live={i for i,c in enumerate(codes) if c in set(Path('two-root-surviving.g6').read_text().splitlines()) and c not in banned}
    maps={}
    for x,vals in data['pairs']:
        x=tuple(x)
        if x[0] not in live:continue
        maps[x]=[(tuple(y),tuple(p)) for y,p in vals if y[0] in live]
    for x in area:
        if x[0] in live:maps.setdefault(x,[])
    rounds=0
    while True:
        rounds+=1
        signatures=defaultdict(set)
        for x,options in maps.items():
            where=area[x]
            for y,p in options:
                dest=area[y]
                for j,w in enumerate(where):
                    signatures[x,w].add((y[0],y[1],dest[p[j]]))
        transposed={k:{(a,c,b) for a,b,c in vals} for k,vals in signatures.items()}
        allowed={}
        for x,options in maps.items():
            i,u=x
            cs=area[x]
            good=[]
            for y,p in options:
                j,v=y
                ds=area[y]
                forced=0
                for t,w in enumerate(cs):
                    candidates=signatures[(i,w),u]&transposed.get(((j,ds[p[t]]),v),set())
                    if len(adj[i])==len(adj[j])==9:
                        candidates={c for c in candidates if len(adj[c[0]])==8}
                    if not candidates:
                        break
                    if all(len(adj[c[0]])==9 for c in candidates):
                        forced+=1
                else:
                    if forced<=1 or len(adj[i])==len(adj[j])==8:
                        good.append((y,p))
            allowed[x]=good
        invalid={i for (i,u),vals in allowed.items() if not vals}
        for i in live:
            if len(adj[i])!=9 or i in invalid:continue
            if sum(not any(len(adj[y[0]])==8 for y,p in allowed[i,u]) for u in range(9))>1:
                invalid.add(i)
        old_count=sum(map(len,maps.values()))
        maps={x:[(y,p) for y,p in options if y[0] not in invalid] for x,options in allowed.items() if x[0] not in invalid}
        live-=invalid
        total=sum(map(len,maps.values()))
        print(rounds,len(live),total,'removed',[(codes[i],len(adj[i])) for i in sorted(invalid)],flush=True)
        if old_count==total and not invalid:break
    h=Counter((len(adj[i]),sum(map(len,adj[i]))//2) for i in live)
    print('survivors',sorted(h.items()))
    Path('triangle-matching9-surviving.g6').write_text('\n'.join(codes[i] for i in sorted(live))+'\n')
    Path('triangle-matching9-pairs.json').write_text(json.dumps({'codes':codes,'pairs':[[list(x),ys] for x,ys in maps.items()]}))
if __name__=='__main__':main()
