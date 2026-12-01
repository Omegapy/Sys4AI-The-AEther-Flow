"""Independent arrival calculation for the selected backgrounds, in scalar and proper time."""

import json
import math
import sympy as sp


def coefficient_jet(coupling):
    # In volume time dτ=dt/V, the scalar is φ* + p τ; G=V/a is the metric-front speed.
    # x=ln(a), z=ln(b) have second derivatives V²(1+u), V²(1-u).
    q = sp.Rational
    p = sp.sqrt(3) / 2
    u = sp.symbols("u", positive=True)
    speed = (1 + 4 * coupling * u / (1 - u**2)) ** (-q(1, 2))
    u0, u1, u2 = q(1, 4), -q(1, 2), -q(1, 4)
    c0 = speed.subs(u, u0)
    c1 = speed.diff(u).subs(u, u0) * u1
    c2 = speed.diff(u, 2).subs(u, u0) * u1**2 + speed.diff(u).subs(u, u0) * u2
    g1, g2 = q(15, 8), q(353, 64)
    f0, f1, f2 = c0, c0 * g1 + c1, c0 * g2 + 2 * c1 * g1 + c2
    # Equate ∫[-δ,τ_s] F dτ = ∫[-δ,0] G dτ, F=cG and δ=ε/p.
    d = 1 / f0 - 1
    e = sp.simplify((-g1 - f1 * (d**2 - 1)) / (2 * f0))
    f = sp.simplify((g2 - f2 * (d**3 + 1)) / (6 * f0) - f1 * d * e / f0)
    coefficients = [sp.radsimp(sp.simplify(j)) for j in (d, e / p, f / p**2)]
    if coupling == 0:
        assert coefficients == [0, 0, 0]
    return coefficients


def spacetime_rate(state, coupling):
    # Evolve in reconstructed proper time without a scalar-time or Taylor-jet step.
    a, b, h, j, _, _, _ = state
    s = math.sqrt(3) / (2 * a**2 * b)
    field_energy = 1 / (4 * a**4)
    longitudinal_response = 1 + 4 * coupling * field_energy / (1 - field_energy**2)
    return (a * h, b * j, 1 + field_energy - (2*h + j)*h, 1 - field_energy - (2*h + j)*j,
            s, 1/a, 1/(a*math.sqrt(longitudinal_response)))


def trajectory(time, count, coupling):
    y = (1., 1., .5, 11/8, 0., 0., 0.)
    step = time / count
    for _ in range(count):
        k1 = spacetime_rate(y, coupling)
        k2 = spacetime_rate(tuple(v + step*k/2 for v, k in zip(y, k1)), coupling)
        k3 = spacetime_rate(tuple(v + step*k/2 for v, k in zip(y, k2)), coupling)
        k4 = spacetime_rate(tuple(v + step*k for v, k in zip(y, k3)), coupling)
        y = tuple(math.fsum((v, step*(k+2*l+2*m+n)/6)) for v,k,l,m,n in zip(y,k1,k2,k3,k4))
    return y


def hit(target, component, lo, hi, steps, coupling):
    assert trajectory(lo,steps,coupling)[component] <= target <= trajectory(hi,steps,coupling)[component]
    for _ in range(54):
        mid = (lo + hi) / 2
        if trajectory(mid,steps,coupling)[component] < target:
            lo = mid
        else:
            hi = mid
    t = (lo + hi) / 2
    return t, trajectory(t,steps,coupling)


def receiver(epsilon, steps, coupling):
    t_emit, em = hit(-epsilon,4,-3*epsilon,0.,steps,coupling)
    receiver_distance = -em[5]
    if coupling == 0:
        assert em[5] == em[6]
        return 0., t_emit, 0., receiver_distance
    t_arrive, arr = hit(receiver_distance+em[6],6,0.,3*epsilon,steps,coupling)
    assert abs(arr[6] - em[6] - receiver_distance) < 5e-16
    return arr[4]/epsilon,t_emit,t_arrive,receiver_distance


if __name__ == "__main__":
    jets = {str(lam):coefficient_jet(lam) for lam in (0,1)}
    d,e,f = map(float,jets["1"])
    cases=[]
    for exp in (5,6,7,8,9,10,11):
        eps = 2.**-exp
        basic = receiver(eps,16,1)[0]
        refined,em,arr,distance = receiver(eps,48,1)
        assert receiver(eps,16,0)[0] == 0
        assert refined > 0 and em < 0 < arr and distance > 0
        cases.append({"epsilon_power_of_two":-exp,"arrival_difference_over_epsilon":refined,
                      "emission_proper_time":em,"slow_arrival_proper_time":arr,"receiver_x":distance,
                      "step_refinement_delta":abs(basic-refined),
                      "linear_residual_over_eps_squared":(refined-d-e*eps)/eps**2,
                      "quadratic_residual_over_eps_cubed":(refined-d-e*eps-f*eps**2)/eps**3})
    assert max(i["step_refinement_delta"] for i in cases) < 2e-9
    assert abs(cases[-1]["linear_residual_over_eps_squared"]-f)<.02
    assert abs(cases[-1]["quadratic_residual_over_eps_cubed"])<10
    print(json.dumps({"status":"passed","sympy_version":sp.__version__,"time_lapse":"dt = a^2 b dτ",
            "inference":"The ray test assumes the admissible source polarizations have the specified constitutive speeds.",
            "exact_coefficients_of_scalar_label_difference_over_epsilon":{k:[str(x) for x in v] for k,v in jets.items()},
            "coefficients_at_lambda_one":[d,e,f],"external_clock":"The reading is an intersection label, not a clock tick.",
            "proper_time_rk4_examples":cases},sort_keys=True,indent=2,ensure_ascii=False))
