from local import *
from random import Random
n=int(sys.argv[1]);rng=Random(16);lib={}
for code in Path(f'graphs-{n}.g6').read_text().split():
 _,E=read(code)
 choices=sorted(col(n,E),key=lambda R:(len(R),-max([sum(v in e for e in R) for v in range(n)]+[0]),sorted(R)))
 lib[code]=(E,choices)
p=IDPool();budget=1000;cache={};checked=0
with Solver(name='cadical195') as master:
 for code,(E,choices) in lib.items():
  master.add_clause([p.id((code,k)) for k in range(len(choices))])
  master.set_phases([p.id((code,0))]+[-p.id((code,k)) for k in range(1,len(choices))])
 while master.solve():
  pos=set(master.get_model());cand={code:next(k for k in range(len(lib[code][1])) if p.id((code,k)) in pos) for code in lib}
  print('try',checked,cand,flush=True)
  ok=True
  for i,code in enumerate(lib):
   for other in list(lib)[i:]:
    a,b=cand[code],cand[other];key=(code,a,other,b)
    if key not in cache:
     E,choices=lib[code];F,cs=lib[other]
     ct,w=bad((n,E,choices[a]),(n,F,cs[b]));cache[key]=(w is None,ct);checked+=1
    good,ct=cache[key]
    if not good:
     master.add_clause([-p.id((code,a)),-p.id((other,b))]);ok=False
     print('reject',key,ct,flush=True);break
   if not ok:break
  if ok:
   print('portfolio',[(code,sorted(lib[code][1][a])) for code,a in cand.items()],flush=True)
   print('verified',checked,sum(b for g,b in cache.values()),flush=True);break
 else:print('no portfolio',checked,flush=True)
