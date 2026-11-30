from itertools import combinations, permutations
from pathlib import Path
from sys import argv

from mixed_star import D, encode, graph
from n67_adjacent import solve
from two_endpoint import projected, conflict

RANK4_DONORS = ('H?q`qjo', 'H?opuJo')
RANK5_DONOR = 'H?BEFo}'
RANK5_TIGHT = {'H?AEFo}', 'H?BAFo}', 'H?BCFo}', 'H?@EFo}'}
OVERLOAD = {
    'H?`FBqs', 'H?`F`xW', 'H?`F`xg', 'H?`BV_{',
    'I??ED`LN_', 'I?AADpsJ_',
}
LOW_EDGE = 'I??ED`LN_'
STRICT_EXCEPTION = 'I?ABF@[e_'
MARKED8 = ('G?`F`w', 'G?bF`w', 'G?rF`w', 'G?q`qg',
           'GCQb`o', 'GCR`r_', 'GCrb`o')
def is_marked(code):
    n, edges = D['decode'](code)
    return D['obstruction'](n, edges) is not None

def forced_low(code, root):
    adj = graph(code)
    common = adj[root]
    exterior = set(range(len(adj))) - {root} - common
    overlap = [frozenset((y,z)) for y,z in combinations(common,2)
               if adj[y] & adj[z] & exterior]
    return frozenset(y for y in common if any(y not in pair for pair in overlap))

def universal_rank_four(donor, recipient, root):
    adj = graph(recipient)
    common = sorted(adj[root])
    low = forced_low(recipient, root)
    return all(solve(donor, recipient, pi, y=root,
                     known=tuple(i for i in range(4) if common[pi[i]] in low))
               for pi in permutations(range(4)))

def is_universal_pair(donor, dr, recipient, rr, disjoint):
    donor_adj, receiver_adj = map(graph, (donor, recipient))
    Y, U = sorted(donor_adj[dr]), sorted(receiver_adj[rr])
    exterior = set(range(len(receiver_adj))) - {rr} - set(U)
    h, first = projected(donor, dr)
    h2, second = projected(recipient, rr)
    assert h == h2
    bad_first = [conflict(h, palette) for palette in first]
    for pi in permutations(range(h)):
        if disjoint:
            a,b = [i for i in range(h) if len(donor_adj[Y[pi[i]]]) == 3]
            if receiver_adj[U[a]] & receiver_adj[U[b]] & exterior:
                continue
        rename = [sum(((point >> i) & 1) << j for i,j in enumerate(pi))
                  for point in range(1 << h)]
        changed = [sum(1 << rename[i] for i in range(len(rename)) if (s >> i) & 1)
                   for s in second]
        if any(s & ~f == 0 for s,f in __import__('itertools').product(changed,bad_first)):
            return False
    return True

def check_top():
    for a in RANK4_DONORS:
        for b in (*RANK4_DONORS,'G?bF`w','G?rF`w'):
            for y,N in enumerate(graph(b)):
                if len(N)==4:
                    assert len(forced_low(b,y)) == 4
                    assert universal_rank_four(a,b,y)
    for recipient in {RANK5_DONOR,'I?AEAJwN_',*RANK5_TIGHT}:
        for x in (7,8):
            for y,N in enumerate(graph(recipient)):
                if len(N)==5:
                    assert is_universal_pair(RANK5_DONOR,x,recipient,y,True)
    equality = 'I??CEB{No'
    for x in (8,9):
        for y in (8,9):
            assert is_universal_pair(equality,x,equality,y,False)
    active_q8 = tuple(g for g in MARKED8 if any(len(N)==4 for N in graph(g)))
    assert set(active_q8) == {'G?`F`w','G?bF`w','G?rF`w'}
    assert all(len(N) in (2,4) for N in graph('G?`F`w'))
    print('Top-rank typed palette checks passed',flush=True)

def check_negative(input_path):
    targets = {9:(12,13),10:(14,),11:(15,16),12:(16,17)}
    checked = set()
    overload = set()
    tight_rank5 = set()
    strict_exception = set()
    generic = set()
    for row in Path(input_path).read_text().splitlines():
        q,t,ambient = row.split()
        q,t = int(q),int(t)
        for size in targets[q]:
            if t<size:
                continue
            _, edges = D['decode'](ambient)
            for removed in combinations(range(t),t-size):
                remaining = [e for i,e in enumerate(edges) if i not in removed]
                core = encode(q,remaining)
                if core in checked:
                    continue
                checked.add(core)
                A = graph(core)
                ranks = list(map(len,A))
                n4,n5 = ranks.count(4),ranks.count(5)
                deficit = 3*q-2*size
                if min(ranks)<2 or 2*n4+n5<2*deficit or not is_marked(core):
                    continue
                assert is_marked(ambient)
                if n5>=2*deficit:
                    tight_rank5.add(core)
                surviving=[]
                for y,h in enumerate(ranks):
                    if h!=4:
                        continue
                    low=forced_low(core,y)
                    # A role with every common position forced low is cheap to check.
                    if len(low)==4 and all(universal_rank_four(a,core,y) for a in RANK4_DONORS):
                        continue
                    surviving.append(y)
                if 2*len(surviving)+n5>2*deficit:
                    overload.add(core)
                    if core==LOW_EDGE:
                        assert deficit==2 and n5==1 and set(surviving)=={7,8}
                        assert 7 in forced_low(core,8) and 8 in forced_low(core,7)
                        continue
                    assert core in OVERLOAD
                    for y in surviving:
                        assert all(universal_rank_four(a,core,y) for a in RANK4_DONORS)
                    continue
                if 2*len(surviving)+n5<2*deficit:
                    continue
                for y in surviving:
                    low=forced_low(core,y)
                    if any(ranks[z]==2 for z in low):
                        generic.add((core,y))
                    else:
                        strict_exception.add((core,y))
                        assert core==STRICT_EXCEPTION and y==9
                        assert deficit==2 and n5==0 and set(surviving)=={8,9}
                        assert any(ranks[z]==2 for z in forced_low(core,8))
    assert overload==OVERLOAD
    assert tight_rank5==RANK5_TIGHT, sorted(tight_rank5)
    assert strict_exception=={(STRICT_EXCEPTION,9)}, sorted(strict_exception)
    print('Negative receiver overloads repaired:',sorted(overload))
    print('Rank-five-only tight receivers ruled out:',sorted(tight_rank5))
    print('Potential tight rank-four roles with a free strict reserve:',len(generic))
    print('Unique nonmatching role, paired with a reserve role:',sorted(strict_exception))

if __name__=='__main__':
    check_top()
    check_negative(argv[1])
