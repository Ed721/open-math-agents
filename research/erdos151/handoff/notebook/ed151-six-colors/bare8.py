edge_lower = dict(enumerate((321,334,350,365,381,398,415),66))
for n in range(69,73):
    row=[]
    for a in (12,13):
        minimum_bare = 2*n - (52 if a==12 else 39)
        for active in range(1,(8*a-minimum_bare)//3+1):
            m=n-active
            lost=8*active + 2*max(0,minimum_bare-8*(a-active))
            weighted_upper=18*m+3*(n-21)-lost
            row.append((a,active,weighted_upper-4*edge_lower[m]))
    assert max(gap for a,active,gap in row)<0
    print(n,row)
