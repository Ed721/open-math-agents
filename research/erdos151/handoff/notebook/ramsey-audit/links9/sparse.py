from collections import Counter
from pathlib import Path
import json
from pairs import graph
def reduce(codes,maps,k):
    A=[graph(c) for c in codes]
    live={j for j,c in enumerate(codes) if any(maps.get((j,i)) for i in range(len(A[j])))}
    while True:
        next_live=set()
        for j in live:
            has=[]
            for i in range(len(A[j])):
                hs={len(A[y[0]]) for y,p in maps.get((j,i),[]) if y[0] in live}
                if not hs:break
                has.append(hs)
            if len(has)!=len(A[j]):continue
            if len(A[j])==9 and sum(8 not in hi for hi in has)>k:continue
            next_live.add(j)
        if next_live==live:break
        live=next_live
    stat=Counter((len(A[j]),sum(map(len,A[j]))//2) for j in live)
    print(k,sorted(stat.items()),flush=True)
    if k==0:
        for j in live:
            if len(A[j])==9 and sum(map(len,A[j]))>=28:
                print('isolated nine surplus candidate',codes[j],list(map(len,A[j])))
def main():
    data=json.loads(Path('triangle-pairs.json').read_text())
    codes=data['codes']
    maps={tuple(x):ys for x,ys in data['pairs']}
    for k in range(10):reduce(codes,maps,k)
if __name__=='__main__':main()
