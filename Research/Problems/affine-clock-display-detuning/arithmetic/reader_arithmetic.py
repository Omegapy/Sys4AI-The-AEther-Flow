"""Independent rational checks using only equations printed on pages 6 and 7."""

from fractions import Fraction as Q


def atan_interval(x, terms):
    value = sum((-1) ** k * x ** (2*k + 1) / (2*k + 1) for k in range(terms))
    next_term = (-1) ** terms * x ** (2*terms + 1) / (2*terms + 1)
    return tuple(sorted((value, value + next_term)))


def log_interval(x, terms):
    u = (x - 1) / (x + 1)
    t = abs(u)
    partial = 2 * sum(t ** (2*k + 1) / (2*k + 1) for k in range(terms))
    remainder = 2*t ** (2*terms + 1) / ((2*terms + 1) * (1 - t*t))
    if u < 0:
        return -partial - remainder, -partial
    return partial, partial + remainder


def primitive_derivative(y):
    d = 1 + y*y
    poly = 11*y**3 - 8*y*y + 21*y + 12
    dpoly = 33*y*y - 16*y + 21
    return (12 / (125 * (y + Q(1, 2))) - 12*y / (125*d)
            + Q(73, 375) / d + (dpoly*d - 4*y*poly) / (75*d**3))


def main():
    for i in range(1, 8):
        y = Q(i)
        assert primitive_derivative(y) == 2*(y*y - 1)**2 / (3*(2*y + 1)*(y*y + 1)**3)
    print('Printed primitive derivative: seven exact zero residuals, y = 1 through 7.')

    log_w = log_interval(Q(578, 585), 96)
    t = tuple(a / 3 for a in log_interval(Q(17, 3), 96))
    a = atan_interval(Q(1, 2), 96)
    b = atan_interval(Q(1, 5), 96)
    w = tuple(Q(6, 125)*log_w[i] + Q(73, 375)*(a[i] + b[i]) - Q(1309, 12675) for i in (0, 1))
    assert min(t) > 0 and min(w) > 0
    lower = Q(513, 8) * w[0] / t[1]
    upper = Q(513, 8) * w[1] / t[0]
    assert Q('2.753878223195834') < lower < upper < Q('2.753878223195835')
    print('S: printed strict 15-decimal enclosure verified with rational intervals.')

    phase = Q(513, 4)
    shifts = [(0, 0), (-upper, -lower), (lower, upper)]
    printed = {
        2500: [('128.3481765', '128.6518235'), ('125.5942983', '125.8979453'), ('131.1020547', '131.4057017')],
        1125: [('128.2848367', '128.7151633'), ('125.5309585', '125.9612851'), ('131.0387149', '131.4690415')],
    }
    for denom, rows in printed.items():
        error = phase * Q(99, 98) / denom
        for (lo, hi), (lo_str, hi_str), count in zip(shifts, rows, [128, 125, 131]):
            start = Q(3, 20) + phase + lo - error
            end = Q(7, 20) + phase + hi + error
            assert Q(lo_str) < start < end < Q(hi_str)
            assert count + Q(1, 26) < start < end < count + 1 - Q(1, 26)
            if denom == 1125:
                assert min(start - count - Q(1, 26), count + 1 - Q(1, 26) - end) > Q('0.0002534')
    print('All six outward intervals and both count boxes passed; expanded clearance > 0.0002534 cycle.')

    shift = phase / 1080
    a_min = Q(7, 20) + phase - upper + shift * Q(97, 98)
    a_max = Q(7, 20) + phase - lower + shift
    b_min = Q(3, 20) + phase + lower - shift * Q(99, 98)
    b_max = Q(3, 20) + phase + upper - shift
    assert Q('125.9636600') < a_min <= a_max < Q('125.9648718')
    assert Q('131.0339164') < b_min <= b_max < Q('131.0351283')
    za, zb = 126 - Q(1, 27), 131 + Q(1, 27)
    assert a_min - za > Q('0.0006970') and zb - b_max > Q('0.0019088')
    assert (2 - Q(1, 716)) * za == Q(1007, 4)
    assert (2 + Q(19, 14152)) * zb == Q(1049, 4)
    print('Larger-error test phases, both outward stop intervals and both strict margins passed.')


if __name__ == '__main__':
    main()
