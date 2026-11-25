"""Exact finite checks supporting the mathematical derivations in candidate.md.

Run with the project Python from any directory. Coordinates use cosmic time
in seconds for the three metric calculations. Slots of R are (upper,vector,
derivative,derivative), so Ric[b,d] is the trace of R[a,b,a,d].
"""
from fractions import Fraction as F
from itertools import product

I = range(4)
c = F(5)


def geometry(diagonal, first, second):
    """Evaluate connection, mixed Riemann, Ricci and Einstein at a diagonal event.

    first and second index partial derivatives of diagonal metric components.
    These fields are diagonal throughout the test charts.
    """
    def metric_d(k, a, b):
        return first.get((k, a), 0) if a == b else 0

    def metric_dd(m, k, a, b):
        return second.get((m, k, a), 0) if a == b else 0

    def connection_numerator(a, b, d):
        return metric_d(b, a, d) + metric_d(d, a, b) - metric_d(a, b, d)

    g = {a: F(diagonal[a]) for a in I}
    gamma = {(a, b, d): connection_numerator(a, b, d) / (2 * g[a])
             for a, b, d in product(I, repeat=3)}

    # Use rational arithmetic also when a derivative is zero.
    def derivative_exact(m, a, b, d):
        num_d = metric_dd(m, b, a, d) + metric_dd(m, d, a, b) - metric_dd(m, a, b, d)
        return (F(num_d, 2) - gamma[a, b, d] * metric_d(m, a, a)) / g[a]

    curvature = {}
    for a, b, mu, nu in product(I, repeat=4):
        prod = sum(gamma[a, mu, e] * gamma[e, nu, b] -
                   gamma[a, nu, e] * gamma[e, mu, b] for e in I)
        curvature[a, b, mu, nu] = derivative_exact(mu, a, nu, b) - derivative_exact(nu, a, mu, b) + prod
    ric = {(b,d): sum(curvature[a,b,a,d] for a in I) for b,d in product(I, repeat=2)}
    scalar = sum(ric[a,a] / g[a] for a in I)
    ein = {(a,b): ric[a,b] - (g[a] * scalar / 2 if a == b else 0) for a,b in product(I, repeat=2)}
    return gamma, curvature, ric, ein


def flrw(k):
    # Stereographic spatial metric q_ij = delta_ij /(1+k|x|²/4)² at x=0.
    a, vel, acc = F(2), F(3,2), -F(1,3)
    first, second = {}, {}
    for i in range(1,4):
        first[0,i] = 2 * a * vel
        second[0,0,i] = 2 * (vel**2 + a * acc)
        for j in range(1,4):
            second[j,j,i] = -k * a**2
    _, _, ric, ein = geometry([-c*c]+[a*a]*3, first, second)
    q = (vel/a)**2 + k*c*c/a**2
    assert ric[0,0] == -3*acc/a and ein[0,0] == 3*q
    for i in range(1,4):
        assert ric[i,i] == (a*acc + 2*vel**2)/c**2 + 2*k
        assert ein[i,i] == -(2*acc/a+q)*a**2/c**2
        assert all(ein[i,j] == 0 for j in I if i != j)
    print('FLRW', k, 'Gtt', ein[0,0], 'Gxx', ein[1,1])


def lapse(npp):
    n, np = F(2), F(2,3)
    gamma, r, ric, _ = geometry([-c*c*n*n,1,1,1], {(1,0):-2*c*c*n*np},
                                 {(1,1,0):-2*c*c*(np*np+n*npp)})
    assert gamma[1,0,0]/n**2 == c*c*np/n
    assert r[1,0,1,0] == c*c*n*npp and ric[0,0]/n**2 == c*c*npp/n
    if npp == 0:
        assert all(value == 0 for value in r.values()) and gamma[1,0,0] != 0
    print('lapse', npp, 'support', gamma[1,0,0]/n**2, 'Ruu', ric[0,0]/n**2)


def wave():
    # Sample the profile h(t-z/c) at a cosine maximum and a sine zero.
    ep, omega = F(1,100), F(2)
    for amplitude, hd, hdd in [(ep,0,-ep*omega**2),(0,ep*omega,0)]:
        first, second = {}, {}
        for i, sign in [(1,1),(2,-1)]:
            first[0,i], first[3,i] = sign*hd, -sign*hd/c
            second[0,0,i] = sign*hdd
            second[0,3,i] = second[3,0,i] = -sign*hdd/c
            second[3,3,i] = sign*hdd/c**2
        g = [-c*c,1+amplitude,1-amplitude,1]
        gamma, r, _, _ = geometry(g,first,second)
        assert g[1]*gamma[1,0,1] == F(hd,2)
        r_xtxt = g[1]*r[1,0,1,0]
        assert r_xtxt == -F(hdd,2) + F(hd**2,4) / g[1]
        print('TT', amplitude, 'Bxx', g[1]*gamma[1,0,1], 'Rxtxt', r_xtxt)


def other_controls():
    # At eta plus diag(1,2,3,4) contravariant variation times s, the inverse
    # metric density is |det(g^mu nu)|^(-1/2). Its slope at zero is -4.
    inv_diag = tuple(map(F,[-1,1,1,1])); variation = tuple(map(F,[1,2,3,4]))
    det = lambda entries: entries[0]*entries[1]*entries[2]*entries[3]
    determinant_slope = sum(det([variation[j] if j==i else inv_diag[j] for j in I]) for i in I)
    assert determinant_slope == -8
    assert determinant_slope/2 == -sum(variation[i]/inv_diag[i] for i in I)/2 == -4
    # Observational marginals can coincide for two different joint state sets.
    a, b = {(0,0),(1,1)}, {(0,1),(1,0)}
    assert all({s[i] for s in a}=={s[i] for s in b} for i in range(2))
    assert all(not any(all(s[i]==t[i] for i in range(2)) for t in b) for s in a)
    print('density derivative', determinant_slope/2, 'per-probe ranges equal, no shared forward map')


if __name__ == '__main__':
    other_controls()
    for k in (-1,0,1):
        flrw(k)
    for npp in (F(0),-F(1,4)):
        lapse(npp)
    wave()
