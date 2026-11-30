from itertools import combinations
from pathlib import Path
from runpy import run_path
from sys import argv
path = Path(__file__).parent
ls = run_path(str(path / 'ed151-linkscan.py'))
ms = run_path(str(path / 'multistar.py'))
pats = ms['acceptance']()
for row in open(argv[1]):
    a,t,code = row.split()
    a,t = int(a),int(t)
    _,edges = ls['decode'](code)
    if ls['obstruction'](a,edges) is None:
        continue
    adj=ms['graph'](code)
    high = [x for x in range(a) if len(adj[x]) == 4]
    ideal = [L for L in combinations(high,3) if all(y not in adj[x] for x,y in combinations(L,2))]
    print(f'Marked {a} {t} {code} ideal={ideal}',flush=True)
    for L in ideal:
        ms['check'](code,L,pats)
