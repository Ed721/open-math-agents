from argparse import ArgumentParser

from exterior_sat import possible

parser = ArgumentParser()
parser.add_argument('--minisat', default='minisat')
args = parser.parse_args()
for counts in ((6,7,2,1), (6,6,4,0), (5,8,3,0), (6,7,2,0)):
    ext = tuple(w for w,c in zip((4,3,2,1),counts) for _ in range(c))
    assert not possible(ext, 14, timeout=30, executable=args.minisat), counts
    print(counts, 'UNSAT')
