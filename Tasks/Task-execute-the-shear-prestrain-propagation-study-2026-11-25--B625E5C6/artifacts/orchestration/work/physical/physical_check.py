"""Exact checks for the independent volume-readout and wavefront argument.

Run from the project root with the local Python interpreter. Values are in
reference units. The all-state arguments and scope are in first.md.
"""
from fractions import Fraction as F


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det3(columns):
    a, b, c = columns
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - b[0] * (a[1] * c[2] - a[2] * c[1])
        + c[0] * (a[1] * b[2] - a[2] * b[1])
    )


def check(stretch, n):
    mu, bulk = F(1), F(5, 3)
    ell = bulk - 2 * mu / 3
    h, a = ell + 2 * mu, ell + mu
    delta = stretch**2 - 1
    assert abs(delta) < F(1, 13)
    assert dot(n, n) == 1
    c, s, _ = n
    scales = (stretch, F(1), F(1))
    w = tuple(ni / fi for ni, fi in zip(n, scales, strict=True))
    v = tuple(ni * fi for ni, fi in zip(n, scales, strict=True))
    tau = delta * (ell + 2 * mu * c**2) / 2
    b = mu * delta
    axial = (F(1), F(0), F(0))

    def acoustic(p):
        return tuple(
            tau * pi + mu * fi**2 * pi + a * vi * dot(v, p)
            for pi, fi, vi in zip(p, scales, v, strict=True)
        )

    p_sh = (F(0), F(0), F(1))
    assert acoustic(p_sh) == tuple((mu + tau) * q for q in p_sh)
    assert dot(p_sh, w) == 0
    assert dot(v, w) == 1
    z = (-s, c / stretch, F(0))
    assert dot(z, w) == 0
    assert dot(z, acoustic(w)) == -h * delta * c * s / stretch
    amp = (F(2, 3), F(-3, 7), F(1, 5))
    step = F(3, 41)
    cols = [
        tuple((scales[j] if i == j else F(0)) + step * amp[i] * n[j]
              for i in range(3))
        for j in range(3)
    ]
    assert det3(cols) == stretch * (1 + step * dot(amp, w))
    assert tuple(k * f for k, f in zip(w, scales, strict=True)) == n

    trace = b + a * dot(v, v)
    def residual(excess):
        return excess**2 - trace * excess + b * a * s**2

    assert residual(b * s**2) == -mu * h * delta**2 * c**2 * s**2
    assert residual(trace - b * s**2) == residual(b * s**2)
    if s == 0:
        assert residual(F(0)) == 0
        assert acoustic((F(0), F(1), F(0)))[1] == mu + tau
    elif c == 0:
        assert residual(b) == 0 and residual(a) == 0
        assert acoustic(axial)[0] == mu + tau + b
    else:
        assert residual(b * s**2) < 0


def main():
    axes = [(F(1), F(0), F(0)), (F(-1), F(0), F(0)), (F(0), F(1), F(0))]
    oblique = [(F(3, 5), F(4, 5), F(0)), (F(-3, 5), F(4, 5), F(0))]
    for stretch in (F(99, 100), F(101, 100)):
        for normal in axes + oblique:
            check(stretch, normal)
    print("10 exact state/direction cases passed for the physical readouts and sheet tests.")


if __name__ == "__main__":
    main()
