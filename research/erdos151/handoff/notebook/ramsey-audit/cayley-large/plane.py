from itertools import combinations, product

def extends(overlap, colored):
    vertices=list(product(range(3),repeat=2)) # (part, rank)
    E={frozenset((a,b)) for a,b in combinations(vertices,2) if a[0]!=b[0]}
    triangles=[tuple(frozenset(pair) for pair in combinations(abc,2))
               for abc in product(*(tuple(v for v in vertices if v[0]==p) for p in range(3)))]
    assigned={e:c for e,c in zip(overlap,colored)}

    def recurse():
        choice=None
        for t in triangles:
            values=[assigned[e] for e in t if e in assigned]
            if len(set(values))>=2:
                continue
            if len(values)==3:
                return False
            e=next(e for e in t if e not in assigned)
            if len(values)==2:
                assigned[e]=1-values[0]
                result=recurse()
                del assigned[e]
                return result
            choice=e
        if choice is None:
            return True
        for color in (0,1):
            assigned[choice]=color
            if recurse():
                del assigned[choice]
                return True
        del assigned[choice]
        return False

    return recurse()

def main():
    classes=list(combinations(range(3),2))
    allowed=[x for x in product(range(2),repeat=3) if len(set(x))==2]
    overlap=[frozenset(((i,j),(k,j))) for j in range(3) for i,k in classes]
    yes=sum(extends(overlap, (a for row in colors for a in row))
            for colors in product(allowed,repeat=3))
    print(yes,'/',len(allowed)**3)
if __name__=='__main__':main()
