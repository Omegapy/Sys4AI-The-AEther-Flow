"""Check quantitative weak-bias bounds for the affine axial compression rate."""
import json
from fractions import Fraction as Q
import sympy as sp


def normalized_rate_identity():
    z, f, d, m, s, eta, h = sp.symbols("z f D M S eta H", positive=True)
    bias = z*f**sp.Rational(1,4)/d**sp.Rational(3,4)
    slope = (z*eta*h/(2*m*f*d)) / (s/z)
    normalized = sp.simplify(slope/(eta*bias**2))
    assert normalized == h*sp.sqrt(d)/(2*m*f**sp.Rational(3,2)*s)
    return str(normalized)


def weak_interval():
    p = Q(5,4)
    x = p*p
    z_max = Q(1,8)
    b0 = (3*x*x-4*x-3)/(2*(x-3))
    b1 = (x**3+9*x*x-21*x-5)/(8*p*(x-3))
    assert 0 < b0 < b1 < 1
    curvature = (1+x)**3/(4*(3-x))
    assert curvature < 3
    f_max = 1 + p*z_max
    d_min = 1 - 2*p*z_max
    s_max = 1 + z_max*p/4 + 3*z_max*(p+2*z_max*3)/(4*d_min)
    lower = b0*d_min/(2*f_max**2*s_max)
    upper = 1/(2*d_min)
    assert lower == Q(7635584,58156489) and Q(1,8) < lower
    assert upper == Q(8,11) and upper < Q(3,4)
    return {"B0_lower":str(b0), "B1_lower":str(b1), "f_upper":str(f_max),
            "D_lower":str(d_min), "S_upper":str(s_max),
            "normalized_growth_squared_lower":str(lower),
            "normalized_growth_squared_upper":str(upper),
            "simple_strict_bounds":["1/8", "3/4"]}


if __name__ == "__main__":
    print(json.dumps({"minus_c_squared_over_eta_b_squared": normalized_rate_identity(),
                      "weak_interval":weak_interval()}, indent=2))
