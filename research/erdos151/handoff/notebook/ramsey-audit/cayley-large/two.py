from itertools import combinations, product
from plane import extends
pairs=list(combinations(range(3),2))
rows=[
    [frozenset(((i,j),(k,j))) for j in range(3) for i,k in pairs],
    [frozenset(((i,(j+i)%3),(k,(j+k)%3))) for j in range(3) for i,k in pairs],
]
assert len(set(rows[0]+rows[1]))==18
allowed=[x for x in product(range(2),repeat=3) if len(set(x))==2]
yes=0
for cs in product(allowed,repeat=6):
    colors=tuple(a for p in cs for a in p)
    if extends(rows[0]+rows[1],colors):yes+=1
print(yes,len(allowed)**6)
