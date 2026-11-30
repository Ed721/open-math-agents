from itertools import product
p=31
steps=(1,2,4,8,16)
def edge(a,b):return tuple(sorted((a,b)))
base={edge(x,(x+a)%p) for x in range(p) for a in steps}
extra=[edge(x,(x+5)%p) for x in range(p)]
requirements=[(ab,[ (edge(ab[0],z),edge(ab[1],z)) for z in range(p)
                 if edge(ab[0],z) in base and edge(ab[1],z) in base]) for ab in extra]
for shifts in product(range(7), repeat=5):
    phases=[0]
    ok=True
    for i in range(5):
        j=(i+1)%5
        q=((shifts[i]-1)*16-shifts[j])%31%2
        need=phases[i]^1^q
        if j:
            phases.append(need)
        elif need!=phases[0]:
            ok=False
    if not ok:continue
    colors={edge(x,(x+a)%p):(((x*pow(a,-1,p)-shifts[i])%p)%2)^phases[i]
            for i,a in enumerate(steps) for x in range(p)}
    for ab, opts in requirements:
        found={colors[e] for e,f in opts if colors[e]==colors[f]}
        if len(found)>1:break
        colors[ab]=1-next(iter(found)) if found else 0
    else:
        print(shifts, phases, 'extra bits', ''.join(str(colors[e]) for e in extra))
        break
else:print('no shifted parity palette')
