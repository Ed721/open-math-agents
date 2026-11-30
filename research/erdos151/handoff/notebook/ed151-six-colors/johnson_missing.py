from itertools import combinations, product

from johnson_refined import V, bit, scan

if __name__=='__main__':
    A=frozenset((0,1,2))
    B=V-A
    def demand(e,a,b):
        return bit(e|{a},e|{b})
    forced=0
    forbidden=sum(demand(A-{a},a,b) for a in A for b in B)
    choices=[]
    for c0,c1 in combinations(V,2):
        e=frozenset((c0,c1))
        size=len(e&A)
        if size==2:
            possible=tuple(demand(e,a,b) for a,b in combinations(B,2))
            choices.append(tuple(x|y for x,y in combinations(possible,2)))
        elif size==1:
            forced |= sum(demand(e,a,b) for a,b in product(A-e,B-e))
        else:
            forced |= sum(demand(e,a,b) for a,b in product(A,B-e))
    minimum=min(scan(forced|a|b|c,forbidden)[0] for a,b,c in product(*choices))
    assert minimum==63
    print(minimum)
