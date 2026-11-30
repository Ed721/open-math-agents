from pathlib import Path
import contextlib,runpy,io
d=Path(__file__).resolve().parent
updates={}
for line in (d/'improved.dat').open():
 ratings,code=line.rstrip().rsplit(' ',1)
 updates[code]=ratings
rows=set()
for line in Path('/tmp/ed151-d12-allprofilegraphs-newstar.dat').open():
 ratings,code=line.rstrip().rsplit(' ',1)
 rows.add(updates.get(code,ratings))
(d/'partial-profiles.dat').write_text('\n'.join(sorted(rows))+'\n')
s=Path('/tmp/ed151-d12-dpnewstar.py').read_text()
start=s.index('Path(');stop=s.index('.read_text()',start)
s=s[:start]+f"Path({str(d/'partial-profiles.dat')!r})"+s[stop:]
ctx={}
exec(s.replace("if __name__=='__main__':run(12)",""),ctx)
f=ctx['run'](12)
(d/'betterflow.txt').write_text(' '.join(map(str,f)))
