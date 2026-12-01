"""Differentiate the covariant Maxwell stress with both the metric and F varied."""

import json
import sympy as sp


def calculate():
    eps = sp.symbols("eps", real=True)
    B, beta, zeta, h, cross = sp.symbols("B beta zeta h c", real=True)
    g = sp.diag(-1, 1, 1 + eps*h, 1 - eps*h)
    g[2,3] = g[3,2] = eps*cross
    form = sp.zeros(4)
    form[1,2], form[1,3] = B + eps*beta, eps*zeta
    form[2,1], form[3,1] = -form[1,2], -form[1,3]
    gi = g.inv()
    raised = gi*form*gi
    invariant = sum(form[i,j]*raised[i,j] for i in range(4) for j in range(4))
    stress = form*gi*form.T - g*invariant/4
    excitation = sp.sqrt(-g.det())*raised

    def linear(x):
        return sp.factor(sp.diff(x,eps).subs(eps,0))

    plus = (stress[2,2]-stress[3,3])/2
    projections = {"delta_T_yy": linear(stress[2,2]), "delta_T_zz": linear(stress[3,3]),
                   "delta_T_plus": linear(plus), "delta_T_cross": linear(stress[2,3]),
                   "delta_H_xy": linear(excitation[1,2]), "delta_H_xz": linear(excitation[1,3])}
    expected = [B*beta, -B*beta+B**2*h, B*beta-B**2*h/2, B*zeta-B**2*cross/2,
                beta-B*h, zeta-B*cross]
    assert all(sp.simplify(observed-oracle)==0 for observed,oracle in zip(projections.values(),expected,strict=True))
    field_only = projections["delta_T_plus"].subs(h,0)
    metric_only = projections["delta_T_plus"].subs(beta,0)
    assert sp.simplify(projections["delta_T_plus"]-field_only-metric_only)==0
    assert sp.simplify(projections["delta_T_plus"].subs(beta,B*h/2))==0
    pure_plus = sp.factor(plus.subs({cross:0,zeta:0}))
    baseline = pure_plus.subs(eps,0)
    remainder = sp.factor(pure_plus-baseline-eps*projections["delta_T_plus"])
    exact = eps**2*(beta-B*h)**2/(2*(1+eps*h))
    assert sp.simplify(remainder-exact)==0
    return {"sympy":sp.__version__,"independent_variables":"e scales (h,c,beta,zeta); F_xy=B+e beta, F_xz=e zeta, g_yy=1+e h, g_zz=1-e h, g_yz=e c",
            "first_variations":{k:str(v) for k,v in projections.items()},
            "pure_metric_at_B_squared_one_half":str(sp.simplify(metric_only.subs(B**2,sp.Rational(1,2)))),
            "pure_field_at_fixed_metric":str(field_only),"compensated_linear_variation":"0 for beta=B*h/2",
            "finite_pure_plus_stress":str(pure_plus),"exact_remainder":str(remainder),
            "domain":"Local orthonormal background, linear variations at eps=0; exact pure-plus remainder wherever 1+eps*h is nonzero on the Lorentzian branch."}


if __name__=="__main__":
    print(json.dumps(calculate(),sort_keys=True,indent=2))
