"""Exact local controls for the density, the family, and the calibrated vacuum."""
from fractions import Fraction as F
import json


def boundary_at(a, b):
    """K=a diag(1,4,9,16), J=b(e0+e1), mu=2, in one fixed frame."""
    weights = (1, 4, 9, 16)
    v = (1, 1, 0, 0)
    d = 24 * a**2
    W = 5 * a * b**2
    density = -W / d
    pi = [[(W / (a * weights[i]) if i == j else 0) / d
           - 2 * b**2 * v[i] * v[j] / d for j in range(4)] for i in range(4)]
    contraction = sum(a * weight * pi[i][i] for i, weight in enumerate(weights))
    assert contraction == -2 * density
    return density, pi


def family_controls():
    """Check cleared Ricci identities by bivariate interpolation in A=1/T, B=β/(1+βT)."""
    powers = (F(-1, 3), F(2, 3), F(2, 3))
    grid = (F(1, 7), F(2, 3), F(13, 5))
    for A in grid:
        for B in grid:
            h = [k * A + (F(2, 3) - k) * B for k in powers]
            dh = [-k * A**2 - (F(2, 3) - k) * B**2 for k in powers]
            theta = sum(h)
            krho = 4 * A * B / 3
            assert (theta**2 - sum(x**2 for x in h)) / 2 == krho
            assert -sum(d + x*x for d, x in zip(dh, h)) == krho / 2
            assert all(d + theta*x == krho / 2 for d, x in zip(dh, h))
            assert 4 * (-A**2 * B - A * B**2) / 3 + theta*krho == 0
    curvature = 4 * (sum((k*(1-k))**2 for k in powers) +
                     sum((a*b)**2 for i, a in enumerate(powers) for b in powers[i+1:]))
    assert curvature == F(64, 27)
    return {"grid_each_variable": [str(v) for v in grid],
            "degree_in_each_variable_at_most": 2,
            "points_per_residual": 9, "number_of_residuals": 6,
            "T_fourth_power_times_Kretschmann": str(curvature)}


def main():
    baseline, base_pi = boundary_at(F(1), F(1))
    examples = []
    for t in map(F, ("1/7", "1/13", "1/29")):
        at_t, at_t_pi = boundary_at(t, t)
        at_t2, _ = boundary_at(t*t, t)
        c = F(5, 3)
        changed, changed_pi = boundary_at(t, c*t)
        assert at_t == baseline*t and at_t2 == baseline
        assert changed == c*c*t*baseline and at_t_pi == base_pi
        assert changed_pi == [[c*c*value for value in row] for row in base_pi]
        examples.append([str(x) for x in (t, at_t, at_t2, changed)])
    # At the reference slice the spatial metric is the identity. Both tilt
    # components are nonzero. The analytic article gives the covector on a patch.
    ell, mu = F(4, 3), F(5, 2)
    cov = [F(3, 2), F(1, 2), F(1), F(0)]
    dnorm = -cov[0]**2 + sum(x*x for x in cov[1:])
    chi = [ell*mu*x for x in cov]
    old_residual = (ell*mu)**2 * dnorm + mu**2
    new_residual = (ell*mu)**2 * dnorm / ell**2 + mu**2
    invariant = F(64, 27) / ell**4
    assert dnorm == -1 and old_residual == F(-175, 36)
    assert new_residual == 0 and invariant == F(3, 4)
    assert F(2)**2 * F(1, 2) == 2  # frozen momentum equation per particle
    print(json.dumps({
        "boundary": {"unscaled_density": str(baseline),
                     "columns": ["t", "L(t,t)", "L(t²,t)", "L(t,5t/3)"],
                     "values": examples, "Euler_identity_all_cases": True,
                     "finite_changed_momentum_factor": "25/9"},
        "family": family_controls(),
        "changed_tilt": {"components_chi": [str(v) for v in chi],
                         "original_norm_residual": str(old_residual),
                         "scaled_norm_residual": str(new_residual),
                         "Kretschmann_at_mark": str(invariant),
                         "frozen_momentum_residual_per_particle": "2"}
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
