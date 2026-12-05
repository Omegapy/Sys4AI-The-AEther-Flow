"""Check source material acceleration and two different clocks with the same dust stress."""
import json
import sympy as sp


def source_motion():
    omega = sp.symbols("omega", positive=True)
    q, p, ui, acceleration = sp.symbols("q p u_i acceleration_i", real=True)
    dq_i, dp_i = sp.symbols("dq_i dp_i", real=True)
    mu = sp.symbols("mu", positive=True)
    uq, up = p, -omega**2*q
    dmu_i = p*dp_i + omega**2*q*dq_i
    u_mu = sp.expand(p*up + omega**2*q*uq)
    contact_derivative = up*dq_i - uq*dp_i
    # Interior derivative of -mu u-flat using u.u-flat = -1.
    current_derivative = -u_mu*ui - dmu_i - mu*acceleration
    assert u_mu == 0 and sp.expand(contact_derivative + dmu_i) == 0
    residue = sp.factor(contact_derivative - current_derivative)
    assert residue == mu*acceleration
    return {"u_mu": str(u_mu), "contact_equation_difference": str(residue),
            "consequence": "For mu>0 every material flow line has zero four-acceleration."}


def marked_clock(amplitude):
    tau, rho = sp.symbols("tau rho", real=True, positive=True)
    q = amplitude*sp.cos(tau)
    p = -amplitude*sp.sin(tau)
    mu = sp.trigsimp(1 + (p**2 + q**2)/2)
    theta = tau + amplitude**2*sp.sin(2*tau)/4
    chi = sp.trigsimp(sp.diff(theta, tau) + p*sp.diff(q, tau))
    assert sp.simplify(chi-mu) == 0
    assert sp.diff(q,tau) == p and sp.diff(p,tau) == -q
    n = rho/mu
    assert sp.expand(n*mu-rho) == 0
    return {"q_at_reference":str(q.subs(tau,0)), "p_at_reference":str(p.subs(tau,0)),
            "I":str(mu-1), "mu":str(mu), "number_density_over_rho":str(sp.cancel(n/rho)),
            "chi_tau":str(chi), "gravitating_density_over_rho":"1"}


if __name__ == "__main__":
    first, second = [marked_clock(sp.Integer(a)) for a in (1, 2)]
    assert sp.Rational(first["number_density_over_rho"])/sp.Rational(second["number_density_over_rho"]) == 2
    print(json.dumps({"motion":source_motion(), "fixed_constants":{"m":1,"omega":1},
                      "same_metric_velocity_density_and_Maxwell_field":[first,second],
                      "number_density_ratio_first_to_second":"2"}, indent=2))
