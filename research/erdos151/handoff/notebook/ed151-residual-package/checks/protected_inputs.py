from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from pathlib import Path
from runpy import run_path
from sys import stdin

from mixed_star import D, graph

with redirect_stdout(StringIO()):
    f = run_path(str(Path(__file__).with_name("dp_newstar.py")))['run'](12)

def excludes(code, host):
    adj = graph(code)
    ranks = list(map(len,adj))
    weights = [h + (2 if h<=4 else 1 if h<=6 else 0) - 4 for h in ranks]
    for k in range(4,len(adj)+1):
        for J in combinations(range(len(adj)),k):
            if any(adj[x].intersection(J) for x in J):
                continue
            for r in (4,5):
                for L in combinations(J,r):
                    m = host-(13+8*r) + k + sum(weights[x] for x in L)
                    low = sum(ranks[x]<=3 for x in L)
                    rank2 = any(ranks[x]==2 for x in L)
                    if host==74:
                        if r==4 and (m>=39 or (m==38 and (low>=2 or rank2 or k>=6))):
                            return True
                        if r==5 and (m>=34 or (m==33 and (rank2 or k>=6))):
                            return True
                    else:
                        if r==4 and (m>=48 or (m==47 and (low>=2 or rank2 or k>=5))):
                            return True
                        if r==5 and (m>=39 or (m==38 and (low>=2 or rank2 or k>=7))):
                            return True
    return False

for row in stdin:
    n,*D_r,code = row.split()
    costs = [int(d) for d in D_r]
    for host,goal in ((74,15),(82,16)):
        if max(i+f[max(0,host-d)] for i,d in enumerate(costs,1) if d<1000)>=goal:
            continue
        if excludes(code,host):
            continue
        if D['obstruction'](*D['decode'](code)) is not None:
            print(host,goal,row,end='')
