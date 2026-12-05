"""Check a Ricci-invisible normal jet in an exact flat dust spacetime."""
import itertools
import json
import sympy as s

r = s.symbols("r", positive=True)
H, kappa = s.symbols("H kappa", positive=True)
args = list(range(4))
metric_scale = r**(-s.Rational(2,3))
g = s.diag(-metric_scale**6,*([metric_scale**2]*3))
inv = g.inv()
def dx(a,f): return -3*H*f.diff(r)/2 if a==0 else s.S.Zero
def at_zero(f): return s.factor(f.subs(r,1))
gamma = {(i,j,k): s.factor(sum(inv[i,l]*(dx(j,g[k,l])+dx(k,g[j,l])-dx(l,g[j,k])) for l in args)/2)
         for i,j,k in itertools.product(args,repeat=3)}
def curvature(a,b,c,d):
    return dx(c,gamma[a,d,b])-dx(d,gamma[a,c,b])+sum(
        gamma[a,c,e]*gamma[e,d,b]-gamma[a,d,e]*gamma[e,c,b] for e in args)
Ric_all = s.Matrix(4,4,lambda b,d: s.factor(sum(curvature(a,b,a,d) for a in args)))
u_flat = s.Matrix([-metric_scale**3,0,0,0])
rho_all=3*H**2/(kappa*metric_scale**3)
assert (Ric_all-kappa*rho_all*(u_flat*u_flat.T+g/2)).applyfunc(s.factor)==s.zeros(4)
u_time=1/metric_scale**3
assert s.factor(u_time*dx(0,u_time)+gamma[0,0,0]*u_time**2)==0
assert s.factor(dx(0,metric_scale**6*rho_all*u_time))==0
Ric=Ric_all.subs(r,1)
g0=g.subs(r,1)
u=s.Matrix([-1,0,0,0])
rho=3*H**2/kappa
assert Ric == (kappa*rho*(u*u.T+g0/2)).applyfunc(s.expand)
assert at_zero(dx(0,g[0,0]))==-6*H
assert all(at_zero(sum(inv[i,j]*gamma[a,i,j] for i in args for j in args))==0 for a in args)
assert all(at_zero(gamma[0,i,j])==(H if i==j else 0) for i in (1,2,3) for j in (1,2,3))

sym=list(itertools.combinations_with_replacement(args,2))
variables=[(top,*pair) for top in args for pair in sym]
def dw(w,a,b,c): return int((a,min(b,c),max(b,c))==w)
def delta_Ric(w,b,c): return dw(w,0,b,c)-(sum(dw(w,a,b,a) for a in args) if c==0 else 0)
matrix=s.Matrix([[s.Rational(delta_Ric(w,b,c)+delta_Ric(w,c,b),2) for w in variables] for b,c in sym])
rank=matrix.rank()
assert rank==10
shear=(1,2,2)
assert all(delta_Ric(shear,b,c)==0 for b,c in itertools.product(args,repeat=2))
def delta_lower(a,b,c,d):
    return sum(g0[a,l]*(int(c==0)*dw(shear,l,d,b)-int(d==0)*dw(shear,l,c,b)) for l in args)
assert delta_lower(1,2,0,2)==1 and delta_lower(2,1,0,2)==0
assert at_zero(curvature(1,2,0,2)+curvature(2,1,0,2))==0
print(json.dumps({"domain_dimension":len(variables),"symmetric_ricci_rank":rank,
                  "kernel_dimension":len(variables)-rank,"ricci_changes_in_selected_direction":0,
                  "metric_curvature_symmetry_defect_per_unit_shear":1,
                  "initial_wave_gauge_residuals":[0]*4,"full_spacetime_einstein_residual_nonzero_components":0,
                  "full_dust_geodesic_and_continuity_residuals":[0,0]},indent=2,sort_keys=True))
