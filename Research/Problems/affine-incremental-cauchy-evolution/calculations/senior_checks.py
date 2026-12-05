"""Independent finite checks for the senior mathematical synthesis. Run with SymPy 1.14."""
import json
import sympy as s

pairs = [(i, j) for i in range(4) for j in range(i, 4)]
G = s.diag(-1, 1, 1, 1)
basis = []
for i, j in pairs:
    E = s.zeros(4)
    E[i, j] = E[j, i] = 1
    basis.append(E)


def flatten(matrix):
    return s.Matrix([matrix[i, j] for i, j in pairs])


def contractions(W):
    full = s.Matrix(4, 4, lambda i, j: W[0][i, j] - int(j == 0) * sum(W[k][k, i] for k in range(4)))
    return s.Matrix(list(full)), flatten((full + full.T) / 2)


def jet_test():
    raw = []
    for alpha in range(4):
        for E in basis:
            W = [s.zeros(4) for _ in range(4)]
            W[alpha] = E
            raw.append(W)
    full, sym = zip(*(contractions(W) for W in raw))
    ranks = [s.Matrix.hstack(*v).rank() for v in (full, sym)]
    assert ranks == [13, 10]
    metric = []
    for X in basis:
        W = [s.Matrix(4, 4, lambda i, j: sum(
            G[k, ell] * (
                int(i == 0) * X[j, ell] + int(j == 0) * X[i, ell] - int(ell == 0) * X[i, j]
            ) / 2 for ell in range(4))) for k in range(4)]
        metric.append(W)
    metric_columns = [s.Matrix.vstack(*(flatten(x) for x in W)) for W in metric]
    metric_ricci = [contractions(W)[1] for W in metric]
    assert s.Matrix.hstack(*metric_columns).rank() == 10
    assert s.Matrix.hstack(*metric_ricci).rank() == 6
    W = [s.zeros(4) for _ in range(4)]
    W[1][2, 2] = 1
    assert contractions(W)[0] == s.zeros(16, 1)
    r1202, r2102 = W[1][2, 2], W[2][2, 1]
    assert r1202 + r2102 == 1
    return dict(full_ricci_rank=ranks[0], symmetric_ricci_rank=ranks[1], raw_normal_dimension=40,
                compatible_metric_second_normal_dimension=10, ricci_rank_on_that_ten_space=6,
                invisible_metric_second_normal_dimension_before_wave_gauge=4,
                ricci_invisible_shear_curvature_defect=1)


def fold_test():
    direction = s.symbols("beta")
    r = s.sqrt(2)
    critical = 1 + r
    e = s.eye(4)[:, 0]
    ell = s.Matrix([-1, 0, 0, 1])
    x = s.Matrix([0, 1, 0, 0])
    F = ell*x.T - x*ell.T
    j = G*e
    q = G[0, 0]
    seed = G - 2*j*j.T/q
    X = F*G*F.T
    trace = s.trace(X*G)

    def jet(H):
        HH = H[0, 0]
        h = H*e
        first_log = HH/(2*q) - s.trace(G*H)/2
        second_log = -HH**2/(2*q**2) + s.trace(G*H*G*H)/2
        i1 = -G*H*G
        i2 = 2*G*H*G*H*G
        A = h*j.T + j*h.T
        m1 = H-2*(A/q - HH*j*j.T/q**2)
        m2 = -2*(2*h*h.T/q - 2*HH*A/q**2 + 2*HH**2*j*j.T/q**3)
        z1 = first_log*seed + m1
        z2 = (second_log + first_log**2)*seed + 2*first_log*m1 + m2
        X1, X2 = F*i1*F.T, F*i2*F.T
        tr1, tr2 = s.trace(X1*G + X*i1), s.trace(X2*G + 2*X1*i1 + X*i2)
        t1 = X1 - (H*trace + G*tr1)/4
        t2 = X2 - (2*H*tr1 + G*tr2)/4
        return flatten(z1 + direction*t1), flatten(z2 + direction*t2)

    jac = s.Matrix.hstack(*(jet(H)[0] for H in basis))
    relative_determinant = s.factor(jac.det()/jac.subs(direction, 0).det())
    assert s.expand(relative_determinant - (1+2*direction)*(1+2*direction-direction**2)) == 0
    fold = jac.subs(direction, critical)
    H = s.zeros(4)
    H[0, 0], H[0, 3], H[3, 0], H[1, 1], H[2, 2] = r, -1, -1, 1-r, 1
    w = s.Matrix([1+r, 0, 0, 2+2*r, 0, 0, 0, 2+r, 0, 1])
    assert fold.rank() == 9 and (fold*flatten(H)).applyfunc(s.simplify) == s.zeros(10, 1)
    assert (w.T*fold).applyfunc(s.simplify) == s.zeros(1, 10)
    paired = s.simplify(w.dot(jet(H)[1].subs(direction, critical)))
    assert s.simplify(paired+6+3*r) == 0
    # A different smooth constrained event, with A=1, C=2, rho=kappa=lambda=1, scalar rate 2/3.
    v = r-1
    gamma = 1/s.sqrt(1-v*v)
    M, w0, a_squared = 2*gamma, 2*gamma*v, 2
    energy = 1/(1-v) + s.Rational(2, 9)
    H0, Z0 = -1, -s.Rational(1,9)-r/4
    assert s.simplify(M*w0-a_squared) == 0
    assert s.simplify(H0**2 + 2*H0*Z0 - energy) == 0
    bias = 2*v/(1-v)**2
    slope = s.simplify(-Z0*(1+v)**2*bias)
    assert s.simplify(bias-critical)==0 and slope.is_positive
    return dict(determinant_ratio=str(relative_determinant),critical=str(critical),rank=9,
                metric_kernel_cokernel_hessian=str(paired),new_crossing_scale_factors=[1,2],
                new_crossing_scalar_rate="2/3",new_crossing_bias_slope=str(slope))


def hyperbolic_test():
    # Shifted ADM coordinates with anisotropic spatial metric and oblique covector.
    lapse = s.Rational(3,2)
    h = s.diag(2,3,5)
    shift = s.Matrix([s.Rational(5,3),-s.Rational(2,3),s.Rational(1,3)])
    relative = s.Matrix([s.Rational(1,3),s.Rational(1,4),-s.Rational(1,8)])
    n = s.Matrix([2,-1,3])
    b = relative-shift
    a = b.dot(n)
    rate = 2*shift.dot(n)
    L = lapse**2*h.inv()*n-shift*shift.dot(n)
    delta = L.dot(n)-a*(rate+a)
    explicit = lapse**2*n.dot(h.inv()*n)-relative.dot(n)**2
    bound = (lapse**2-relative.dot(h*relative))*n.dot(h.inv()*n)
    assert delta==explicit and delta >= bound > 0
    I = s.eye(4)
    wave = s.Matrix([[rate]]).row_join(L.T).col_join(n.row_join(n*b.T - a*s.eye(3)))
    # Three distinct forced wave blocks share one physical density variable.
    B = s.diag(wave,wave,wave,-a)
    for j, c in enumerate((s.Rational(2,5),-s.Rational(3,7),s.Rational(5,4))):
        B[4*j,12] = c
    I = s.eye(13)
    P = (B**2-rate*B-L.dot(n)*I)*(B+a*I)
    assert P==s.zeros(13) and len((B+a*I).nullspace())==7
    B[2,12] += 1
    broken = (B**2-rate*B-L.dot(n)*I)*(B+a*I)
    assert broken[:,12] != s.zeros(13,1)
    return dict(adm_timelike_gap=str(delta),lower_bound=str(bound),transport_multiplicity=7,
                shared_forced_wave_count=3,witness_negative_forcing_failed=True)


if __name__ == "__main__":
    print(json.dumps({"normal_jets":jet_test(),"fold":fold_test(),"wave":hyperbolic_test()},
                     sort_keys=True,indent=2))
