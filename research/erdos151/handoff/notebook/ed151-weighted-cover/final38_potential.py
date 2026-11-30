from itertools import product
from pathlib import Path

scope = {}
src = Path(__file__).with_name('verify.py').read_text()
exec(src.split('parser = ArgumentParser()')[0], scope)
ext_lower = scope['exterior_lower']

fibers = ((1, 20), (2, 5))
kin = 14
min_degree_sum = 242
rows = tuple(range(8, 12))
for g4, g3 in product(range(21), repeat=2):
    if not g4+g3:
        continue
    subweights = [(x,y,ext_lower((4,)*x+(3,)*y))
                  for x in range(6) for y in range(9)]
    C = {d: 5*g4+8*g3-max(x*g4+y*g3 for x,y,b in subweights if b<=kin-d)
         for d in rows}
    capacity = {d:max(g4*x+g3*y for x,y,b in subweights if 4*x+3*y<=kin-d)
                for d in rows}
    for slope in range(-500, 1):
        best = slope*min_degree_sum
        for w,n in fibers:
            best += n*max(d*capacity[d]-w*C[d]-slope*d for d in rows)
        if best < 0:
            print(g4,g3,slope,best,C,capacity)
            raise SystemExit
print('no certificate')
