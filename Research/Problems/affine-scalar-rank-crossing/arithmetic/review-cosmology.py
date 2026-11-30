"""Independent reviewer controls for the specified affine scalar rank crossing.

Run with Python 3. Uses rational determinant samples and a longitudinal metric
perturbation. This program does not import the submitted candidate.
"""
import json
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import exp, log, sqrt

PAIRS = list(combinations_with_replacement(range(4), 2))
ETA = [-1, 1, 1, 1]


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def inverse(a):
    n = len(a)
    m = [[F(y) for y in row] + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if m[j][i])
        m[i], m[pivot] = m[pivot], m[i]
        scale = m[i][i]
        m[i] = [x/scale for x in m[i]]
        for j in range(n):
            if j != i:
                scale = m[j][i]
                m[j] = [x-scale*y for x, y in zip(m[j], m[i])]
    return [row[n:] for row in m]


def determinant(a):
    m = [row[:] for row in a]
    d = F(1)
    for i in range(len(m)):
        pivot = next((j for j in range(i, len(m)) if m[j][i]), None)
        if pivot is None:
            return F(0)
        if i != pivot:
            m[i], m[pivot] = m[pivot], m[i]
            d = -d
        x = m[i][i]
        d *= x
        for j in range(i+1, len(m)):
            r = m[j][i]/x
            for k in range(i+1, len(m)):
                m[j][k] -= r*m[i][k]
    return d


def inertia(a):
    """Symmetric congruence elimination, including a zero-diagonal pivot pair."""
    m = [row[:] for row in a]
    pos = neg = zero = 0
    while m:
        n = len(m)
        i = next((i for i in range(n) if m[i][i]), None)
        if i is None:
            pair = next(((i, j) for i in range(n) for j in range(i+1, n) if m[i][j]), None)
            if pair is None:
                zero += n
                break
            keep = list(pair)
            pos += 1
            neg += 1
        else:
            keep = [i]
            pos += int(m[i][i] > 0)
            neg += int(m[i][i] < 0)
        rest = [j for j in range(n) if j not in keep]
        inv = inverse([[m[i][j] for j in keep] for i in keep])
        m = [[m[i][j]-sum(m[i][p]*inv[k][l]*m[q][j]
                            for k, p in enumerate(keep) for l, q in enumerate(keep))
              for j in rest] for i in rest]
    return [pos, neg, zero]


# Along a line, det(S+tT) has degree at most four. The rank-one correction
# (u+tv)^T adj(S+tT) (u+tv) has degree at most five, including at singular S.
GRID = [F(i, 8) for i in (-2, -1, 0, 1, 2, 3)]
INTERPOLATION = inverse([[t**j for j in range(6)] for t in GRID])


def second_direction(S, u, direction):
    def value(t):
        ut = [u[i] + t*direction[10+i] for i in range(4)]
        m = [row[:] for row in S]
        for index, (i, j) in enumerate(PAIRS):
            m[i][j] += t*direction[index]-ut[i]*ut[j]
            m[j][i] = m[i][j]
        return -determinant(m)
    vals = [value(t) for t in GRID]
    coeff = [sum(x*y for x, y in zip(row, vals)) for row in INTERPOLATION]
    assert coeff[0] == 1
    check = F(5, 8)
    assert sum(x*check**i for i, x in enumerate(coeff)) == value(check)
    return coeff[2] - coeff[1]**2/4


def hessian_case(r):
    # The nonorthogonal rational chart mixes time and space and has det C=1.
    C = [[F(1), F(1,2), 0, 0], [0, F(1), F(1,3), 0],
         [0, 0, F(1), F(-1,4)], [0, 0, 0, F(1)]]
    E = [[F(ETA[i] if i==j else 0) for j in range(4)] for i in range(4)]
    K = multiply(transpose(C), multiply(E, C))
    u = [x/r for x in C[0]]
    S = [[K[i][j]+u[i]*u[j] for j in range(4)] for i in range(4)]
    axes = [[int(i==j) for j in range(14)] for i in range(14)]
    diagonal = [second_direction(S, u, x) for x in axes]
    H = [[F(0) for _ in axes] for _ in axes]
    for i in range(14):
        H[i][i] = diagonal[i]
        for j in range(i):
            mixed = second_direction(S, u, [x+y for x, y in zip(axes[i], axes[j])])
            H[i][j] = H[j][i] = (mixed-diagonal[i]-diagonal[j])/2
    A = [row[:10] for row in H[:10]]
    M = [row[10:] for row in H[:10]]
    U = [row[10:] for row in H[10:]]
    corr = multiply(transpose(M), multiply(inverse(A), M))
    reduced = [[U[i][j]-corr[i][j] for j in range(4)] for i in range(4)]
    Kinv = inverse(K)
    assert reduced == [[-x for x in row] for row in Kinv]
    assert U == [[-(1-1/r**2)*x for x in row] for row in Kinv]
    # A rational Gram determinant establishes four independent columns.
    assert determinant(multiply(transpose(M), M)) > 0
    assert inertia(A)==[4,6,0] and inertia(reduced)==[1,3,0]
    assert inertia(H)==[5,9,0]
    return dict(r=str(r),frozen=inertia(U),fixed_momentum=inertia(reduced),
                curvature=inertia(A),mixed_rank=4,full=inertia(H),
                det_K=str(determinant(K)),det_S=str(determinant(S)))


def background(n):
    a = exp(n)
    s = a**(-3)
    H = sqrt((2+s*s)/3)
    eps = s*s/(H*H)
    return a, s, H, eps


def rhs(n, y, k):
    a, _, H, eps = background(n)
    # Longitudinal-gauge Einstein trace plus energy constraint with dp=drho.
    t = k*k/(a*a*H*H) + 2*(3-eps)
    return (y[1], -(7-eps)*y[1]-t*y[0], y[3], -(7-eps)*y[3]-t*y[2])


def transferred(n, k, count):
    # Fifth-order Cash-Karp, evolving (Phi, dPhi/dlog a), two real columns.
    y = [1/k**2,-1-2/k**2,1/k**2,-2/k**2]
    h = n/count
    c = (0,1/5,3/10,3/5,1,7/8)
    a = ((),(1/5,),(3/40,9/40),(3/10,-9/10,6/5),
         (-11/54,5/2,-70/27,35/27),
         (1631/55296,175/512,575/13824,44275/110592,253/4096))
    weights = (37/378,0,250/621,125/594,0,512/1771)
    for i in range(count):
        g = []
        for node, row in zip(c, a):
            inter = [x+h*sum(t*v[j] for t,v in zip(row,g)) for j,x in enumerate(y)]
            g.append(rhs((i+node)*h, inter, k))
        y = [x+h*sum(t*v[j] for t,v in zip(weights,g)) for j,x in enumerate(y)]
    av,s,H,eps = background(n)
    z = av*s/H
    def transform(phi, w):
        R = -(1+1/eps)*phi-w/eps
        Rn = k*k*phi/(av*av*eps*H*H)
        return [z*R,av*H*z*((eps-2)*R+Rn)]
    return transform(*y[:2])+transform(*y[2:])


def mode_tests():
    # At a=H=epsilon=1, R=(v), Rdot=v'+v, Phi=Rdot/k^2.
    def exact_cross(v, vp, k2):
        R, Rd = v, vp+v
        phi = Rd/k2
        phid = -R-2*phi
        Rdd = k2*(phid+3*phi)
        Rpp = Rdd+Rd
        return -3*R-2*Rd+Rpp
    for k2 in [F(1,9), F(4), F(49,4)]:
        for v, vp in [(F(1),F(0)), (F(0),F(1)), (F(2),F(-3))]:
            assert exact_cross(v,vp,k2) == -(3+k2)*v
    out = {}
    for r in (F(3,4),F(4,3)):
        for k in (0.4,2.0,3.5):
            n = log(float(r))/3
            a = transferred(n,k,64)
            b = transferred(n,k,128)
            delta = max(abs(x-y) for x,y in zip(a,b))
            W = b[0]*b[3]-b[1]*b[2]
            assert delta < 5e-11 and abs(W-1)<5e-11
            out[str(r)+'@'+str(k)] = dict(vector=b,wronskian=W,step_difference=delta)
    return dict(crossing=[str(exact_cross(F(1),F(0),F(4))),
                          str(exact_cross(F(0),F(1),F(4)))],transfer=out)


if __name__ == '__main__':
    print(json.dumps(dict(chart='nonorthogonal rational unimodular',
        affine=[hessian_case(r) for r in (F(3,4),F(1),F(4,3))],
        longitudinal=mode_tests()),indent=2,sort_keys=True))
