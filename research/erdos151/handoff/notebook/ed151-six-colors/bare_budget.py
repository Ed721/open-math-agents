M = (0,2,5,8,13,17,22,27,35,39,46,52,60,66,73,81,91,94,105,110,
     121,130,133,150)
assert all(M[k]>=6*k for k in range(20,24))
assert all(M[23]+M[k-23]+k-23>=6*k for k in range(24,40))
for k in range(13,20):
    n=M[k]+1
    assert n>6*(k-2)
    assert 2*n-3*k > 7*k-max(0,15-k)
    assert 2*n-4*k+1 > 7*(k-1)-max(0,15-k)
print('all-order cap seven verified')
