from itertools import permutations
from mixed_star import graph
from two_endpoint import projected, conflict

def symmone(palettes, permutation):
    rename = [sum(((point >> i) & 1) << j for i,j in enumerate(permutation))
              for point in range(1 << len(permutation))]
    return [sum(1 << rename[i] for i in range(len(rename)) if (palette >> i) & 1)
            for palette in palettes]

cases=[
    ('H?BEFo}',8,['H?BEFo}','I?AEAJwN_']),
    ('H?BEFo}',7,['H?BEFo}','I?AEAJwN_']),
    ('H?q`qjo',8,['H?q`qjo','H?opuJo','G?`F`w','G?bF`w','G?rF`w']),
    ('H?opuJo',8,['H?q`qjo','H?opuJo','G?`F`w','G?bF`w','G?rF`w']),
]
for a,ra,bs in cases:
    A=graph(a)
    Y=sorted(A[ra])
    h=len(Y)
    pats=projected(a,ra)[1]
    forbidden=[conflict(h,p) for p in pats]
    for b in bs:
        B=graph(b)
        for rb,N in enumerate(B):
            if len(N)!=h:continue
            U=sorted(N)
            Z=set(range(len(B)))-{rb,*U}
            pp=projected(b,rb)[1]
            bad=valid=0
            for perm in permutations(range(h)):
                if h==5:
                    i,j=[k for k in range(h) if len(A[Y[perm[k]]])==3]
                    if B[U[i]] & B[U[j]] & Z:
                        continue
                valid+=1
                bad+=any(s&~q==0 for s in symmone(pp,perm) for q in forbidden)
            print(a,ra,b,rb,valid,bad,flush=True)
