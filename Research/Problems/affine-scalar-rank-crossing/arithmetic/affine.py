"""Exact determinant, constraint, and mode checks for the affine candidate.

Run with Python 3.9 or newer. Only the standard library is required.
The finite matrix checks use determinant jets, independently of the trace formula.
"""
import json
from fractions import Fraction as Q
from itertools import permutations
from math import sqrt


def rat(value):
    return str(Q(value))


def det_jet(s, u, x, w):
    """Return the 0th, 1st and 2nd coefficients of -det(S+tX-(u+tw)(u+tw)^T)."""
    total = [Q(0), Q(0), Q(0)]
    for p in permutations(range(4)):
        inv = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
        term = [Q((-1) ** (inv + 1)), Q(0), Q(0)]
        for i, j in enumerate(p):
            coeff = (s[i][j] - u[i] * u[j],
                     x[i][j] - u[i] * w[j] - w[i] * u[j],
                     -w[i] * w[j])
            term = [sum(term[d - k] * coeff[k] for k in range(d + 1)) for d in range(3)]
        total = [a + b for a, b in zip(total, term)]
    return total


def solve(matrix, rhs):
    """Dense rational Gauss-Jordan elimination on one square system."""
    n = len(rhs)
    aug = [list(a) + [Q(b)] for a, b in zip(matrix, rhs)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if aug[j][i])
        aug[i], aug[pivot] = aug[pivot], aug[i]
        scale = aug[i][i]
        aug[i] = [z / scale for z in aug[i]]
        for j in range(n):
            if j != i:
                aji = aug[j][i]
                aug[j] = [v - aji * z for v, z in zip(aug[j], aug[i])]
    return [r[-1] for r in aug]


pairs = [(i, j) for i in range(4) for j in range(i, 4)]
sign = [-1, 1, 1, 1]


def unpack(vec):
    m = [[Q(0) for _ in range(4)] for _ in range(4)]
    for n, (i, j) in enumerate(pairs):
        m[i][j] = m[j][i] = vec[n]
    return m, vec[10:]


def derivative_dense(u0, v):
    # Orthonormal components at the event with V=1. The density is sqrt(-det K).
    x, w = unpack(v)
    u = [u0, 0, 0, 0]
    s = [[Q(sign[i] if i == j else 0) + u[i] * u[j] for j in range(4)] for i in range(4)]
    constant, linear, quadratic = det_jet(s, u, x, w)
    assert constant == 1
    return quadratic - linear ** 2 / 4


def matrix_check(volume):
    f = 1 / volume
    units = [[Q(i == j) for j in range(14)] for i in range(14)]
    diag = [derivative_dense(f, e) for e in units]
    h = [[Q(0) for _ in units] for _ in units]
    for i in range(14):
        h[i][i] = diag[i]
        for j in range(i):
            t = [a + b for a, b in zip(units[i], units[j])]
            h[i][j] = h[j][i] = (derivative_dense(f, t) - diag[i] - diag[j]) / 2
    ss = [row[:10] for row in h[:10]]
    su = [row[10:] for row in h[:10]]
    uu = [row[10:] for row in h[10:]]
    # Include coordinate pairing of symmetric off-diagonal variations twice.
    for a, (i, j) in enumerate(pairs):
        scale = 1 if i == j else 2
        for c in range(10):
            x, _ = unpack(units[c])
            tr = sum(sign[n] * x[n][n] for n in range(4))
            f_ij = Q(sign[i] if i == j else 0) * tr / 2 - sign[i] * sign[j] * x[i][j]
            assert ss[a][c] == scale * f_ij / 2
        for v in range(4):
            x, _ = unpack(units[a])
            tr = sum(sign[n] * x[n][n] for n in range(4))
            f_v0 = Q(sign[0] if v == 0 else 0) * tr / 2 - sign[v] * sign[0] * x[v][0]
            assert su[a][v] == -f * f_v0
    inverse_mixed = [solve(ss, [row[j] for row in su]) for j in range(4)]
    norm = 1 - f ** 2
    for i in range(4):
        for j in range(4):
            gij = Q(sign[i] if i == j else 0)
            assert uu[i][j] == -norm * gij
            assert uu[i][j] - sum(su[n][i] * inverse_mixed[j][n] for n in range(10)) == -gij
    # Four column independence of the mixing: rows 00,01,02,03 give a nonsingular minor.
    for col in range(4):
        assert solve(su[:4], [su[row][col] for row in range(4)]) == [Q(i == col) for i in range(4)]
    return {"a_cubed": rat(volume), "S_time_time": rat(f ** 2 - 1),
            "H_squared": rat((2 + f**2) / 3), "frozen_factor": rat(norm),
            "S_rank": 3 if norm == 0 else 4, "S_S_rank": 10, "S_u_rank": 4,
            "frozen_u_rank": 0 if norm == 0 else 4, "fixed_P_rank": 4,
            "independent_hessian_entries": 105}


def source_pump(volume):
    """Return (z''/z)/a^2 using z(x) and conformal dx/deta, x=a^3."""
    x = volume
    d = 2 * x**2 + 1
    b = 1 / (3 * x) - 2 * x / d
    db = -1 / (3 * x**2) - 2 / d + 8 * x**2 / d**2
    log_speed = 1 / (3 * x) + 2 * x / d
    return 3 * d * (b * b + db + b * log_speed)


def flat_gauge_mass(volume):
    """Return a''/(a^3) - m_Q^2 from lapse, shift and Klein-Gordon constraints."""
    f = 1 / volume
    h2 = (2 + f**2) / 3
    epsilon = f**2 / h2
    return 2 * h2 - f**2 - 2 * f**2 * (3 - epsilon)


def crossing():
    # In spatially flat gauge Q=-v/a; coordinates are reconstructed cosmic time.
    k, a, H, f = [Q(n) for n in (2, 1, 1, 1)]
    hdot, fdot = -f*f, -3*H*f
    q, qdot = -1 / a, H / a
    c = f / H  # kappa=2
    cdot = fdot / H - f * hdot / H**2
    lapse = c * q
    lapse_dot = cdot * q + c * qdot
    shift_laplacian = -c * qdot + (f*f/H - 3*H) * lapse
    qddot = f * (lapse_dot + shift_laplacian) - 3 * H * qdot - k*k/a**2 * q
    metric_accel = -a**3 * (qddot + 3*H*qdot + (2*H**2 + hdot)*q)
    source_accel = source_pump(Q(1)) - k*k
    assert (qddot, metric_accel, source_accel) == (5, -7, -7)
    assert (lapse, lapse_dot, shift_laplacian) == (-1, 3, 1)
    # Transform the canonical (1,0) data to uniform-field coordinates.
    z = a * f / H
    log_z_dot = H + fdot / f - hdot / H
    curvature = 1 / z
    curvature_dot = -log_z_dot * curvature
    comoving_lapse = curvature_dot / H
    comoving_shift = -(k*k*curvature/(a*a*H) - hdot*curvature_dot/H**2) * a*a/(k*k)
    ricci00 = -4 * comoving_lapse  # delta Ric_00 = κV delta g_00 in this gauge
    slice_curvature = 4 * k*k*curvature/(a*a)
    assert (comoving_lapse, comoving_shift, ricci00, slice_curvature) == (1, Q(-5,4), -4, 16)
    return {"conformal_pump":rat(source_pump(Q(1))), "flat_gauge_Q_ddot":rat(qddot),
            "metric_v_second":rat(metric_accel), "affine_branch_v_second":rat(source_accel),
            "uniform_phi_Ricci00_perturbation":rat(ricci00), "slice_curvature_amplitude":rat(slice_curvature),
            "uniform_phi_lapse":rat(comoving_lapse), "uniform_phi_shift_potential":rat(comoving_shift)}


def transfer(k, end, n=600):
    def flow(x, state):
        a = x ** (1/3)
        deta_dx = 1 / (sqrt(3 * (2*x*x + 1)) * a)
        omega2 = k*k - a*a*source_pump(x)
        v, vp, w, wp = state
        return [deta_dx*vp, -deta_dx*omega2*v, deta_dx*wp, -deta_dx*omega2*w]

    x, state = 1., [1., 0., 0., 1.]
    step = (end - x) / n
    max_dev = 0.
    for index in range(n):
        b1 = flow(x, state)
        b2 = flow(x+step/2, [u+step*v/2 for u,v in zip(state,b1)])
        b3 = flow(x+step/2, [u+step*v/2 for u,v in zip(state,b2)])
        b4 = flow(x+step, [u+step*v for u,v in zip(state,b3)])
        state = [u + step*(p+2*q+2*r+s)/6 for u,p,q,r,s in zip(state,b1,b2,b3,b4)]
        x = 1 + (index+1)*step
        wr = state[0]*state[3] - state[1]*state[2]
        max_dev = max(max_dev,abs(wr-1))
    assert max_dev < 1e-10
    return {"k":k,"a_cubed":end,"steps":n,"max_W_error":max_dev,"endpoint":state}


def main():
    points = (Q(3,4), Q(1), Q(4,3))
    assert all(source_pump(x) == flat_gauge_mass(x) for x in points)
    print(json.dumps({"determinant_checks":[matrix_check(x) for x in points],
                      "source_and_flat_gauge_crossing":crossing(),
                      "Wronskian_checks":[transfer(k,x) for k in (0.25,2.,5.) for x in (.75,4/3)]},
                     indent=2,sort_keys=True))


if __name__ == "__main__":
    main()

