import contextlib,io,runpy
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
 f=runpy.run_path('/tmp/ed151-d12-dpnewstar.py')['run'](12)
path=Path('/tmp/ed151-local-envelope')
(path/'flow.txt').write_text(' '.join(map(str,f)))
targets={67:14,74:15,75:15,76:15,82:16,83:16,111:20,112:20,137:23,167:27}
counts={n:0 for n in targets}
with (path/'candidates.dat').open('w') as out:
 for line in open('/tmp/ed151-d12-allprofilegraphs-newstar.dat'):
  q,*D,code=line.split();D=list(map(int,D))
  failed=[n for n,t in targets.items() if all(r+f[max(0,n-c)]<t for r,c in enumerate(D,1) if c<1000)]
  for n in failed:counts[n]+=1
  if failed:out.write(line)
print(counts)
