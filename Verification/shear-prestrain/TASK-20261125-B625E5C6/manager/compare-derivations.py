"""Compare the sealed nominal-stress and energy programs without using their proposed Q."""
from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
WORK = ROOT / "Tasks/Task-execute-the-shear-prestrain-propagation-study-2026-11-25--B625E5C6/artifacts/orchestration/work"
AXES = tuple(tuple(F(i == j) for i in range(3)) for j in range(3))


def load_derivation(name, relative, digest):
    path = WORK / relative
    assert sha256(path.read_bytes()).hexdigest() == digest
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


nominal = load_derivation("primary_stress", "primary/nominal_check.py",
                          "695289d3436cfa951aa2922ba8857d04a523609ef54de54090920e3b8547b593")
energy = load_derivation("independent_energy", "math/energy_check.py",
                         "45b5b2cfd78eb240143a9f7e6c825928ecc5227c54bf6b203ecc73fb1ee32217")


def compare(stretch, n, bulk, shear):
    actual = tuple(map(tuple, nominal.nominal_acoustic(stretch, n, bulk, shear)))
    other = energy.polarize_energy(bulk, shear, stretch, n)
    assert actual == other
    return actual


def pushed_symbol(stretch, kappa, bulk, shear):
    """Push all four nominal moduli indices and the unit of volume to current coordinates."""
    lame = bulk - 2 * shear / 3
    diag = (stretch, F(1), F(1))
    d = stretch**2 - 1
    second = tuple(d * (lame / 2 + shear * (a == 0)) for a in range(3))

    def modulus(i, a, j, b):
        # Derivative of P_iA with respect to F_jB before directional contraction.
        return ((i == j and a == b) * second[a]
                + (i == a and j == b) * lame * diag[i] * diag[j]
                + (i == j and a == b) * shear * diag[i]**2
                + (i == b and j == a) * shear * diag[i] * diag[j])

    return tuple(tuple(sum(kappa[a] * kappa[b] * diag[a] * diag[b] / stretch
                           * modulus(i,a,j,b) for a,b in product(range(3), repeat=2))
                       for j in range(3)) for i in range(3))


def main():
    if not __debug__:
        raise SystemExit("Run without -O so exact comparisons execute.")
    normals = AXES + tuple(tuple(AXES[i][r] + AXES[j][r] for r in range(3))
                           for i,j in ((0,1),(0,2),(1,2)))
    count = 0
    for stretch, (bulk,shear), n in product((F(3,4),F(1),F(5,4)),
                                            ((F(1),F(1)),(F(2),F(1))), normals):
        compare(stretch,n,bulk,shear)
        count += 1
    print(f"{count} unisolvent direct comparisons between nominal and energy derivatives passed.")
    density = F(7,3)
    oblique = (F(3,5),F(4,5),F(0))
    for stretch in (F(511,512),F(513,512)):
        Q = compare(stretch, oblique, F(2), F(1))
        kappa = (oblique[0]/stretch, oblique[1], oblique[2])
        current = pushed_symbol(stretch,kappa,F(2),F(1))
        assert all(current[i][j]/(density/stretch) == Q[i][j]/density
                   for i,j in product(range(3),repeat=2))
        for p in AXES:
            reference_dJ = p[0]*oblique[0] + stretch*(p[1]*oblique[1]+p[2]*oblique[2])
            assert reference_dJ == stretch*sum(pi*ki for pi,ki in zip(p,kappa))
    print("The pushed fourth-order moduli, current density and dilation agree at both oblique test states.")
    q = compare(F(99,100),AXES[0],F(100),F(1))
    assert q[1][1] == q[2][2] == -F(31,3750)
    print("Outside the admitted interval, K/mu=100 and lambda=99/100 give axial shear stiffness -31/3750 in shear-modulus units.")


if __name__ == "__main__":
    main()
