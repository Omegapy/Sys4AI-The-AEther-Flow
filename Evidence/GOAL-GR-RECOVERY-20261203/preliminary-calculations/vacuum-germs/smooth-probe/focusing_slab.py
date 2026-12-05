"""Exact tidal tensor and two-parameter bounds for a contracting, dilute dust laboratory."""
import json
import sympy as sp


t, e = sp.symbols("t e", real=True)
half, one_third = sp.Rational(1,2), sp.Rational(1,3)
emax = sp.Rational(1,16)
volume = 1 - (1+3*e)*t + sp.Rational(3,4)*(2*e+3*e**2)*t**2
rho = (2*e+3*e**2) / volume
exponents = (-one_third, 2*one_third, 2*one_third)
rates = [(volume.diff(t)/3 + one_third - p) / volume for p in exponents]
expansion = sum(rates)
tidal = [sp.factor(-rate.diff(t)-rate**2) for rate in rates]


def zero(expr):
    assert sp.cancel(expr) == 0


def bernstein_range(polynomial):
    """Convex-hull bound after mapping the closed parameter rectangle to a unit square."""
    reduced = sp.Poly(polynomial.subs({e:e*emax, t:t*half}),e,t)
    deg_e, deg_t = reduced.degree_list()
    coefficients = []
    for i in range(deg_e+1):
        for j in range(deg_t+1):
            value = sum(c * sp.binomial(i,k) * sp.binomial(j,l)
                        / (sp.binomial(deg_e,k) * sp.binomial(deg_t,l))
                        for (k,l),c in reduced.terms() if k <= i and l <= j)
            coefficients.append(value)
    return min(coefficients), max(coefficients)


zero(expansion - volume.diff(t)/volume)
zero((expansion**2 - sum(h**2 for h in rates))/2 - rho)
zero(rho.diff(t) + expansion*rho)
for h in rates:
    zero(h.diff(t) + expansion*h - rho/2)
zero(sum(tidal)-rho/2)
minimum_volume = 1-(1+3*emax)*half
assert minimum_volume == sp.Rational(13,32)
rows = []
for p, eigenvalue, bound in zip(exponents[:2],tidal[:2],[38,29]):
    leading = sp.factor(eigenvalue.diff(e).subs(e,0))
    vacuum = p*(1-p)/(1-t)**2
    zero(eigenvalue.subs(e,0)-vacuum)
    expected = (3*t**2-6*t-1 if p < 0 else 2)/(3*(1-t)**3)
    zero(leading-expected)
    residual = sp.cancel((eigenvalue-vacuum-e*leading)/e**2)
    numerator = sp.cancel(residual * volume**2 * (1-t)**3)
    low, high = bernstein_range(numerator)
    limit = max(abs(low),abs(high)) / (minimum_volume**2 * (1-half)**3)
    assert limit < bound
    rows.append({"Kasner_exponent":str(p),"linear_coefficient":str(expected),
                 "Bernstein_numerator_bounds":[str(low),str(high)],
                 "uniform_remainder_coefficient":str(limit),"rounded_bound":bound,
                 "edge_tidal_eigenvalue":str(eigenvalue.subs({t:half,e:emax}))})

trace_first = sp.factor(sum(tidal).diff(e).subs(e,0))
zero(trace_first-1/(1-t))
trace_error = sp.cancel((rho/2-e/(1-t))/e**2)
trace_numerator = sp.cancel(trace_error * volume * (1-t))
lo, hi = bernstein_range(trace_numerator)
trace_max = max(abs(lo),abs(hi))/(minimum_volume*(1-half))
assert lo > 0 and trace_max < 15
edge = (rho/2).subs({t:half,e:emax})
assert edge == sp.Rational(280,1769)
print(json.dumps({"Ricci_and_constraint_residuals":"zero for all parameters",
                  "dimensionless_domain":{"time":"[0,1/2]","density_parameter":"[0,1/16]"},
                  "minimum_volume_bound":str(minimum_volume),"eigenvalues":rows,
                  "trace_first_order":str(trace_first),"trace_remainder_bounds":[0,str(trace_max)],
                  "edge_focusing":str(edge),"edge_first_order":"1/8"},indent=2,sort_keys=True))
