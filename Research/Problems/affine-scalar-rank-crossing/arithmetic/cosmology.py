"""Reproduce the affine Hessians and independent mode calculations with Python 3."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
from math import log, sqrt
import json


class Jet:
    """Coefficients of 1, x, y, xy with x*x=y*y=0."""
    def __init__(self, value, x=0, y=0, xy=0):
        self.v, self.x, self.y, self.xy = map(F, (value, x, y, xy))

    def __add__(self, other):
        if not isinstance(other, Jet):
            other = Jet(other)
        return Jet(self.v + other.v, self.x + other.x, self.y + other.y,
                   self.xy + other.xy)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.v, -self.x, -self.y, -self.xy)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if not isinstance(other, Jet):
            other = Jet(other)
        return Jet(self.v * other.v, self.v * other.x + self.x * other.v,
                   self.v * other.y + self.y * other.v,
                   self.v * other.xy + self.x * other.y + self.y * other.x
                   + self.xy * other.v)

    __rmul__ = __mul__


N = 4
indices = range(N)
pairs = list(combinations_with_replacement(indices, 2))
lorentz = (-1, 1, 1, 1)
perms = []
for perm in permutations(indices):
    inversions = sum(perm[i] > perm[j] for i in indices for j in range(i + 1, N))
    perms.append((perm, (-1) ** inversions))


def second(s, first, other):
    """Mixed derivative of sqrt(-det(S-u*u)) in orthonormal coordinates."""
    u = [Jet(s if i == 0 else 0, first == 10 + i, other == 10 + i)
         for i in indices]
    matrix = [[None] * N for _ in indices]
    for m, (i, j) in enumerate(pairs):
        support = lorentz[i] if i == j else 0
        if i == j == 0:
            support += s*s
        entry = Jet(support, m == first, m == other) - u[i]*u[j]
        matrix[i][j] = matrix[j][i] = entry
    det = Jet(0)
    for perm, sign in perms:
        term = Jet(sign)
        for i, j in enumerate(perm):
            term = term * matrix[i][j]
        det = det + term
    positive = -det
    assert positive.v == 1
    return positive.xy / 2 - positive.x * positive.y / 4


def solve(matrix, vector):
    """Exact Gauss-Jordan solve."""
    rows = [list(row) + [entry] for row, entry in zip(matrix, vector)]
    n = len(rows)
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        pivot = rows[i][i]
        rows[i] = [entry / pivot for entry in rows[i]]
        for j in range(n):
            if i != j:
                coeff = rows[j][i]
                rows[j] = [a - coeff * b for a, b in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def bilinear(mat, x, y):
    return sum(a * entry * b for i, a in enumerate(x)
               for entry, b in zip(mat[i], y))


def inertia_in_basis(mat, basis):
    diagonal = [bilinear(mat, v, v) for v in basis]
    assert all(bilinear(mat, v, other) == 0 for i, v in enumerate(basis)
               for other in basis[i+1:])
    return (sum(x > 0 for x in diagonal), sum(x < 0 for x in diagonal),
            sum(x == 0 for x in diagonal))


def curvature_axes():
    """Three traceless symmetric diagonals, the trace and six shears."""
    def diag(vals):
        return [vals[i] if i == j else 0 for i, j in pairs]
    basis = [diag(lorentz), diag((0,1,-1,0)), diag((0,1,1,-2)),
             diag((3,1,1,1))]
    for m, (i, j) in enumerate(pairs):
        if i != j:
            basis.append([int(k == m) for k in range(10)])
    return basis


def matrix_controls(r):
    s = 1/r
    hess = [[second(s, i, j) for j in range(14)] for i in range(14)]
    curvature = [row[:10] for row in hess[:10]]
    mix = [row[10:] for row in hess[:10]]
    fixed = [row[10:] for row in hess[10:]]
    signs = inertia_in_basis(curvature, curvature_axes())
    assert signs == (4,6,0)
    # The determinant calculation and the analytic mixed block use different algorithms.
    for m,(i,j) in enumerate(pairs):
        expected = [s/2 if i == j else 0] + [
            -s if i == 0 and j == b else 0 for b in (1,2,3)]
        assert mix[m] == expected
    mixed_cols = [[row[j] for row in mix] for j in indices]
    inv_mixed_cols = [solve(curvature, col) for col in mixed_cols]
    schur = [[fixed[i][j] - sum(a*b for a,b in zip(mixed_cols[i], inv_mixed_cols[j]))
              for j in indices] for i in indices]
    axes = [[int(i == j) for j in indices] for i in indices]
    assert fixed == [[-(1-s*s)*lorentz[i] if i == j else 0 for j in indices]
                     for i in indices]
    assert schur == [[-lorentz[i] if i == j else 0 for j in indices] for i in indices]
    # Four independent rows for u0,u1,u2,u3.
    minor = [mix[pairs.index((0,b))] for b in indices]
    solve(minor, [1,0,0,0])
    eps = 3*s*s/(2+s*s)
    return dict(r=str(r), det_S=str(1-r*r), det_K=str(-r*r), epsilon=str(eps),
                SS=signs, mixed_rank=4, uu=inertia_in_basis(fixed, axes),
                uu_at_fixed_P=inertia_in_basis(schur, axes))


def metric_log_pump(y):
    """Conformal pump in units of a², from d/dt log(a*s/H)."""
    H2 = (2+y)/3
    eps = y/H2
    # f=H(eps-2), epsdot=2 H eps(eps-3).
    f_dot = -y*(eps-2) + 2*H2*eps*(eps-3)
    return f_dot + H2*(eps-2)**2 + H2*(eps-2)


def flat_source_pump(y):
    """Conformal pump in units of a² from the flat-gauge scalar flux."""
    H2 = (2+y)/3
    # m=kappa*s/(2H); delta flux gives the flat field mass -2*s*m*H*(eps-3).
    mass = -2*y*(y/H2 - 3)
    return 2*H2 - y - mass


def crossing(x, vprime, k2):
    """Flat-gauge trace-reversed constraint and affine-current evolution."""
    Q = -x
    Qdot = x - vprime
    alpha = Q
    adot = -2*Q + Qdot
    lap_shift = -Qdot - 2*alpha
    Qddot = -3*Qdot - k2*Q + adot + lap_shift
    v2 = -(Qddot + 3*Qdot + Q)
    R = x
    Rdot = vprime+x
    # From comoving ADM: A=Rdot/H and lap(shift)=eps Rdot+k^2 R/H.
    return dict(v2=v2, Q=Q, Qdot=Qdot, alpha_flat=alpha, lap_shift_flat=lap_shift,
                Qddot=Qddot, alpha_comoving=Rdot, lap_shift_comoving=Rdot+k2*R,
                slice_curvature=4*k2*R)


def rhs(n, state, k, *, route):
    """Integrate in n=log(a); the second coordinate is the conformal velocity."""
    from math import exp
    a=exp(n); y=a**(-6); H=sqrt((2+y)/3); aH=a*H
    pump = flat_source_pump(y) if route == 'flux' else metric_log_pump(y)
    q = (a*a*pump-k*k)/aH
    X, Xp, Y, Yp = state
    return (Xp/aH,q*X,Yp/aH,q*Y)


def integrate(r, steps, route, k=2):
    state=(1.,0.,0.,1.)
    h=log(float(r))/(3*steps)
    def shifted(u, slope, scale):
        return tuple(i+scale*j for i,j in zip(u,slope))
    for j in range(steps):
        n=j*h
        a=rhs(n,state,k,route=route)
        b=rhs(n+h/2,shifted(state,a,h/2),k,route=route)
        c=rhs(n+h/2,shifted(state,b,h/2),k,route=route)
        d=rhs(n+h,shifted(state,c,h),k,route=route)
        state=tuple(i+h*(j+2*l+2*m+n)/6 for i,j,l,m,n in zip(state,a,b,c,d))
    return state


def main():
    controls = [matrix_controls(r) for r in (F(3,4),F(1),F(4,3))]
    for y in (F(16,9),F(1),F(9,16),F(2,7),F(5)):
        assert metric_log_pump(y) == flat_source_pump(y)
    assert metric_log_pump(F(1)) == -3
    data=[crossing(1,0,4),crossing(0,1,4)]
    assert (data[0]['v2'],data[1]['v2']) == (-7,0)
    for k2 in (F(1,9),F(4),F(19,2)):
        for x,d in ((0,1),(1,0),(3,-4)):
            assert crossing(x,d,k2)['v2'] == (metric_log_pump(F(1))-k2)*x
    numerical={}
    for r in (F(3,4),F(4,3)):
        result=integrate(r,128,'flux'); other=integrate(r,128,'metric')
        fine=integrate(r,256,'metric')
        assert max(abs(x-y) for x,y in zip(result,other)) < 2e-14
        assert max(abs(x-y) for x,y in zip(result,fine)) < 3e-13
        X,Xp,Y,Yp=result;W=X*Yp-Xp*Y;assert abs(W-1)<3e-13
        numerical[str(r)]={'X':round(X,9),'Xp':round(Xp,9),'Y':round(Y,9),'Yp':round(Yp,9),'W':round(W,12)}
    print(json.dumps({'matrix_inertias_positive_negative_zero':controls,
                      'crossing_flat_source_data':data,'metric_zpp_over_z_at_crossing':-3,
                      'numerical_transfer_columns_k2_4':numerical},sort_keys=True,indent=2))


if __name__ == '__main__':
    main()
