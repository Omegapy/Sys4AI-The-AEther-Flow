"""Replay the geometric review from the project root or the participant work directory."""
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys


def checked_module(path, name, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Different registered input: {path}")
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def run(work):
    nominal = checked_module(work / "stress" / "stress_check.py", "nominal",
                             "e00e6c9ba16d5080078eb6ab1f3bd58b04a90f960bb0fa83ba5da73dcb500b85")
    energy = checked_module(work / "energy" / "energy_check.py", "energy",
                            "f6d2d80489bd9b9036eeff8c32c4510ef2ef29149ccacf968927641054f7f9af")
    d = Q(1, 1000)
    bulk, mu, rho = Q(2), Q(1), Q(3)
    ident = energy.I
    states = {
        "rest": ident,
        "compression": ((1-d, 0, 0), (0, 1, 0), (0, 0, 1)),
        "extension": ((1+d, 0, 0), (0, 1, 0), (0, 0, 1)),
        "simple shear": ((1, d, 0), (0, 1, 0), (0, 0, 1)),
        "two shears and stretch": ((1, d, 0), (0, 1, d/2), (0, 0, 1-d/3)),
    }
    normals = ((0, 1, 0), (Q(1, 3), Q(2, 3), Q(-2, 3)))
    laws = (("add", 0, 0), ("old", 1, 0), ("mixture", Q(1, 8192), 0), ("add", 0, 1))
    matrices = 0
    largest_row_bound = largest_squared_frobenius = Q(0)
    for state in states.values():
        f = energy.matrix(state)
        j = nominal.det(f)
        assert j > 0 and mu/j**2 + bulk - Q(2, 3)*mu > (bulk + mu/3)/2
        assert sum((f[i][k] - ident[i][k])**2 for i in range(3) for k in range(3)) < Q(1, 100)
        row_bound = energy.domain_bound(f, bulk, mu, 1)
        largest_row_bound = max(row_bound, largest_row_bound)
        assert row_bound < Q(1, 4)
        for law, eta, zeta in laws:
            square = nominal.domain_residual_squared(f, bulk, mu, eta, zeta)
            largest_squared_frobenius = max(square, largest_squared_frobenius)
            assert square < Q(1, 16)
            for n in normals:
                assert dot(n, n) == 1
                xi = tuple(dot(col, n) for col in zip(*f))
                qr = energy.acoustic(f, xi, bulk, mu, law, eta, zeta)
                assert qr == nominal.material_symbol(f, xi, bulk, mu, eta, zeta)
                lab = nominal.spatial_symbol(f, n, bulk, mu, eta, zeta)
                for i in range(3):
                    for k in range(3):
                        assert lab[i][k] / (rho/j) == qr[i][k] / rho
                        if law == "add":
                            gpp = mu/j**2 + bulk - Q(2, 3)*mu + 12*zeta*mu*(j-1)**2
                            wanted = (i == k)*mu*dot(xi, xi) + j*j*gpp*n[i]*n[k]
                            assert qr[i][k] == wanted
                matrices += 1
    # One physical calibration across rest/moving frames, with rational frequency.
    f = energy.matrix(states["simple shear"])
    n_lab = (Q(1), 1-d, Q(1))
    xi = tuple(dot(col, n_lab) for col in zip(*f))
    assert xi == (1, 1, 1)
    velocity = (Q(1, 5), Q(-1, 7), Q(1, 11))
    omega = 1 + dot(velocity, n_lab)
    material_frequency = omega - dot(velocity, n_lab)
    correct = -rho * material_frequency**2 + mu * dot(xi, xi)
    omitted = -rho * omega**2 + mu * dot(xi, xi)
    wrong_xi = tuple(dot(row, n_lab) for row in f)
    transposed = -rho * material_frequency**2 + mu * dot(wrong_xi, wrong_xi)
    assert correct == 0 and omitted != 0 and transposed != 0
    # The positive-frequency group velocity satisfies k • (x_dot-v) = Omega_R.
    # At xi=(1,1,1) the material velocity is xi/3 and the lab relative velocity F xi/3.
    ray_R = tuple(c/rho for c in xi)
    ray_lab = tuple(v + dot(row, ray_R) for v, row in zip(velocity, f))
    assert dot(xi, ray_R) == material_frequency and dot(n_lab, ray_lab) == omega
    return {
        "status": "passed", "states": list(states), "current_normals": len(normals),
        "constitutive_choices": len(laws), "full_matrices_compared": matrices,
        "largest_row_bound": str(largest_row_bound),
        "largest_squared_frobenius": str(largest_squared_frobenius),
        "rho0": str(rho), "mu": str(mu), "K": str(bulk), "omega_lab": str(omega),
        "omega_material": str(material_frequency), "correct_residual": str(correct),
        "without_convection_residual": str(omitted), "using_F_instead_of_Ft_residual": str(transposed),
        "lab_group_velocity": [str(c) for c in ray_lab],
    }


if __name__ == "__main__":
    work_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    print(json.dumps(run(work_dir), indent=2))
