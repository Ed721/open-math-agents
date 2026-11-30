from argparse import ArgumentParser
from ast import literal_eval
import re
from subprocess import TimeoutExpired
import sys

from exterior_sat import possible

parser = ArgumentParser()
parser.add_argument('--minisat', default='minisat')
parser.add_argument('--timeout', type=int, default=10)
parser.add_argument('--strong', action='store_true')
args = parser.parse_args()
seen = set()
for line in sys.stdin:
    row = re.fullmatch(r'PROFILE (\d+) (\d+) (\d+) (\([^)]*\)) (\([^)]*\))\n',line)
    if not row:
        continue
    k = int(row[2])
    exterior = literal_eval(row[4])
    if (k, exterior) in seen:
        continue
    seen.add((k, exterior))
    try:
        ans = 'SAT' if possible(exterior,k,args.timeout,args.minisat,args.strong) else 'UNSAT'
    except TimeoutExpired:
        ans = 'TIMEOUT'
    print(k, tuple(exterior.count(w) for w in (4,3,2,1)), ans, flush=True)
