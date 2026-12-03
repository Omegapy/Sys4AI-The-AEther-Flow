"""Check a clock-phase relabelling and reversed spacelike ranking.

Run with Python and SymPy 1.14.0. The calculation concerns constant action
on the comoving magnetic family and the emitter's own round trips.
"""
from fractions import Fraction as F
import json
import sympy as s


def canonical_one_form():
    I, w = s.symbols("I omega", positive=True)
    alpha = s.symbols("alpha", real=True)
    q = s.sqrt(2*I/w)*s.sin(alpha)
    p = s.sqrt(2*I*w)*s.cos(alpha)
    assert s.trigsimp((p*p+w*w*q*q)/2-w*I) == 0
    coefficients = {}
    for coordinate in (I,alpha):
        coef = s.trigsimp(p*q.diff(coordinate)-(p*q/2).diff(coordinate))
        assert s.simplify(coef - (I if coordinate==alpha else 0)) == 0
        coefficients[str(coordinate)] = str(coef)
    # In (theta_bar,alpha,I) the current couples to dtheta_bar + I dalpha.
    time, space = s.symbols("tau chi", real=True)
    theta = s.Function("theta")(time,space)
    phase = s.Function("alpha0")(time)
    offset = s.Function("f")(space)
    for component in (time,space):
        identity = ((theta-I*offset).diff(component) + I*(phase+offset).diff(component)
                    - theta.diff(component) - I*phase.diff(component))
        assert s.simplify(identity) == 0
    assert offset.diff(time) == 0
    return coefficients


def marked_event_check():
    # The chosen bound applies to each proper phase rate on both selected runs.
    slope, rate_min, rate_max = F(1,4), F(1), F(51,50)
    length, length_error = F(1,50_000), F(1,10**9)
    delay = length/8
    # With A(tau)>=1, the largest axial comoving light travel in the metric
    # from time 0 to delay is delay. The marked remote event lies beyond it.
    assert 0 < delay < length - length_error
    assert slope**2 < rate_min**2
    uniform = (rate_min*delay,rate_max*delay)
    tilted = (uniform[0]-slope*(length+length_error),
              uniform[1]-slope*(length-length_error))
    assert tilted[1] < 0 < uniform[0]
    return {
        "comparison":"phase at emitter after delay minus phase at reflector at emission scalar time",
        "delay":str(delay),"slope":str(slope),
        "uniform_phase_difference":list(map(str,uniform)),
        "tilted_phase_difference":list(map(str,tilted)),
        "emitter_phase_shift_on_all_returns":"0",
        "tilted_gradient_norm_upper":str(-rate_min**2+slope**2),
        "tilted_wedge_coefficient":"slope / V up to orientation",
    }


if __name__ == "__main__":
    print(json.dumps({"canonical_oscillator_one_form_after_exact_term":canonical_one_form(),
                      "marked_events":marked_event_check()},sort_keys=True,indent=2))

