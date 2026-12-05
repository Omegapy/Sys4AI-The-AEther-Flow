"""Verify the full tidal correction, its Weyl projection and a marked boosted reading."""
import json
import sympy as s
K=s.Matrix(3,3,lambda i,j:s.Symbol("k"+str(min(i,j))+str(max(i,j)),real=True))
R=s.Matrix(3,3,lambda i,j:s.Symbol("r"+str(min(i,j))+str(max(i,j)),real=True))
x=s.symbols("x",positive=True)
g=s.eye(3); tr=K.trace(); Ks=K+x*g
density=2*x*tr+3*x**2
def gauss(k,spacetime_spatial_ricci):return R+k.trace()*k-k*k-spacetime_spatial_ricci
delta=(gauss(Ks,density*g/2)-gauss(K,s.zeros(3))).applyfunc(s.expand)
assert delta==x*K+x**2*g/2
assert s.expand(delta.trace()-density/2)==0
assert (delta-density*g/6-x*(K-tr*g/3)).applyfunc(s.expand)==s.zeros(3)
seed=s.diag(-s.Rational(59,1024),s.Rational(43,1024),s.Rational(1,64))
k0=s.diag(s.Rational(1,8),s.Rational(1,16),s.Rational(3,16));eps=s.Rational(1,32)
physical=seed+eps*k0+eps**2*g/2
assert physical*2048==s.diag(-109,91,45)
assert physical.trace()==s.Rational(27,2048)
print(json.dumps({"difference":"s*k + s^2*h/2","linear_remainder_operator_norm":"s^2/2",
                  "electric_Weyl_difference":"s*(k-trace(k)*h/3)",
                  "dimensionless_parameter":"1/32","finite_density_times_kappa_M_squared":"27/1024",
                  "boosted_finite_dust_tides_times_M_squared":[str(physical[i,i]) for i in range(3)],
                  "finite_trace_times_M_squared":str(physical.trace())},indent=2,sort_keys=True))
