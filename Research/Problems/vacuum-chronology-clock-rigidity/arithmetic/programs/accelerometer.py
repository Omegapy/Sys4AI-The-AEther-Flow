from fractions import Fraction
import json
import sympy as sp


def check():
    t, x, y, z = sp.symbols("t x y z", real=True)
    r = sp.symbols("r", positive=True)
    coords = (t, x, y, z)
    minkowski = sp.diag(-1, 1, 1, 1)
    position = sp.Matrix([t, x + 2, y, z])
    squared_radius = (position.T * minkowski * position)[0]
    sigma = squared_radius / 4
    gradients = sp.Matrix([sp.diff(sigma, q) for q in coords])
    assert sp.hessian(sigma, coords) == minkowski / 2
    assert sp.expand((gradients.T * minkowski * gradients)[0] - sigma) == 0
    inversion = position / sigma
    jacobian = inversion.jacobian(coords)
    pullback = jacobian.T * minkowski * jacobian
    assert all(sp.factor(e) == 0 for e in pullback - minkowski / sigma**2)

    # The positive parameter r equals exp(s/2), with s source proper time.
    curve = sp.Matrix([r - 1/r, r + 1/r - 2, 0, 0])
    derivative = lambda vector: vector.diff(r) * r / 2
    velocity = derivative(curve)
    acceleration = derivative(velocity)
    on_curve = dict(zip(coords, curve))
    assert sp.factor(sigma.subs(on_curve)) == 1
    assert sp.factor((velocity.T * minkowski * velocity)[0]) == -1
    assert sp.factor((gradients.subs(on_curve).T * velocity)[0]) == 0
    target_acceleration = acceleration - minkowski * gradients.subs(on_curve)
    assert all(sp.factor(e) == 0 for e in target_acceleration + acceleration)
    norms = [sp.factor((v.T * minkowski * v)[0]) for v in [acceleration, target_acceleration]]
    assert norms == [sp.Rational(1,4)] * 2
    assert sp.factor(curve[0]+curve[1]-2*(r-1)) == 0
    assert sp.simplify(-curve[0]+curve[1]-(2/r-2))==0

    duration_bound = Fraction(19, 20)
    lower = 2 * duration_bound + duration_bound**3 / 6
    assert lower == Fraction(98059, 48000) > 2
    # Independent diameter by inverting the tips of the original diamond.
    tips = []
    for time in (-1,1):
        tips.append(list(inversion.subs({t:time, x:0, y:0, z:0})))
    assert tips == [[-sp.Rational(4,3),sp.Rational(8,3),0,0],[sp.Rational(4,3),sp.Rational(8,3),0,0]]
    return {"exact_flat_pullback_components": 16, "conformal_hessian": "g/2",
            "squared_gradient": "sigma", "sigma_on_entire_hyperbola": 1,
            "squared_norm_source_velocity": -1, "two_acceleration_squared_norms": [str(v) for v in norms],
            "two_acceleration_vectors": "Opposite nonzero vectors at every marked event",
            "open_clock_r_range": ["2/3","3/2"], "source_all_curve_upper_bound": 2,
            "target_interior_axis_segment": ["-19/20","19/20"],
            "target_exact_lower_bound": str(lower),
            "inverted_diamond_tips_t_X_y_z":[list(map(str,tip)) for tip in tips],
            "source_and_target_diameters":[2,"8/3"]}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))

