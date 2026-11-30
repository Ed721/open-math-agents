from itertools import combinations
from pathlib import Path
from sys import argv, path as module_path
from fractions import Fraction

module_path.insert(0, str(Path(__file__).resolve().parents[1] / "residual14" / "order67-checks"))

from mixed_star import D, graph

directory = Path(__file__).parent
# Compute unconditional residual lower bounds from this replay's generated
# profiles. A graph with a good coloring is bounded via the triangle-free
# Ramsey thresholds and the maximum-degree-twelve Shearer bound.
def residual_bounds(profile_path):
    rows = set()
    with profile_path.open() as input_file:
        for line in input_file:
            _, *costs, _ = line.split()
            rows.add(tuple(map(int, costs)))
    worst = []
    for costs in sorted(rows, key=lambda row: -sum(row)):
        if not any(all(x >= y for x,y in zip(old,costs)) for old in worst):
            worst.append(costs)
    thresholds = [1,3,6,9,14,18,23,28,36,41,50,59,68]
    occupation = Fraction(1)
    for degree in range(1,13):
        occupation = (1 + degree*(degree-1)*occupation)/(1+degree*degree)
    f = [0]
    for size in range(1,77):
        ramsey = sum(size >= t for t in thresholds)
        colorable = max(ramsey, -(-size*occupation.numerator//occupation.denominator))
        uncolorable = min(max(r + f[max(0,size-cost)] for r,cost in enumerate(row,1)
                              if cost < 1000) for row in worst)
        f.append(max(f[-1], min(colorable,uncolorable), ramsey if size<=66 else 0))
    return f

profile_path = Path(argv[2])
f = residual_bounds(profile_path)
targets = (75,76)
remaining = {m:set() for m in targets}

def excluded_by_five_star(code, n):
    A = graph(code)
    ranks = list(map(len,A))
    weights = [h+(2 if h<=4 else 1 if h<=6 else 0)-4 for h in ranks]
    for size in range(4,len(A)+1):
        for J in combinations(range(len(A)),size):
            if any(A[x].intersection(J) for x in J):
                continue
            for L in combinations(J,4):
                residual = n-45+size+sum(weights[x] for x in L)
                if residual >= 39:
                    return True
                if residual == 38 and (
                    size >= 6 or any(ranks[x]==2 for x in L)
                    or sum(ranks[x]<=3 for x in L)>=2
                ):
                    return True
    return False

for row in profile_path.open():
    q,*costs,code = row.split()
    costs = list(map(int,costs))
    for n in targets:
        if max(r+f[max(0,n-D_r)] for r,D_r in enumerate(costs,1) if D_r<1000) >= 15:
            continue
        if not excluded_by_five_star(code,n):
            remaining[n].add(code)
assert remaining == {75:{'H?BEFo}', 'H?bFBo{', 'H?bBV_{', 'I?AEAJwN_', 'I??CEB{No', 'I??CF?^~?', 'I??ED?^~?'}, 76:set()}
for n, codes in remaining.items():
    print(n, sorted(codes))
rank_six = {'I??CEB{No', 'I??CF?^~?', 'I??ED?^~?'}
for code in rank_six:
    A = graph(code)
    assert any(len(Y)==6 and sorted(len(A[y]) for y in Y)==[2,2,2,2,2,3] for Y in A)
for code in remaining[75]-rank_six:
    A = graph(code)
    high = [x for x,N in enumerate(A) if len(N)>=4]
    assert len(high) == 2
    for x in high:
        ranks = sorted(len(A[y]) for y in A[x])
        assert ranks in ([2,3,3,3], [2,2,2,3,3])
tight_receivers = set()
for row in Path(argv[1]).read_text().splitlines():
    q,t,code = row.split()
    q,t = int(q),int(t)
    assert (q,t) in ((11,16),(12,17))
    A = graph(code)
    for x,Y in enumerate(A):
        if len(Y) not in (4,5):
            continue
        Z = set(range(q)) - {x} - Y
        assert any(A[y] & A[z] & Z for y,z in combinations(Y,2))
    tight_receivers.add(code)
assert tight_receivers == {
    'J???C@?~`~?', 'J???C@_fj}?', 'J???C@obj}?', 'J???CBoBz{?',
    'J???E?oB~{?', 'K???C@?GF{B}',
}
print('Tight high-core receiver types cannot have disjoint exterior spoke sets.')
