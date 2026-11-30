"""Integer enclosures for the modulus-three Buchstab and prime-product bounds."""

from functools import lru_cache

SCALE = 10**10


def ceil_ratio(a, b):
    return -(-a // b)


def linear_sieve_enclosures(steps, maximum):
    """Bounds for i times exp(-gamma) times F(i/steps) and f(i/steps)."""
    big_low, big_high, small_low, small_high = (
        [0] * (maximum + 1) for _ in range(4)
    )
    for i in range(1, maximum + 1):
        if i <= 3 * steps:
            big_low[i] = big_high[i] = 2 * steps * SCALE
        else:
            left, right = i - steps - 1, i - steps
            big_low[i] = big_low[i - 1] + small_low[left] // left
            big_high[i] = big_high[i - 1] + ceil_ratio(small_high[right], right)
        if i > 2 * steps:
            left, right = i - steps - 1, i - steps
            small_low[i] = small_low[i - 1] + big_low[right] // right
            small_high[i] = small_high[i - 1] + ceil_ratio(big_high[left], left)
    return big_high, small_low


def partial_sieve(grid, plus, minus, level):
    """Raise the inert cutoff one exponent cell at a time."""
    refined = 25
    upper_f, lower_f = linear_sieve_enclosures(refined * plus, refined * level)
    low, high = [0] * (level + 1), [0] * (level + 1)
    for j in range(1, level + 1):
        k = refined * j
        low[j] = grid * lower_f[k] // (2 * plus * k)
        high[j] = ceil_ratio(grid * upper_f[k], 2 * plus * k)
    for i in range(plus, minus):
        new_low, new_high = [0] * (level + 1), high.copy()
        # Alternating-series bounds for log(1+1/i)/2.
        wl = SCALE * (2 * i - 1) // (4 * i**2)
        wu = ceil_ratio(SCALE * (6 * i**2 - 3 * i + 2), 12 * i**3)
        for j in range(i + 2, level + 1):
            rem = j - i - 1
            new_low[j] = max(0, low[j] - ceil_ratio(wu * high[rem], SCALE))
            new_high[j] = high[j] - wl * new_low[rem] // SCALE
        low, high = new_low, new_high
    return low[level], high[level]


def profile_cost(grid, plus, minus, retain):
    """Upper endpoint enclosure for the convolution densities of prime factors."""
    @lru_cache(maxsize=None)
    def cumulative(j, k):
        if j == k == 0:
            return [SCALE] * (grid + 1)
        prev_minus = cumulative(j - 1, k) if j else None
        prev_plus = cumulative(j, k - 1) if k else None
        total = [0] * (grid + 1)
        for i in range(j * minus + k * plus, grid):
            upper_numerator = (prev_minus[i + 1 - minus] if j else 0)
            upper_numerator += (prev_plus[i + 1 - plus] if k else 0)
            total[i + 1] = total[i] + ceil_ratio(upper_numerator, 2 * i)
        return total

    def density(j, k):
        numer = cumulative(j - 1, k)[grid - minus] if j else 0
        numer += cumulative(j, k - 1)[grid - plus] if k else 0
        return ceil_ratio(numer, 2)

    wrong_class = sum(
        density(j, k)
        for j in range(2, grid // minus + 1, 2)
        for k in range((grid - j * minus) // plus + 1)
    )
    excess_split = sum(density(0, k) for k in range(retain + 1, grid // plus + 1))
    return wrong_class, excess_split


if __name__ == '__main__':
    print('All coefficients below have denominator', SCALE)
    print('plus/1000 minus/1000 lower wrong_class excess4 net4 net3')
    for plus, minus in [(28, 385), (32, 385), (60, 360), (66, 350)]:
        lower, _ = partial_sieve(2000, 2 * plus, 2 * minus, 998)
        wrong, excess4 = profile_cost(10000, 10 * plus, 10 * minus, 4)
        _, excess3 = profile_cost(10000, 10 * plus, 10 * minus, 3)
        print(plus, minus, lower, wrong, excess4,
              lower - 4 * (wrong + excess4), lower - 4 * (wrong + excess3))
