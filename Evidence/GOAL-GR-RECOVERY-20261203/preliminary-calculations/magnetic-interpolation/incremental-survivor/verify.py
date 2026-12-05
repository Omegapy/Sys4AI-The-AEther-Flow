"""Check the freely propagating principal modes on the incremental branch."""
import json
import sympy as sp

kx,ky,kz=sp.symbols("kx ky kz",real=True)
k=sp.Matrix([kx,ky,kz])
C=sp.Matrix([[0,-kz,ky],[kz,0,-kx],[-ky,kx,0]])
assert C*k==sp.zeros(3,1)
assert (C*C-k*k.T+k.dot(k)*sp.eye(3)).applyfunc(sp.expand)==sp.zeros(3)
# Principal Maxwell symbol on (E,B), with the common Lorentz light speed.
maxwell=sp.zeros(3).row_join(-C).col_join(C.row_join(sp.zeros(3)))
off_axis=sp.Matrix([2,-3,6])
sub=dict(zip(k,off_axis))
n=off_axis/7
e1=sp.Matrix([3,2,0])/sp.sqrt(13)
e2=n.cross(e1)
assert n.dot(n)==e1.dot(e1)==e2.dot(e2)==1
assert n.dot(e1)==n.dot(e2)==e1.dot(e2)==0
symbol=maxwell.subs(sub)
for e in (e1,e2):
    for sign in (-1,1):
        magnetic=sign*n.cross(e)
        mode=e.col_join(magnetic)
        assert n.dot(magnetic)==0
        assert (symbol*mode-7*sign*mode).applyfunc(sp.simplify)==sp.zeros(6,1)
for h in (e1*e1.T-e2*e2.T,e1*e2.T+e2*e1.T):
    assert h*n==sp.zeros(3,1) and sp.trace(h)==0 and sp.trace(h*h)==2
# Pressureless longitudinal physical variables are density and velocity:
# d_t delta_rho + rho div(delta_v)=0 and d_t delta_v=0 at principal order.
rho=sp.symbols("rho",positive=True)
nil=sp.zeros(4)
nil[0,1:4]=rho*k.T
assert nil*nil==sp.zeros(4)
assert nil.subs(sub).rank()==1
J0,mu,j1,j2,j3=sp.symbols("J0 mu j1 j2 j3",positive=True)
dust=-mu*sp.sqrt(J0**2-j1**2-j2**2-j3**2)
hess=sp.hessian(dust,(j1,j2,j3)).subs({j1:0,j2:0,j3:0})
assert hess==mu*sp.eye(3)/J0
print(json.dumps({
    "arbitrary_k":"C(k)^2=k k^T-|k|^2 identity; Gauss constraints remove the longitudinal Maxwell amplitudes",
    "oblique_wavevector":[2,-3,6],"wavevector_norm":7,
    "physical_Maxwell_roots_checked":[-7,7],"independent_transverse_polarizations":2,
    "transverse_trace_free_tensor_polarizations":2,
    "dust_principal_block":"N^2=0, rank one at nonzero k; velocity divergence changes density",
    "spatial_current_kinetic_hessian":"mu/J^0 times the identity",
    "scope":"Physical frozen principal data and quadratic kinetic signs on the regular incremental branch. Time-dependent lower-order couplings, caustics and the local existence theorem have distinct scopes."
},indent=2))
