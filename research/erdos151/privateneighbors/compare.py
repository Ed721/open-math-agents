"""Check the finite comparisons using the private-neighbor augmentation lemma."""
# Lower bounds on M(k) from explicit Ramsey witnesses or elementary gluing.
WITNESSES = (
    0, 2, 5, 8, 13, 17, 22, 27, 35, 39, 46, 52, 60, 66, 73, 81, 91,
    98, 105, 110, 121, 130, 136, 150, 159, 162, 0, 180, 193, 198, 209,
    218, 229, 238, 252, 260, 271, 280, 293, 304, 316, 326, 339, 347,
    363, 370,
)
M = list(WITNESSES)
for k in range(1, len(M)):
    M[k] = max([M[k], M[k-1]+1] +
               [M[k-i]+M[i]+i for i in range(1, k//2+1)])

def ceil_div(x, y):
    return -(-x//y)

def excludes(k, bare, ambient, order):
    degree = min(k, ambient)
    divisor = degree + (5 if bare == 0 else bare+6)
    if 4*order > k*divisor:
        return True
    for first in range(ceil_div(2*order, degree+4), k+1):
        remain = max(0, order-(bare+1)*first)
        for second in range(k-first+1):
            slack = (degree+3)*second-2*remain
            if slack < max(0, second-(2*first)//3):
                continue
            extra = ceil_div(2*max(0, second-slack), degree+2)
            if first+second+extra <= k:
                return False
    return True

assert all(M[k] >= (25*k)//4 for k in range(23,46))
for b,d in [(0,20),(1,18),(2,17),(3,12),(4,10),(5,9)]:
    assert all(excludes(k,b,d,M[k]+1) for k in range(13,23)), (b,d)
    print('all orders', b, d)
print('Unrestricted ambient degrees, excluded k with n > M(k):')
for b in range(4):
    print(b,[k for k in range(13,24) if excludes(k,b,k,M[k]+1)])
