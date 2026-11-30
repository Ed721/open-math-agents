from itertools import combinations
import mixed_star as g
for code in ('H?bFBo{','H?bBV_{','H?`cn`w','I?`DE_{U_'):
    adj=g.graph(code)
    E=g.D['decode'](code)[1]
    for L in combinations(range(len(adj)),3):
        if sorted(len(adj[x]) for x in L)!=[3,4,4] or any(adj[x]&set(L) for x in L):
            continue
        assert g.universal(adj,L,E)
        print(code, L)
