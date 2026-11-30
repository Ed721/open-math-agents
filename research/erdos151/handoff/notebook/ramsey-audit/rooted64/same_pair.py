from itertools import combinations
from pathlib import Path

def main():
    size=5
    bad=[]
    total=0
    for code in Path('local5.g6').read_text().splitlines():
        n=ord(code[0])-63
        bits=''.join(f'{ord(c)-63:06b}' for c in code[1:])
        e={(u,v) for (u,v),c in zip(((u,v) for v in range(n) for u in range(v)),bits) if c=='1'}
        allowed=[(u,v) for u,v in combinations(range(n),2) if (u,v) not in e]
        for c in range(1<<len(e)):
            masks=[s for s in range(1<<n) if all(
              (s>>u&1)!=(s>>v&1) or (s>>u&1)!=(c>>j&1) for j,(u,v) in enumerate(e))]
            for u,v in allowed:
                total+=1
                if not any((s>>u&1)==(s>>v&1) for s in masks):bad.append((code,c,u,v))
    print(total,'checks',len(bad),'failures',bad[:5])
if __name__=='__main__':main()
