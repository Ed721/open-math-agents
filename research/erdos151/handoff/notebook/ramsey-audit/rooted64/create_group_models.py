from pathlib import Path
import subprocess
from rooted_group_arcs import formula
from rooted_templates import decode

for order in (11,12):
    source=Path(f"rooted64-v2-output/arc-fail-{order}.g6")
    for code in sorted(source.read_text().splitlines()):
        ids, clauses = formula(code, [(0, 1)])
        data=f"p cnf {len(ids)} {len(clauses)}\n"
        data+="".join(" ".join(map(str, line))+" 0\n" for line in clauses)
        solved=subprocess.run(["./cadical","-q"],input=data,text=True,capture_output=True)
        if solved.returncode==20:
            continue
        assert solved.returncode==10
        positive={int(v) for l in solved.stdout.splitlines() if l.startswith("v ") for v in l.split()[1:] if int(v)>0}
        n, edges=decode(code)
        layouts=[]
        for g in (0,1):
            layout=""
            for u,v in sorted(edges):
                if ids[(u,v)] not in positive:
                    layout+="."
                elif ids[(g,u,v)] in positive:
                    layout+=">"
                else:
                    assert ids[(g,v,u)] in positive
                    layout+="<"
            layouts.append(layout)
        print(code,*layouts)
