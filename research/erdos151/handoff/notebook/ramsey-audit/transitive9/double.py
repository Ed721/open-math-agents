from itertools import combinations,permutations,product
from collections import Counter

CODES=('H?bB`zo','H?`cn`w','H?q`qjo','H?opuJo')

def graph(code):
    n=ord(code[0])-63
    bits=''.join(f'{ord(c)-63:06b}' for c in code[1:])
    E=[(i,j) for (i,j),b in zip(((i,j)for j in range(n)for i in range(j)),bits)if b=='1']
    return n,E

def palettes(n,E,r):
    A=[b if a==r else a for a,b in E if r in (a,b)]
    M=[]
    for a,b in E:
        if r not in (a,b): M.append((a,b))
    sets=Counter()
    for colors in range(1<<len(M)):
        good=0
        for spokes in range(1<<n):
            if spokes>>r&1:continue
            if any((spokes>>a&1)==(spokes>>b&1)==(colors>>i&1) for i,(a,b) in enumerate(M)):continue
            mask=sum((spokes>>v&1)*(1<<i)for i,v in enumerate(A))
            good|=1<<mask
        sets[good]+=1
    return sets

def possible(P,Q,perm):
    all_low=15
    B=[[sum(1<<perm[i] for i in range(4) if s>>i&1) for s in range(16)if q>>s&1]for q in Q]
    return sum(not any((a&b)==0 or (a|b)==all_low for a in range(16) if p>>a&1 for b in bs)*P[p]*Q[q]
               for p in P for q,bs in zip(Q,B))
def main():
    for code in CODES:
        n,E=graph(code)
        roots=[i for i in range(n) if sum(i in e for e in E)==4]
        data={i:palettes(n,E,i)for i in roots}
        print(code,{r:(len(P),P[0]) for r,P in data.items()},flush=True)
        for a,b in product(roots,repeat=2):
            stats=Counter(possible(data[a],data[b],p)for p in permutations(range(4)))
            print(a,b,stats,flush=True)
if __name__=='__main__':main()
