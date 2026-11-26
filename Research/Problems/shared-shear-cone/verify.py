"""Exact controls for *What protects a shared shear cone?* (Python 3.10+).

The nominal-stress route adapts stress/stress_check.py by the stress solver,
SHA-256 e00e6c9ba16d5080078eb6ab1f3bd58b04a90f960bb0fa83ba5da73dcb500b85.
The energy route adapts energy/energy_check.py by the independent energy solver,
SHA-256 f6d2d80489bd9b9036eeff8c32c4510ef2ef29149ccacf968927641054f7f9af.
Their full papers and original programs are linked in review.md. Only the
rational arithmetic, basic matrix operations and test inputs are shared.
Run this file alone with python3 -B verify.py. A failed equality exits nonzero.
"""

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
import sys


BULK = SHEAR = DENSITY = Q(1)
EPSILON = Q(1, 256)
SMALL_MIXTURE = Q(1, 1024)
I = tuple(tuple(Q(i == j) for j in range(3)) for i in range(3))
E1, E2, E3 = I


def transpose(matrix):
    return tuple(zip(*matrix, strict=True))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def times_vector(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def matmul(left, right):
    columns = transpose(right)
    return tuple(tuple(dot(row, column) for column in columns) for row in left)


def outer(left, right):
    return tuple(tuple(a * b for b in right) for a in left)


def scale(factor, matrix):
    return tuple(tuple(factor * x for x in row) for row in matrix)


def add(left, right):
    return tuple(tuple(a + b for a, b in zip(row, other, strict=True))
                 for row, other in zip(left, right, strict=True))


def inner(left, right):
    return sum(dot(a, b) for a, b in zip(left, right, strict=True))


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def diagonal(x, y, z):
    return ((Q(x), 0, 0), (0, Q(y), 0), (0, 0, Q(z)))


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


@dataclass(frozen=True)
class Law:
    """Mixture weight eta and additive volume coefficient zeta for one control."""
    name: str
    eta: Q = Q(0)
    zeta: Q = Q(0)


ADDITIVE = Law("additive")
OLD = Law("old", eta=Q(1))
MIXTURE = Law("mixture", eta=SMALL_MIXTURE)
QUARTIC = Law("volume quartic", zeta=Q(1))
LAWS = (ADDITIVE, OLD, MIXTURE, QUARTIC)


# Route 1. Differentiate the nominal stress and contract each resulting column.
def cofactor(f):
    return (cross(f[1], f[2]), cross(f[2], f[0]), cross(f[0], f[1]))


def cofactor_derivative(f, h):
    rows = []
    for j, k in ((1, 2), (2, 0), (0, 1)):
        rows.append(tuple(x + y for x, y in zip(cross(h[j], f[k]), cross(f[j], h[k]), strict=True)))
    return tuple(rows)


def nominal_parts(f, law, bulk=BULK, mu=SHEAR):
    cof = cofactor(f)
    j = dot(f[0], cof[0])
    strain = scale(Q(1, 2), add(matmul(transpose(f), f), scale(-1, I)))
    ell = bulk - 2 * mu / 3
    second_piola = add(scale(2 * mu, strain), scale(ell * trace(strain), I))
    g_prime = -mu/j + ell*(j-1) + 4*law.zeta*mu*(j-1)**3
    g_second = mu/j**2 + ell + 12*law.zeta*mu*(j-1)**2
    return cof, second_piola, g_prime, g_second


def nominal_stress(f, law):
    cof, second_piola, g_prime, _ = nominal_parts(f, law)
    additive = add(scale(SHEAR, f), scale(g_prime, cof))
    old = matmul(f, second_piola)
    return add(scale(1-law.eta, additive), scale(law.eta, old))


def nominal_tangent(f, h, law):
    cof, second_piola, g_prime, g_second = nominal_parts(f, law)
    additive = add(scale(SHEAR, h), add(scale(g_second * inner(cof, h), cof),
                                        scale(g_prime, cofactor_derivative(f, h))))
    fth = matmul(transpose(f), h)
    ell = BULK - 2*SHEAR/3
    ds = add(scale(SHEAR, add(fth, transpose(fth))), scale(ell * trace(fth), I))
    # The first term differentiates F in F S and retains the prestress.
    old = add(matmul(h, second_piola), matmul(f, ds))
    return add(scale(1-law.eta, additive), scale(law.eta, old))


def nominal_material(f, xi, law):
    columns = [times_vector(nominal_tangent(f, outer(p, xi), law), xi) for p in I]
    return transpose(columns)


# Route 2. Expand the energy in the increment, then polarize. Determinants
# use a literal expansion independent of the signed-minor derivative above.
def determinant(matrix):
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)


def determinant_terms(f, h):
    """Coefficients of s and s² in det(F+sH), with columns replaced in turn."""
    base, increment = transpose(f), transpose(h)

    def coefficient(order):
        total = Q(0)
        for chosen in combinations(range(3), order):
            columns = [increment[j] if j in chosen else base[j] for j in range(3)]
            total += determinant(transpose(columns))
        return total

    return coefficient(1), coefficient(2)


def energy_curvature(f, h, law, augmented=False):
    """D²W(F)[H,H], optionally for the determinant-adjusted bulk symmetrizer."""
    ft = transpose(f)
    green = scale(Q(1, 2), add(matmul(ft, f), scale(-1, I)))
    fth = matmul(ft, h)
    first_green = scale(Q(1, 2), add(fth, transpose(fth)))
    second_green = matmul(transpose(h), h)
    ell = BULK - Q(2, 3)*SHEAR
    old = 2*SHEAR*(inner(first_green, first_green) + inner(green, second_green))
    old += ell*(trace(first_green)**2 + trace(green)*trace(second_green))

    j = determinant(f)
    j1, j2 = determinant_terms(f, h)
    # Differentiate the log analytically, before taking any rational values.
    g1 = -SHEAR/j + ell*(j-1) + 4*law.zeta*SHEAR*(j-1)**3
    g2 = SHEAR/(j*j) + ell + 12*law.zeta*SHEAR*(j-1)**2
    additive = SHEAR*inner(h, h) + g2*j1*j1 + 2*g1*j2
    value = (1-law.eta)*additive + law.eta*old
    return value + 2*SHEAR*j2 if augmented else value


def polarize(directions, quadratic):
    """Reconstruct every entry of the bilinear form from quadratic values."""
    diagonal_values = [quadratic(h) for h in directions]
    result = [[Q(0) for _ in directions] for _ in directions]
    for i, h in enumerate(directions):
        result[i][i] = diagonal_values[i]
        for j in range(i):
            both = quadratic(add(h, directions[j]))
            result[i][j] = result[j][i] = (both-diagonal_values[i]-diagonal_values[j])/2
    return tuple(tuple(row) for row in result)


def energy_material(f, xi, law):
    return polarize([outer(p, xi) for p in I], lambda h: energy_curvature(f, h, law))


def energy_current(f, normal, law):
    # A current displacement gradient L corresponds to material H = L F.
    # W is per reference volume, hence the division by the frozen J.
    j = determinant(f)
    directions = [matmul(outer(p, normal), f) for p in I]
    return polarize(directions, lambda h: energy_curvature(f, h, law)/j)


def equal(check, actual, expected):
    if actual != expected:
        raise ValueError(f"{check}: got {actual}, expected {expected}")


def matrices(check, actual, expected):
    for i, (left, right) in enumerate(zip(actual, expected, strict=True)):
        for j, (x, y) in enumerate(zip(left, right, strict=True)):
            equal(f"{check}, entry [{i+1},{j+1}]", x, y)


def check_domain(states):
    units = [outer(p, q) for p in I for q in I]
    a = BULK + SHEAR/3
    delta = min(SHEAR, a)/4
    rest_adjusted = tuple(tuple(SHEAR*inner(u, v) + a*trace(u)*trace(v) for v in units)
                          for u in units)
    defects = []
    for name, f in states.items():
        j = determinant(f)
        equal(f"{name}: J>0 and g''>a/2", j > 0 and nominal_parts(f, ADDITIVE)[3] > a/2, True)
        for law in (ADDITIVE, OLD, QUARTIC):
            increments = [add(nominal_tangent(f, h, law), scale(SHEAR, cofactor_derivative(f, h)))
                          for h in units]
            stress = tuple(tuple(inner(row, action) for action in increments) for row in units)
            energy = polarize(units, lambda h: energy_curvature(f, h, law, augmented=True))
            matrices(f"{name}, {law.name}: full augmented Hessian", stress, energy)
            defect = add(energy, scale(-1, rest_adjusted))
            defects.append(inner(defect, defect))
    largest = max(defects)
    equal("five-state maximum squared Hessian defect", largest, Q(72352169, 38654705664))
    equal("five-state strict bound", largest < delta**2, True)
    # Article p. 8 bounds the straight segments to the five test gradients.
    # Replace sqrt(3) by 7/4 in its two rational upper estimates.
    e, upper_root_three = 3*EPSILON/2, Q(7, 4)
    old = ((2+upper_root_three/3)*(e+e**2/2) + (2*upper_root_three+e)*e/3
           + 2*(2+e)*e + 2*e)
    g1 = EPSILON/(1-EPSILON) + EPSILON/3 + 4*EPSILON**3
    g2 = 1/(1-EPSILON)**2 - 1 + 12*EPSILON**2
    additive = (Q(21, 10)*EPSILON*(upper_root_three+e)**2 + a*(2*upper_root_three+e)*e
                + Q(27, 10)*EPSILON*(upper_root_three+e))
    equal("straight-path volume derivative bounds",
          g1 < Q(135, 100)*EPSILON and g2 < Q(21, 10)*EPSILON and a-g2 > a/2, True)
    equal("straight-path Frobenius certificate",
          old < 15*EPSILON and additive < 19*EPSILON and 57*EPSILON < delta, True)
    return len(defects), largest, delta**2


def check_rest():
    units = [outer(p, q) for p in I for q in I]
    zero = scale(0, I)
    ell = BULK - 2*SHEAR/3
    expected_actions = [add(scale(SHEAR, add(h, transpose(h))), scale(ell*trace(h), I))
                        for h in units]
    rest = tuple(tuple(inner(v, h) for h in expected_actions) for v in units)
    for law in LAWS:
        matrices(f"{law.name}: resting stress", nominal_stress(I, law), zero)
        for j, h in enumerate(units):
            matrices(f"{law.name}: resting nominal tangent, column {j+1}",
                     nominal_tangent(I, h, law), expected_actions[j])
        matrices(f"{law.name}: resting energy Hessian",
                 polarize(units, lambda h: energy_curvature(I, h, law)), rest)
    return len(LAWS)


def check_wave_matrices(states, normals):
    material_count = current_count = projectors = 0
    for name, f in states.items():
        j = determinant(f)
        for n in normals:
            equal(f"{name}, normal {n}: unit length", dot(n, n), 1)
            xi = times_vector(transpose(f), n)
            plane = add(I, scale(-1, outer(n, n)))
            matrices(f"{name}, {n}: projector idempotence", matmul(plane, plane), plane)
            equal(f"{name}, {n}: projector rank", trace(plane), 2)
            for law in LAWS:
                label = f"{name}, n={n}, {law.name}"
                nominal = nominal_material(f, xi, law)
                energy = energy_material(f, xi, law)
                matrices(f"{label}: material stress vs energy", nominal, energy)
                material_count += 1
                spatial = energy_current(f, n, law)
                matrices(f"{label}: current stress vs energy", scale(1/j, nominal), spatial)
                current_count += 1
                matrices(f"{label}: density-normalized frequencies",
                         scale(1/(DENSITY/j), spatial), scale(1/DENSITY, energy))
                if law.eta == 0:
                    shear_stiffness = SHEAR*dot(xi, xi)/j
                    matrices(f"{label}: entire transverse plane", matmul(spatial, plane),
                             scale(shear_stiffness, plane))
                    longitudinal = shear_stiffness + j*nominal_parts(f, law)[3]
                    equal(f"{label}: longitudinal eigenvector", times_vector(spatial, n),
                          tuple(longitudinal*x for x in n))
                    projectors += 1
    return material_count, current_count, projectors


def check_axial(states):
    splits = {}
    for name in ("extension", "compression"):
        f = states[name]
        stretch = f[0][0]
        strain = stretch**2 - 1
        ell = BULK - 2*SHEAR/3
        g1 = nominal_parts(f, ADDITIVE)[2]
        matrices(f"{name}: old support stress", nominal_stress(f, OLD),
                 diagonal(stretch*(ell+2*SHEAR)*strain/2, ell*strain/2, ell*strain/2))
        matrices(f"{name}: additive support stress", nominal_stress(f, ADDITIVE),
                 diagonal(SHEAR*stretch+g1, SHEAR+stretch*g1, SHEAR+stretch*g1))
        values = []
        for law in (ADDITIVE, MIXTURE, OLD):
            q = energy_material(f, E2, law)
            matrices(f"{name}, {law.name}: common axial eigenbasis",
                     q, diagonal(q[0][0], q[1][1], q[2][2]))
            value = (q[0][0]-q[2][2])/DENSITY
            equal(f"{name}, {law.name}: signed shear split", value, law.eta*SHEAR*strain/DENSITY)
            values.append(value)
        splits[name] = values
    equal("low-admixture extension and compression",
          (splits["extension"][1], splits["compression"][1]), (Q(513, 67108864), Q(-511, 67108864)))
    f = states["extension"]
    j = determinant(f)
    base = energy_current(f, E2, ADDITIVE)
    modified = energy_current(f, E2, QUARTIC)
    change = scale(j/DENSITY, add(modified, scale(-1, base)))
    shift = 12*QUARTIC.zeta*SHEAR*j**2*(j-1)**2/DENSITY
    matrices("volume-only change at fixed extension", change, scale(shift, outer(E2, E2)))
    equal("positive longitudinal squared-speed shift", shift, Q(198147, 1073741824))
    return splits, shift


def check_readouts_and_motion(f, n):
    j = determinant(f)
    xi = times_vector(transpose(f), n)
    qt = SHEAR*dot(xi, xi)/DENSITY
    equal("oblique transverse squared speed", qt, Q(1644553, 1638400))
    readings = []
    for p in (E3, (Q(-4, 5), Q(3, 5), Q(0)), n):
        h = outer(p, xi)
        slope, quadratic = determinant_terms(f, h)
        equal(f"p={p}: rank-one quadratic coefficient", quadratic, 0)
        equal(f"p={p}: rank-one cubic coefficient", determinant(h), 0)
        equal(f"p={p}: first volume increment", slope, j*dot(p, n))
        for amplitude in (Q(-2, 7), Q(3, 8)):
            equal(f"p={p}, amplitude={amplitude}: determinant along rank-one path",
                  determinant(add(f, scale(amplitude, h))), j+amplitude*slope)
        readings.append(slope)
    equal("two transverse and one longitudinal volume readout at unit profile slope", readings, [0, 0, j])

    v = (Q(1, 8), Q(-1, 7), Q(1, 9))
    b = matmul(f, transpose(f))
    shift = dot(v, n)
    omega = Q(7, 5)
    material = -(omega-shift)**2 + SHEAR*dot(xi, xi)/DENSITY
    laboratory = -(omega-shift)**2 + SHEAR*dot(n, times_vector(b, n))/DENSITY
    equal("advected characteristic polynomials", laboratory, material)
    equal("oblique advection", shift, Q(-11, 280))

    # A second covector gives an exactly null trial on this translating shear.
    k = (Q(1), -EPSILON, Q(0))
    lab_frequency = 1 + dot(v, k)
    equal("null trial material covector", times_vector(transpose(f), k), E1)
    equal("null moving characteristic", -(lab_frequency-dot(v, k))**2 + dot(k, times_vector(b, k)), 0)
    dropped = -lab_frequency**2 + dot(k, times_vector(b, k))
    equal("dropping advection destroys this null trial", dropped != 0, True)
    return qt, readings, shift, dropped


def main():
    states = {"rest": I, "extension": diagonal(1+EPSILON, 1, 1),
              "compression": diagonal(1-EPSILON, 1, 1),
              "simple shear": add(I, scale(EPSILON, outer(E1, E2))),
              "unequal stretches": diagonal(1+EPSILON, 1-EPSILON, 1)}
    oblique = (Q(3, 5), Q(4, 5), Q(0))
    normals = (*I, oblique, (Q(2, 3), Q(-1, 3), Q(2, 3)))
    hessians, defect, limit = check_domain(states)
    rest = check_rest()
    material, current, projectors = check_wave_matrices(states, normals)
    splits, longitudinal = check_axial(states)
    speed, readings, advection, dropped = check_readouts_and_motion(states["simple shear"], oblique)
    adverse_f = diagonal(Q(1, 2), Q(1, 2), Q(1, 2))
    old_shear = nominal_material(adverse_f, E2, OLD)[0][0]
    equal("outside-domain old shear from energy", energy_material(adverse_f, E2, OLD)[0][0], old_shear)
    equal("outside-domain old shear stiffness", old_shear, Q(-7, 8))
    outside_g2 = nominal_parts(diagonal(2, 1, 1), ADDITIVE, bulk=Q(1, 3))[3]
    equal("outside-domain volume derivative", outside_g2, Q(-1, 12))

    print(f"Nominal stress vs energy curvature: {material} material and {current} current 3x3 matrices; "
          f"{9*(material+current)} entries, exact residual 0.")
    print(f"Density conversions: {current}; transverse projectors and longitudinal eigenvectors: {projectors}.")
    print(f"Rest: {rest} zero stresses and full 9x9 Hessians. Common domain: {hessians} full adjusted Hessians; "
          f"maximum squared Frobenius defect {defect} < {limit}.")
    print("Axial squared-speed splits (eta = 0, 1/1024, 1):")
    for name, values in splits.items():
        print(f"  {name}: {', '.join(map(str, values))}")
    print(f"Volume quartic at fixed extension: shear shift 0; longitudinal squared-speed shift {longitudinal}.")
    print(f"Oblique simple shear: common squared speed {speed}; first volume readouts "
          f"{', '.join(map(str, readings))} at unit profile slope.")
    print(f"Moving frame: oblique advection {advection}; both characteristics agree; "
          f"null-trial residual without advection {dropped}.")
    print(f"Outside the certified domain: old shear stiffness {old_shear}; separate volume derivative {outside_g2}.")
    print("All exact controls passed.")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, ValueError) as error:
        sys.exit(f"Verification failed: {error}")
