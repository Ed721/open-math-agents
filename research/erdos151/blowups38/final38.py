from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter
from pathlib import Path
import re

from exterior_sat import possible

parser = ArgumentParser()
parser.add_argument('profiles', type=Path)
parser.add_argument('--minisat', default='minisat')
args = parser.parse_args()
profiles = Counter()
exteriors = set()
exception = (4,)*5+(3,)*8
for line in args.profiles.read_text().splitlines():
    row = re.fullmatch(r'PROFILE (\d+) (\d+) (\d+) (\([^)]*\)) (\([^)]*\))', line)
    if not row or int(row[1]) != 38:
        continue
    budget, core_order = int(row[2]), int(row[3])
    exterior, core = literal_eval(row[4]), literal_eval(row[5])
    exteriors.add((budget, exterior))
    profiles[budget] += 1
    if exterior == exception:
        assert (budget,core_order,core)==(14,25,(2,)*5+(1,)*20)

assert profiles == {13: 1, 14: 70}
assert len(exteriors) == 57
for budget, exterior in sorted(exteriors):
    if exterior == exception:
        continue
    assert not possible(exterior,budget,timeout=120,executable=args.minisat,strong=True), (budget,exterior)
    print(budget, tuple(exterior.count(w) for w in (4,3,2,1)), 'UNSAT',flush=True)
