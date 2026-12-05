"""Check the density deformation and an independently boosted vacuum tidal reading."""
import functools
import itertools
import json
import sympy as s

sig,s1,s2,s3=s.symbols("sig k1 k2 k3",real=True)
eigs=(s1,s2,s3)
def constraint(vals):return (sum(vals)**2-sum(i**2 for i in vals))/2
assert s.expand(constraint([i+sig for i in eigs])-constraint(eigs)-2*sig*sum(eigs)-3*sig**2)==0

time,r,theta,phi=s.symbols("t r theta phi",real=True)
coords=[time,r,theta,phi];d=range(4);f=1-2/r
g=s.diag(-f,1/f,r**2,r**2*s.sin(theta)**2)
inv=g.inv()
@functools.lru_cache(None)
def gamma(a,b,c):
    return s.factor(sum(inv[a,k]*(g[k,b].diff(coords[c])+g[k,c].diff(coords[b])-g[b,c].diff(coords[k])) for k in d)/2)
@functools.lru_cache(None)
def riemann(a,b,c,e):
    if c==e:return s.S.Zero
    expression=(gamma(a,e,b).diff(coords[c])-gamma(a,c,b).diff(coords[e])
                +sum(gamma(a,c,k)*gamma(k,e,b)-gamma(a,e,k)*gamma(k,c,b) for k in d))
    return s.trigsimp(expression).subs({theta:s.pi/2,r:4}).simplify()
assert all(sum(riemann(a,b,a,e) for a in d)==0 for b,e in itertools.product(d,repeat=2))
g0=g.subs({theta:s.pi/2,r:4})
basis=[s.eye(4)[:,i]/s.sqrt(abs(g0[i,i])) for i in d]
v=s.Rational(3,5);W=s.Rational(5,4)
u=W*(basis[0]+v*basis[3])
spatial=[basis[1],basis[2],W*(v*basis[0]+basis[3])]
assert (u.T*g0*u)[0]==-1 and all((q.T*g0*u)[0]==0 for q in spatial)
def E(vector,other):
    return s.simplify(sum(vector[a]*u[b]*other[c]*u[e]*g0[a,a]*riemann(a,b,c,e)
                     for a,b,c,e in itertools.product(d,repeat=4) if vector[a]*u[b]*other[c]*u[e]!=0))
tidal=s.Matrix(3,3,lambda i,j:E(spatial[i],spatial[j]))
expected=s.diag(-s.Rational(59,1024),s.Rational(43,1024),s.Rational(1,64))
assert tidal==expected and tidal.trace()==0
print(json.dumps({"density_times_kappa":"2*s*trace(k)+3*s^2","slice_momentum_change":0,
                  "Schwarzschild_mass":1,"Schwarzschild_radius":4,"marked_initial_azimuthal_speed":"3/5",
                  "tidal_eigenvalues_in_marked_rest_frame":[str(tidal[i,i]) for i in range(3)],
                  "tidal_trace":str(tidal.trace()),"vacuum_Ricci_nonzero_components":0},
                 sort_keys=True,indent=2))
