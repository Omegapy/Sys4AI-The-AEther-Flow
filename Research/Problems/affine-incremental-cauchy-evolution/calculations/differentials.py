"""Recompute the page-eight field and proper-time pullback from their differential forms.

Run with SymPy 1.14 and Python 3.11+ in any directory containing this file.
"""
import itertools
import json

import sympy as sp


def main():
    t, x, y, z = coords = sp.symbols("t x y z", real=True)
    a0 = sp.symbols("a0", real=True, nonzero=True)
    w = sp.symbols("w", positive=True)
    A = sp.Function("A", positive=True)(t)
    C = sp.Function("C", positive=True)(t)
    gamma = sp.sqrt(1 + (w / C)**2)
    metric = sp.diag(-1, A**2, A**2, C**2)
    volume = A**2 * C
    assert sp.simplify(volume**2 + metric.det()) == 0

    # Expand a0 (dz - C^{-1} dt) wedge dx in basis (dt, dx, dy, dz).
    k = sp.Matrix([-1/C, 0, 0, 1])
    direction_x = sp.Matrix([0, 1, 0, 0])
    field = a0 * (k * direction_x.T - direction_x * k.T)
    raised = metric.inv() * field * metric.inv()
    assert sp.simplify(field[0, 1] + a0 / C) == 0
    assert sp.simplify(volume * raised[0, 1] - a0) == 0
    divergence = [
        sp.simplify(sum(sp.diff(volume * raised[i, j], coords[i]) for i in range(4)))
        for j in range(4)
    ]
    exterior_derivative = [
        sp.simplify(sp.diff(field[j,k], coords[i]) + sp.diff(field[k,i],coords[j])
                    + sp.diff(field[i,j],coords[k]))
        for i,j,k in itertools.combinations(range(4), 3)
    ]
    assert divergence == exterior_derivative == [0] * 4

    # The chosen orientation has upper Levi-Civita component +1/volume.
    dual = sp.Matrix(4, 4, lambda i, j:
        sum(sp.LeviCivita(i, j, k, l) * field[k, l] for k, l in
            itertools.product(range(4), repeat=2)) / (2 * volume))
    contraction = lambda g: sp.simplify(sum(field[i, j] * g[i, j]
                                            for i, j in itertools.product(range(4), repeat=2)))
    invariant, dual_invariant = contraction(raised), contraction(dual)
    assert invariant == dual_invariant == 0

    # Push the spatially covariant momentum -w forward to dust four-velocity.
    u = sp.Matrix([gamma, 0, 0, -w / C**2])
    assert sp.simplify((u.T * metric * u)[0] + 1) == 0
    coordinate_time_tangent = u / u[0]
    tau_gradient = sp.Matrix([gamma, 0, 0, w])
    pulled_back = sp.simplify(tau_gradient.dot(coordinate_time_tangent))
    lapse_proper_squared = sp.simplify(-(coordinate_time_tangent.T * metric * coordinate_time_tangent)[0])
    assert sp.simplify(pulled_back - 1/gamma) == 0
    assert sp.simplify(lapse_proper_squared - pulled_back**2) == 0

    # A nonconstant C distinguishes C^{-1}dt from d(t/C). The same
    # discriminator for the proper time detects a literal d(t/gamma).
    affine_C = 1 + t
    wrong_density = sp.factor(a0 * affine_C * sp.diff(t / affine_C, t))
    wrong_maxwell = sp.diff(wrong_density, t).subs(t, 0)
    assert wrong_maxwell == -a0
    concrete_gamma = sp.sqrt(1 + 1 / affine_C**2)
    wrong_clock = sp.simplify((sp.diff(t/concrete_gamma, t) - 1/concrete_gamma).subs(t, 1))
    assert wrong_clock == sp.sqrt(5) / 25

    print(json.dumps({
        "field_tx":str(field[0, 1]), "density_Ftx":str(sp.simplify(volume * raised[0,1])),
        "F_ab_F_up_ab":str(invariant), "F_ab_starF_up_ab":str(dual_invariant),
        "densitized_Maxwell_divergence":list(map(str, divergence)),
        "dF_txy_txz_tyz_xyz":list(map(str, exterior_derivative)),
        "four_velocity_norm":str(sp.simplify((u.T * metric * u)[0])),
        "proper_time_1form_evaluated_on_dx_dt":str(pulled_back),
        "proper_time_gradient_minus_inverse_gamma":str(sp.simplify(pulled_back-1/gamma)),
        "squared_metric_arclength_minus_pullback_squared":str(sp.simplify(lapse_proper_squared-pulled_back**2)),
        "wrong_grouping_Maxwell_divergence_at_t0_C1plust":str(wrong_maxwell),
        "wrong_grouping_proper_time_error_at_t1_C1plust_w1":str(wrong_clock),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
