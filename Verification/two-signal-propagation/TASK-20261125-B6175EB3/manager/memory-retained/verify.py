"""Exact algebra for the unstrained isotropic source. Run with ordinary Python 3."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path


def matrix(entry):
    return tuple(tuple(entry(i, j) for j in range(3)) for i in range(3))


I = matrix(lambda i, j: int(i == j))
ZERO = matrix(lambda i, j: 0)


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    return matrix(lambda i, j: sum(a[i][s] * b[s][j] for s in range(3)))


def plus(a, b, scale=1):
    return matrix(lambda i, j: a[i][j] + scale * b[i][j])


def dot(a, b):
    return sum(a[i][j] * b[i][j] for i, j in product(range(3), repeat=2))


def trace(a):
    return sum(a[i][i] for i in range(3))


def dev(a):
    return plus(a, I, -Q(trace(a), 3))


def strain(f):
    gram = mul(transpose(f), f)
    return matrix(lambda i, j: Q(gram[i][j] - I[i][j], 2))


def energy(f, bulk, shear):
    e = strain(f)
    return Q(bulk, 2) * trace(e)**2 + shear * dot(dev(e), dev(e))


def stress(f, bulk, shear):
    e = strain(f)
    d = dev(e)
    second_stress = matrix(lambda i, j: bulk * trace(e) * I[i][j] + 2 * shear * d[i][j])
    return mul(f, second_stress)


def slope(values):
    """Exact derivative at zero for a univariate polynomial of degree at most four."""
    return (8 * (values[1] - values[-1]) - (values[2] - values[-2])) / Q(12)


NODES = (-2, -1, 1, 2)
COMPONENTS = list(product(range(3), repeat=2))
BASIS = [matrix(lambda i, j: int((i, j) == ij)) for ij in COMPONENTS]


def check_constitutive_derivatives():
    # Stress comes from differentiating energy. Check all nine components at a strained state.
    f = ((1, Q(1, 9), 0), (0, 1, 0), (0, 0, Q(10, 9)))
    for bulk, shear in ((1, 0), (0, 1)):
        assert energy(I, bulk, shear) == 0
        assert stress(I, bulk, shear) == ZERO
        p = stress(f, bulk, shear)
        for g in BASIS:
            values = {t: energy(plus(f, g, t), bulk, shear) for t in NODES}
            assert slope(values) == dot(p, g)

    # At rest, compare all 81 stiffness components in each independent modulus.
    # Values far from I only evaluate the polynomial to extract its exact local derivative.
    for bulk, shear in ((1, 0), (0, 1)):
        for g in BASIS:
            values = {t: stress(plus(I, g, t), bulk, shear) for t in NODES}
            e = matrix(lambda i, j: Q(g[i][j] + g[j][i], 2))
            d = dev(e)
            for i, j in COMPONENTS:
                derivative = slope({t: p[i][j] for t, p in values.items()})
                assert derivative == bulk * trace(g) * I[i][j] + 2 * shear * d[i][j]


def det3(m):
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def check_acoustic_contraction():
    # Apply the unexpanded constitutive derivative to rank-one displacement gradients.
    # Three axis directions and their three pairwise sums determine a homogeneous
    # quadratic in the components of n. The columns span the input polarizations.
    directions = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1))
    for bulk, shear in ((1, 0), (0, 1)):
        for n in directions:
            length2 = sum(x*x for x in n)
            for j in range(3):
                g = matrix(lambda i, a: I[i][j] * n[a])
                stresses = {t: stress(plus(I, g, t), bulk, shear) for t in NODES}
                for i in range(3):
                    contractions = {t: sum(p[i][a] * n[a] for a in range(3)) for t, p in stresses.items()}
                    expected = shear * length2 * I[i][j] + (bulk + Q(shear, 3)) * n[i] * n[j]
                    assert slope(contractions) == expected


def check_characteristic_identity():
    # Both polynomials have separate degrees <=3 in z,d and <=6 in each n_j.
    # On a Cartesian grid with one more value than each degree, equality is an
    # identity by successive univariate interpolation. All operations use integers.
    count = 0
    for n in product(range(-3, 4), repeat=3):
        length2 = sum(x*x for x in n)
        for z, d in product(range(-1, 3), repeat=2):
            symbol = matrix(lambda i, j: z * I[i][j] + d * n[i] * n[j])
            assert det3(symbol) == z*z * (z + d * length2)
            count += 1
    return count


def check_hyperbolic_reduction():
    # The quadratic Hessian for the auxiliary energy must agree on the basis and all
    # pairwise sums, which fixes every symmetric cross term by polarization.
    samples = BASIS + [plus(g, h) for i, g in enumerate(BASIS) for h in BASIS[i+1:]]
    for bulk, shear in ((1, 0), (0, 1)):
        for g in samples:
            e = matrix(lambda i, j: Q(g[i][j] + g[j][i], 2))
            spin = plus(g, e, -1)
            # Extract the coefficient of t^2 in W(I+tG), including the quartic term.
            energies = {t: energy(plus(I, g, t), bulk, shear) for t in NODES}
            second = (16 * (energies[1] + energies[-1]) - energies[2] - energies[-2]) / Q(12)
            null_hessian = trace(g)**2 - trace(mul(g, g))
            expected = (bulk + Q(2 * shear, 3)) * trace(g)**2 + shear * (dot(dev(e), dev(e)) + dot(spin, spin))
            assert second + shear * null_hessian == expected


def pauli_negative_det(k, a):
    k0, k1, k2, k3 = k
    # Diagonal terms and the two off-diagonal Gaussian integers of the actual matrix.
    x, y = a*k1, -k2
    u, v = a*k1, k2
    assert x*v + y*u == 0
    return -(k0+k3)*(k0-k3) + x*u - y*v


def check_trial_controls():
    # Each variable has degree <=2 on both sides. The rule includes all real a
    # as an algebraic identity; the proposed anisotropic control uses positive a.
    for k in product(range(3), repeat=4):
        k0, k1, k2, k3 = k
        for a in range(3):
            assert pauli_negative_det(k, a) == -k0*k0 + a*a*k1*k1 + k2*k2 + k3*k3
    k = (1, 1, 0, 0)
    assert (pauli_negative_det(k, 1), pauli_negative_det(k, 2)) == (0, 3)


def check_common_change_of_frame():
    # In units rho=mu=K=1, take x'=Jx+bt so that the resting material moves in
    # the new coordinates. Both the covector and the material time vector change.
    j = ((1, 1, 0), (0, 1, 0), (0, 0, 1))
    j_inverse = ((1, -1, 0), (0, 1, 0), (0, 0, 1))
    boost = (2, 0, -1)
    xi = (1, 0, 0)
    transformed = tuple(sum(j_inverse[i][a] * xi[i] for i in range(3)) for a in range(3))
    h_inverse = mul(j, transpose(j))
    norm2 = sum(transformed[a] * h_inverse[a][b] * transformed[b] for a, b in COMPONENTS)
    frequency = 1
    coordinate_frequency = frequency + sum(x * v for x, v in zip(transformed, boost))
    material_frequency = coordinate_frequency - sum(x * v for x, v in zip(transformed, boost))
    assert (norm2, coordinate_frequency, material_frequency) == (1, 3, 1)
    assert (-material_frequency**2 + norm2, -material_frequency**2 + Q(7, 3)*norm2) == (0, Q(4, 3))

    # A nonorthogonal change of field components preserves the two-dimensional
    # kernel and its complement, even though the matrix entries change.
    m = matrix(lambda i, k: Q(4, 3) * xi[i] * xi[k])
    changed = mul(mul(j_inverse, m), j)
    assert changed != m and mul(j, changed) == mul(m, j)
    assert mul(j_inverse, j) == I


def check_deformation_examples():
    # Unit witness rho=mu=K*=1, spatial covector (1,0,0), positive frequency 1.
    # The polynomial proof in the note supplies the quantifier over the full interval.
    rows = []
    for b in (Q(1, 2), Q(1), Q(2)):
        assert stress(I, b, 1) == ZERO
        q_shear = -1 + 1
        q_compression = -1 + b + Q(4, 3)
        assert q_shear == 0 and q_compression == b + Q(1, 3) > 0
        rows.append((str(b), str(q_shear), str(q_compression)))
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that every exact check is evaluated.")
    spec = Path(__file__).with_name("source-spec.md")
    assert sha256(spec.read_bytes()).hexdigest() == "c836d233dac95e130d87542d51bc7a5b2182b7fc6b59c0e04ef3c38fb82a88bd"
    check_constitutive_derivatives()
    print("Rest stress and energy vanish. Energy gradient and all 162 rest stiffness coefficients pass.")
    check_acoustic_contraction()
    print("Acoustic contraction passes for both modulus generators and all coefficient directions.")
    print("Full characteristic determinant identity passes on", check_characteristic_identity(), "unisolvent tuples.")
    check_hyperbolic_reduction()
    print("Symmetrizing energy Hessian passes rational polarization checks.")
    check_trial_controls()
    print("Pauli determinant identity passes. At (1,1,0,0), a=1 gives 0 and a=2 gives 3.")
    check_common_change_of_frame()
    print("Common coordinate and field transformations preserve the witness.")
    print("Elastic witness (b, shear form, compression form):", check_deformation_examples())
