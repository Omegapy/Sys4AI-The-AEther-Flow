"""Exact independent energy and nominal-stress checks for the shear-prestrain study.

Run with Python 3.10 or later beside the byte-identical source-spec.md.
All arithmetic below uses rational data. See verification.md for the analytic
scope, the finite controls, and the provenance of the two derivative routes.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path


SOURCE_DIGEST = "9aaf8de217221dbffd7d869ed1acf29f0a4879c0001efa3a106538f86f1be3de"
AXES = tuple(tuple(F(i == j) for j in range(3)) for i in range(3))
E1, E2, E3 = AXES
OBLIQUE = (F(3, 5), F(4, 5), F(0))


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def matmul(left, right):
    columns = tuple(zip(*right))
    return tuple(tuple(dot(row, col) for col in columns) for row in left)


def det(matrix):
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)


def increment(stretch, amplitude, normal, step):
    """F0 + step * amplitude ⊗ normal."""
    scales = (stretch, F(1), F(1))
    return tuple(tuple(scales[i] * AXES[i][j] + step * amplitude[i] * normal[j]
                       for j in range(3)) for i in range(3))


def stored_energy(gradient, bulk, shear):
    # The energy route starts with W itself, including the deviatoric norm.
    columns = tuple(zip(*gradient))
    strain = tuple(tuple((dot(columns[i], columns[j]) - AXES[i][j]) / 2
                         for j in range(3)) for i in range(3))
    trace = sum(strain[i][i] for i in range(3))
    dev_norm_sq = sum((strain[i][j] - trace * AXES[i][j] / 3)**2
                      for i, j in product(range(3), repeat=2))
    return bulk * trace**2 / 2 + shear * dev_norm_sq


def energy_curvature(stretch, amplitude, normal, bulk, shear):
    # The determinant is affine on this rank-one line. These five samples lie
    # in J > 0. Their second-difference formula is exact for the quartic W.
    d_j = amplitude[0] * normal[0] + stretch * dot(amplitude[1:], normal[1:])
    step = stretch / (3 * (stretch + abs(d_j)))
    values = {}
    for j in (-2, -1, 0, 1, 2):
        gradient = increment(stretch, amplitude, normal, j * step)
        assert det(gradient) > 0
        values[j] = stored_energy(gradient, bulk, shear)
    return (-values[2] + 16*values[1] - 30*values[0]
            + 16*values[-1] - values[-2]) / (12 * step**2)


def energy_tensor(stretch, normal, bulk, shear):
    diagonal = [energy_curvature(stretch, axis, normal, bulk, shear) for axis in AXES]
    matrix = [[F(0)] * 3 for _ in range(3)]
    for i in range(3):
        matrix[i][i] = diagonal[i]
        for j in range(i):
            pair = tuple(x + y for x, y in zip(AXES[i], AXES[j]))
            value = (energy_curvature(stretch, pair, normal, bulk, shear)
                     - diagonal[i] - diagonal[j]) / 2
            matrix[i][j] = matrix[j][i] = value
    return tuple(map(tuple, matrix))


def nominal_stress(gradient, bulk, shear):
    # The separate stress route evaluates P = F S. It never calls stored_energy.
    gram = matmul(tuple(zip(*gradient)), gradient)
    twice_strain = tuple(tuple(gram[i][j] - AXES[i][j] for j in range(3))
                         for i in range(3))
    trace = sum(twice_strain[i][i] for i in range(3)) / 2
    ell = bulk - 2*shear/3
    second_piola = tuple(tuple(ell * trace * AXES[i][j] + shear * twice_strain[i][j]
                               for j in range(3)) for i in range(3))
    return matmul(gradient, second_piola)


def nominal_tensor(stretch, normal, bulk, shear):
    # P is cubic in a rank-one step. This symmetric four-node first derivative
    # is exact. Applying the resulting traction to each basis vector gives Q.
    step = F(1, 16)
    columns = []
    for axis in AXES:
        values = {}
        for j in (-2, -1, 1, 2):
            gradient = increment(stretch, axis, normal, j * step)
            assert det(gradient) > 0
            values[j] = matvec(nominal_stress(gradient, bulk, shear), normal)
        columns.append(tuple((8*(values[1][i] - values[-1][i])
                               - values[2][i] + values[-2][i]) / (12*step)
                             for i in range(3)))
    return tuple(zip(*columns))


def tensor_formula(stretch, normal, bulk, shear):
    ell = bulk - 2*shear/3
    a = ell + shear
    d = stretch**2 - 1
    h = dot(normal, normal)
    scales = (stretch, F(1), F(1))
    fn = tuple(x * y for x, y in zip(scales, normal))
    prestress = d * (ell*h/2 + shear*normal[0]**2)
    return tuple(tuple((prestress + shear*h*scales[i]**2) * AXES[i][j]
                       + a*fn[i]*fn[j] for j in range(3)) for i in range(3))


def identify_acoustic_tensor():
    # Every entry is degree ≤2 in stretch, homogeneous linear in (K, μ) and
    # homogeneous quadratic in k. The below three stretches, two independent
    # modulus pairs, and six axis/pair sums determine all its coefficients.
    pairs = tuple(tuple(x + y for x, y in zip(AXES[i], AXES[j]))
                  for i, j in ((0, 1), (0, 2), (1, 2)))
    cases = 0
    for stretch, (bulk, shear), k in product(
        (F(3, 4), F(1), F(5, 4)), ((F(1), F(1)), (F(2), F(1))), AXES + pairs
    ):
        energy = energy_tensor(stretch, k, bulk, shear)
        nominal = nominal_tensor(stretch, k, bulk, shear)
        assert energy == nominal
        assert nominal == tensor_formula(stretch, k, bulk, shear)
        cases += 1
    return cases


def identify_discriminant():
    # Both sides are degree ≤4 separately in t=λ², K and μ. Five distinct
    # nodes per variable certify the coefficient identity throughout the domain.
    count = 0
    for stretch_sq, bulk, shear in product(tuple(map(F, range(1, 6))), repeat=3):
        a = bulk + shear/3
        d = stretch_sq - 1
        b = shear*d
        axial = b + a*stretch_sq
        transverse_trace = b + a
        half_mixed = axial*transverse_trace - 2*b*a
        residue = half_mixed**2 - axial**2*(a - b)**2
        assert residue == 4*shear*a**2*(a + shear)*stretch_sq*d**2
        count += 1
    return count


def primary_radius(bulk, shear):
    a = bulk + shear/3
    majorant = (a + shear)/2 + 3*max(3*bulk, 2*shear)
    return min(F(1, 2), min(shear, a)/(4*majorant))


def wave_control(derive_tensor, stretch, n, bulk, shear):
    assert dot(n, n) == 1
    d = stretch**2 - 1
    a = bulk + shear/3
    ell = a - shear
    upper = a + shear
    b = shear*d
    r = n[0]**2
    s = dot(n[1:], n[1:])
    assert abs(d) < primary_radius(bulk, shear)
    matrix = derive_tensor(stretch, n, bulk, shear)
    q = shear + d*(ell/2 + shear*r)
    trace = b + a*(stretch**2*r + s)
    root_product = a*b*s
    discriminant = trace**2 - 4*root_product
    assert discriminant == ((a + upper*d)*r + (a - b)*s)**2 + 4*shear*upper*d**2*r*s

    def meridional_polynomial(z):
        shift = z - q
        return shift**2 - trace*shift + root_product

    # Four values determine the cubic in z = ρ ω² at each normal.
    for z in (F(-2), F(0), F(1, 3), F(3)):
        shifted = tuple(tuple(z*AXES[i][j] - matrix[i][j] for j in range(3))
                        for i in range(3))
        assert det(shifted) == (z - q) * meridional_polynomial(z)

    # The sign changes bracket *both* meridional roots without rounding a
    # square root. Along with q they give the stiffness floor and upper gap.
    band = min(shear, a)/4
    assert shear - band < q < shear + band
    assert meridional_polynomial(shear - band) > 0 > meridional_polynomial(shear + band)
    assert meridional_polynomial(upper - band) < 0 < meridional_polynomial(upper + band)
    if d == 0:
        assert matrix == tuple(tuple(shear*AXES[i][j] + a*n[i]*n[j] for j in range(3))
                               for i in range(3))
    if s == 0:
        assert matvec(matrix, E2) == tuple(q*x for x in E2)
        assert matvec(matrix, E3) == tuple(q*x for x in E3)
        assert matrix[0][0] > q
        return
    azimuth = (F(0), -n[2], n[1])
    assert matvec(matrix, azimuth) == tuple(q*x for x in azimuth)
    current_k = (n[0]/stretch, n[1], n[2])
    assert dot(azimuth, current_k) == 0
    if r == 0:
        assert matvec(matrix, E1) == tuple((q + b)*x for x in E1)
        assert matvec(matrix, n) == tuple((q + a)*x for x in n)
    elif n[2] == 0:
        # For the eigenvector (B12,t-B11) the first component of (B-tI)p is
        # zero. The second vanishes for BOTH roots of t²-Tt+D, by coefficients.
        b11, b22, b12 = matrix[0][0] - q, matrix[1][1] - q, matrix[0][1]
        assert b12 != 0 and b11 + b22 == trace and b11*b22 - b12**2 == root_product
        isochoric = (-stretch*n[1], n[0], F(0))
        assert dot(isochoric, current_k) == 0
        assert dot(current_k, matvec(matrix, isochoric)) == -upper*d*n[0]*n[1]
    if d != 0:
        assert (root_product > 0) == (d > 0)
        assert (root_product < 0) == (d < 0)


def check_wave_grids():
    negative_e1 = tuple(-x for x in E1)
    axis_equator_oblique = (E1, negative_e1, E2, OBLIQUE)
    primary_normals = axis_equator_oblique + (
        (-F(3, 5), F(4, 5), F(0)), (F(3, 5), F(12, 25), F(16, 25)), (F(0), F(3, 5), F(4, 5)),
    )
    counts = []
    for method, keys, states, normals in [
        (nominal_tensor, (F(2, 3), F(1, 6), F(7, 3)), (F(1), F(401, 400), F(400, 401)), primary_normals),
        (energy_tensor, (F(2), F(2, 3), F(1, 6)), (F(511, 512), F(1), F(513, 512)), axis_equator_oblique),
    ]:
        count = 0
        for bulk, stretch, normal in product(keys, states, normals):
            wave_control(method, stretch, normal, bulk, F(1))
            count += 1
        counts.append(count)
    return counts


def spatial_tensor(stretch, kappa, bulk, shear):
    """Contract the pushed-forward fourth-order nominal stiffness with κ⊗κ."""
    ell = bulk - 2*shear/3
    scales = (stretch, F(1), F(1))
    second = tuple((stretch**2 - 1)*(ell/2 + shear*(a == 0)) for a in range(3))

    def modulus(i, a, j, b):
        return ((i == j and a == b)*second[a]
                + (i == a and j == b)*ell*scales[i]*scales[j]
                + (i == j and a == b)*shear*scales[i]**2
                + (i == b and j == a)*shear*scales[i]*scales[j])

    return tuple(tuple(sum(modulus(i,a,j,b)*scales[a]*scales[b]*kappa[a]*kappa[b]/stretch
                           for a,b in product(range(3), repeat=2))
                       for j in range(3)) for i in range(3))


def check_coordinates_and_volume():
    bulk, shear, rho = F(2), F(1), F(7, 3)
    for stretch in (F(511, 512), F(513, 512)):
        kappa = (OBLIQUE[0]/stretch, OBLIQUE[1], OBLIQUE[2])
        reference = nominal_tensor(stretch, OBLIQUE, bulk, shear)
        current = spatial_tensor(stretch, kappa, bulk, shear)
        assert all(current[i][j]/(rho/stretch) == reference[i][j]/rho
                   for i,j in product(range(3), repeat=2))
        for p in AXES:
            step = F(1, 16)
            variation = (det(increment(stretch, p, OBLIQUE, step)) - stretch)/step
            assert variation == stretch * dot(p, kappa)


def physical_controls():
    # The physical first assessment used a wider window. These ten examples
    # deliberately lie inside both its interval and the article's interval.
    bulk, shear = F(5, 3), F(1)
    a, upper = bulk + shear/3, bulk + 4*shear/3
    count = 0
    for stretch in (F(400, 401), F(401, 400)):
        d = stretch**2 - 1
        assert abs(d) < min(F(1, 13), primary_radius(bulk, shear))
        for n in (E1, tuple(-x for x in E1), E2, OBLIQUE, (-F(3, 5), F(4, 5), F(0))):
            c, s, _ = n
            matrix = energy_tensor(stretch, n, bulk, shear)
            kappa = (c/stretch, s, F(0))
            zero_volume = (-s, c/stretch, F(0))
            assert dot(zero_volume, kappa) == 0
            assert dot(zero_volume, matvec(matrix, kappa)) == -upper*d*c*s/stretch
            step, p = F(3, 41), (F(2, 3), -F(3, 7), F(1, 5))
            assert det(increment(stretch, p, n, step)) == stretch*(1 + step*dot(p, kappa))
            b = shear*d
            trace = b + a*(stretch**2*c**2 + s**2)
            lower_trial = b*s**2
            for trial in (lower_trial, trace - lower_trial):
                assert trial**2 - trace*trial + a*b*s**2 == -shear*upper*d**2*c**2*s**2
            count += 1
    return count


def main():
    if not __debug__:
        raise SystemExit("Run without -O so every exact assertion executes.")
    source = Path(__file__).with_name("source-spec.md")
    digest = sha256(source.read_bytes()).hexdigest()
    if digest != SOURCE_DIGEST:
        raise SystemExit(f"Frozen source digest differs: {digest}")
    print(f"Frozen source SHA-256 {digest}")
    print(f"Direct nominal-stress/energy comparisons: {identify_acoustic_tensor()} full tensors passed.")
    print(f"Discriminant coefficient identity: {identify_discriminant()} exact triples passed.")
    nominal_count, energy_count = check_wave_grids()
    print(f"Wave controls inside the primary interval: {nominal_count} nominal and {energy_count} energy cases passed.")
    check_coordinates_and_volume()
    print("Current stiffness, density and Jacobian readout: both oblique test states passed.")
    print(f"Physical readouts and quadratic-sheet residuals: {physical_controls()} common-window cases passed.")
    adverse_stretch = F(99, 100)
    adverse = energy_tensor(adverse_stretch, E1, F(100), F(1))
    assert adverse == nominal_tensor(adverse_stretch, E1, F(100), F(1))
    assert adverse[1][1] == adverse[2][2] == -F(31, 3750)
    print("Outside the admitted interval: K/mu=100, lambda=99/100, axial shear stiffness = -31/3750 mu.")


if __name__ == "__main__":
    main()
