"""Check the source Fourier restriction and a target with first-order vorticity."""
import json
import sympy as sp

kx,ky,kz=sp.symbols("k_x k_y k_z",real=True)
k=sp.Matrix([kx,ky,kz])
curl=sp.Matrix([[0,-kz,ky],[kz,0,-kx],[-ky,kx,0]])
assert curl*k==sp.zeros(3,1)
assert (curl*curl-(k*k.T-k.dot(k)*sp.eye(3))).applyfunc(sp.expand)==sp.zeros(3)
oblique={kx:2,ky:-3,kz:6}
assert curl.subs(oblique).rank()==2
rho=sp.symbols("rho",positive=True)
material=sp.Matrix([[0,-7*rho],[0,0]])
assert material.rank()==1 and material**2==sp.zeros(2)

epsilon,delta,x,y=sp.symbols("epsilon delta x y",real=True)
energy=3-epsilon**2*sp.cos(x)**2/64
momentum=-epsilon*sp.sin(x)/8
w=momentum/sp.sqrt(energy**2-momentum**2)
linear_w=sp.simplify(sp.diff(w,epsilon).subs(epsilon,0))
linear_vort=sp.simplify(sp.diff(linear_w,x).subs(x,0))
assert linear_w==-sp.sin(x)/24 and linear_vort==-sp.Rational(1,24)
# Divide the smooth w(delta**2) by delta, expressing the result without
# a quotient by delta. This expression extends smoothly through delta=0.
denom_delta=sp.sqrt((energy**2-momentum**2).subs(epsilon,delta**2))
shift=-delta*sp.sin(x)/(8*denom_delta)
assert sp.simplify(delta*shift - w.subs(epsilon,delta**2))==0
assert sp.simplify(sp.diff(shift,delta).subs(delta,0))==linear_w
v0=sp.symbols("v0",positive=True)
U=-v0*delta*y
W=delta*y
v=v0+shift
assert sp.simplify(sp.diff(U,y)+v*sp.diff(W,y)-w.subs(epsilon,delta**2))==0
assert sp.diff(U,x)+v*sp.diff(W,x)==0
assert sp.simplify(sp.diff(w.subs(epsilon,delta**2),delta).subs(delta,0))==0
assert sp.simplify(sp.diff(w.subs(epsilon,delta**2),delta,2).subs(delta,0)/2)==linear_w
print(json.dumps({"oblique_wave_vector":[2,-3,6],"spatial_curl_constraint_rank":2,
                  "remaining_velocity_dimension":1,"two_field_transport_matrix_rank":1,
                  "two_field_transport_squared_rank":0,
                  "first_order_target_velocity":str(linear_w),
                  "first_order_target_vorticity_at_origin":str(linear_vort),
                  "source_scale":"delta","target_vorticity_scale":"delta**2"},
                 indent=2,sort_keys=True))
