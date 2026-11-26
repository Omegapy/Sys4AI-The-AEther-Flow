"""Independent checks of the rank-one energy Hessian for homogeneous prestrain.

Run with Python 3 from the repository root. Supply --source to select a copy
of the same frozen physical specification. Calculations use rational arithmetic.
"""

import argparse
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path


SOURCE = Path("Verification/shear-prestrain/TASK-20261125-B625E5C6/manager/source-spec.md")
SOURCE_SHA256 = "9aaf8de217221dbffd7d869ed1acf29f0a4879c0001efa3a106538f86f1be3de"
E = tuple(tuple(F(i == j) for j in range(3)) for i in range(3))
NORMALS = E + tuple(
    tuple(E[i][k] + E[j][k] for k in range(3))
    for i, j in ((0, 1), (0, 2), (1, 2))
)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def matvec(a, v):
    return tuple(dot(row, v) for row in a)


def strain_energy(kbulk, mu, gradient):
    """Evaluate the given W literally, using the reference strain."""
    cols = tuple(zip(*gradient))
    eps = tuple(
        tuple((dot(cols[i], cols[j]) - E[i][j]) / 2 for j in range(3))
        for i in range(3)
    )
    trace = sum(eps[i][i] for i in range(3))
    dev_sum = sum(
        (eps[i][j] - trace * E[i][j] / 3) ** 2
        for i in range(3) for j in range(3)
    )
    return kbulk * trace**2 / 2 + mu * dev_sum


def rank_one_second(kbulk, mu, stretch, p, normal):
    """Five-point second derivative, exact on the quartic W(F0+sH)."""
    diag = (stretch, F(1), F(1))
    jprime = p[0] * normal[0] + stretch * dot(p[1:], normal[1:])
    h = stretch / (3 * (stretch + abs(jprime)))
    assert stretch - 2 * h * abs(jprime) > 0

    def at(s):
        gradient = tuple(
            tuple(diag[i] * E[i][j] + s * p[i] * normal[j] for j in range(3))
            for i in range(3)
        )
        return strain_energy(kbulk, mu, gradient)

    return (-at(2*h) + 16*at(h) - 30*at(0) + 16*at(-h) - at(-2*h)) / (12*h*h)


def polarize_energy(kbulk, mu, stretch, normal):
    """Recover all six independent entries from the actual polynomial energy."""
    diag = [rank_one_second(kbulk, mu, stretch, e, normal) for e in E]
    acoustic = [[F(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        acoustic[i][i] = diag[i]
        for j in range(i):
            ij = tuple(a + b for a, b in zip(E[i], E[j], strict=True))
            val = (rank_one_second(kbulk, mu, stretch, ij, normal) - diag[i] - diag[j]) / 2
            acoustic[i][j] = acoustic[j][i] = val
    return tuple(map(tuple, acoustic))


def model_tensor(kbulk, mu, stretch, normal):
    lame = kbulk - 2 * mu / 3
    beta = lame + mu
    delta = stretch**2 - 1
    lensq = dot(normal, normal)
    prestress = delta * (lame * lensq / 2 + mu * normal[0]**2)
    diag = (stretch, F(1), F(1))
    fn = tuple(d * n for d, n in zip(diag, normal, strict=True))
    return tuple(
        tuple((prestress + mu * lensq * diag[i]**2) * E[i][j] + beta * fn[i] * fn[j]
              for j in range(3)) for i in range(3)
    )


def coeffs(kbulk, mu, stretch, normal):
    lame = kbulk - 2 * mu / 3
    beta = lame + mu
    delta = stretch**2 - 1
    m = mu * delta
    x = normal[0] ** 2
    y = dot(normal[1:], normal[1:])
    tau = mu * (x+y) + delta * (lame*(x+y)/2 + mu*x)
    trace = m*(x+y) + beta*(stretch**2*x+y)
    det = m*beta*(x+y)*y
    return tau, trace, det


def determinant(rows):
    a, b, c = rows[0]
    d, e, f = rows[1]
    g, h, i = rows[2]
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def polynomial_identity():
    # The Hessians are quadratic in lambda, homogeneous linear in (K,mu),
    # and homogeneous quadratic in k. Polarization already recovered p.
    count = 0
    for stretch in (F(3,4), F(1), F(5,4)):
        for kbulk, mu in ((F(1),F(1)), (F(2),F(1))):
            for normal in NORMALS:
                assert polarize_energy(kbulk,mu,stretch,normal) == model_tensor(kbulk,mu,stretch,normal)
                count += 1
    return count


def discriminant_identity():
    # Both sides have separate degree at most four in each of t=lambda², K, mu.
    count = 0
    for t in map(F,range(1,6)):
        for kbulk in map(F,range(1,6)):
            for mu in map(F,range(1,6)):
                beta = kbulk + mu/3
                m = mu*(t-1)
                a, b = m+beta*t, m+beta
                residue = (a*b-2*m*beta)**2 - a*a*(beta-m)**2
                assert residue == 4*mu*beta*beta*(beta+mu)*t*(t-1)**2
                count += 1
    return count


def case_checks(kbulk, mu):
    beta = kbulk + mu/3
    lame = beta - mu
    hnorm = 5*abs(lame) + 6*mu
    radius = min(F(1,2), min(mu,beta)/(4*hnorm))
    unit_oblique = (F(3,5),F(4,5),F(0))
    normals = [(F(1),F(0),F(0)),(F(-1),F(0),F(0)),(F(0),F(1),F(0)),unit_oblique]
    states = (F(511,512),F(1),F(513,512))
    count = 0
    for stretch in states:
        d = stretch**2-1
        m = mu*d
        assert abs(d)<radius
        for n in normals:
            a = polarize_energy(kbulk,mu,stretch,n)
            tau, trace, det = coeffs(kbulk,mu,stretch,n)
            for z in map(F,range(4)):
                full = determinant([[z*E[i][j]-a[i][j] for j in range(3)] for i in range(3)])
                assert full == (z-tau)*((z-tau)**2-trace*(z-tau)+det)
            assert a[2][2]==tau and a[0][2]==a[1][2]==0
            assert tau>=3*mu/4 and trace>0 and trace**2-4*det>0
            if d==0:
                assert a==tuple(tuple(mu*E[i][j]+beta*n[i]*n[j] for j in range(3)) for i in range(3))
            if n[1]==0:
                assert a[1][1]==a[2][2] and a[0][0]>a[1][1] and det==0
            if n[0]==0:
                assert a[0][0]-tau==m and a[1][1]-tau==beta
            if n==unit_oblique:
                # Polynomial eigenvector (x-D,b) with x²=T*x-S. Check
                # coefficients separately in the quotient by x²-T*x+S.
                A, b, D = a[0][0]-tau,a[0][1],a[1][1]-tau
                assert b!=0
                assert (A+D-trace, b*b-A*D+det)==(0,0)
                assert b*(-D)+D*b==0
                vzero = (-stretch*n[1], n[0], F(0))
                g = (n[0]/stretch,n[1],n[2])
                assert dot(g,vzero)==0
                assert dot(g,matvec(a,vzero))==-(mu+beta)*d*n[0]*n[1]
                if d:
                    assert (det>0)==(d>0) and (det<0)==(d<0)
            # Reexpress exactly the same covector in x=F0 X. The scalar
            # products with any test dx or dX agree; speed normalization is
            # common to all branches at fixed n.
            kx=(n[0]/stretch,n[1],n[2])
            dx=(stretch*F(2),F(-3),F(5))
            assert dot(kx,dx)==dot(n,(F(2),F(-3),F(5)))
            assert coeffs(kbulk,mu,stretch,(stretch*kx[0],kx[1],kx[2]))==(tau,trace,det)
            count += 1
    return count


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    nearby=Path(__file__).resolve().with_name("source-spec.md")
    parser.add_argument("--source",type=Path,default=nearby if nearby.is_file() else SOURCE)
    args=parser.parse_args()
    digest=sha256(args.source.read_bytes()).hexdigest()
    if digest!=SOURCE_SHA256:
        raise SystemExit(f"Frozen source digest differs: {digest}")
    if not __debug__:
        raise SystemExit("Run without -O so every exact assertion executes.")
    print(f"Frozen source SHA-256 {digest}")
    print(f"Energy Hessian identity: {polynomial_identity()} unisolvent tensor comparisons.")
    print(f"Discriminant identity: {discriminant_identity()} unisolvent triples.")
    cases=sum(case_checks(k,mu) for k,mu in ((F(2),F(1)),(F(2,3),F(1)),(F(1,6),F(1))))
    print(f"All {cases} exact state/direction controls passed.")


if __name__=="__main__":
    main()
