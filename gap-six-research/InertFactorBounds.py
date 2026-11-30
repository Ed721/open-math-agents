"""Rational bounds for one inert factor and a restricted split cofactor."""

from fractions import Fraction as Q
from math import isqrt

SCALE = 10**12


def ceil_div(a, b):
    return -(-a // b)


def sqrt_ends(x):
    r = isqrt(x.numerator * SCALE**2 // x.denominator)
    return Q(r, SCALE), Q(r + 1, SCALE)


def log_bound(x, upper):
    y = (x - 1) / (x + 1)
    if upper:
        t = ceil_div(y.numerator * SCALE, y.denominator)
    else:
        t = y.numerator * SCALE // y.denominator
    z = Q(t, SCALE)
    term = z
    result = 0
    for k in range(18):
        result += 2 * term / (2*k + 1)
        term *= z*z
    if upper:
        result += 2 * term / (37 * (1-z*z))
    return result


def f_bound(s, upper):
    # The functions here have been divided by exp(EulerGamma/2).
    root = sqrt_ends(s)
    shift = sqrt_ends(s-1)
    pi_bound = Q(314159, 100000) if upper else Q(314160, 100000)
    i = int(upper)
    den = sqrt_ends(pi_bound * s)[1-i]
    return 2 * log_bound(root[i] + shift[i], upper) / den


def vector_lower():
    s, plus = Q(242,225), Q(3)
    fminus, fplus = f_bound(s, False), f_bound(plus, False)
    pi_lower = Q(314159, 100000)
    fminus_upper = 2 / sqrt_ends(pi_lower*s)[0]
    panels, integral_units = 1024, 0
    for j in range(panels):
        left, right = 2 + Q(j,panels), 2 + Q(j+1,panels)
        val = f_bound(right-1, True) / (2 * sqrt_ends(left)[0])
        integral_units += ceil_div(val.numerator * SCALE, val.denominator)
    fplus_upper = (2/sqrt_ends(pi_lower)[0] + Q(integral_units, SCALE*panels)) / sqrt_ends(plus)[0]
    bound = (fminus * fplus_upper + fplus * fminus_upper - fminus_upper * fplus_upper)
    return bound / (2*sqrt_ends(Q(45,100)*Q(5,1000))[1])


def profile_cells(grid, cutoff, minimum):
    """Upper density on each panel for at least 'minimum' split factors."""
    sums = [0] * (grid + 1)
    for k in range(1, minimum + 1):
        previous, sums = sums, [0] * (grid + 1)
        densities = [0] * grid
        for i in range(k*cutoff, grid):
            if k == 1:
                mass = SCALE + sums[i+1-cutoff]
            else:
                mass = previous[i+1-cutoff]
            densities[i] = ceil_div(grid*mass, 2*i)
            sums[i+1] = sums[i] + ceil_div(densities[i], grid)
    return densities


def cost(grid, start, end, densities):
    return sum(ceil_div(densities[grid-i-1], 2*i) for i in range(start, end))


if __name__ == '__main__':
    m = vector_lower()
    main = m.numerator * SCALE // m.denominator
    grid = 100000
    all_split = profile_cells(grid, 500, 1)
    six_split = profile_cells(grid, 500, 6)
    print('denominator', SCALE, 'partial lower', main)
    for endpoint in (50050, 50100, 50200, 50300, 50500):
        band = cost(grid, 45000, endpoint, all_split)
        tail = cost(grid, endpoint, grid, six_split)
        print(endpoint, band, tail, main-4*(band+tail))
