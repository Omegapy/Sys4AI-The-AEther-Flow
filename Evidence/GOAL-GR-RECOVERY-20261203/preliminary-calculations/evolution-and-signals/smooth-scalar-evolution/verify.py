"""Check the reduced potential symbol, order gaps, and smooth nonanalytic sample."""
import json
import sympy as sp

ix = range(4)
G = sp.Matrix(4,4,lambda i,j:sp.Symbol(f"g{min(i,j)}{max(i,j)}"))
xi=sp.Matrix(sp.symbols("R0:4"))
amp=sp.Matrix(sp.symbols("a0:4"))
# Independent covariant potential amplitude, F_ab = xi_a a_b - xi_b a_a.
skew = sp.Matrix(4,4,lambda a,b:xi[a]*amp[b]-xi[b]*amp[a])
for j in ix:
    divergence = sum(G[i,m]*xi[i]*skew[m,j] for i in ix for m in ix)
    reduced = divergence + xi[j]*(xi.T*G*amp)[0]
    assert sp.expand(reduced-(xi.T*G*xi)[0]*amp[j])==0

weights={"g":3,"potential":3,"scalar":3,"u":2,"rho":1}
rows={
 "transported_einstein":(0,"g",3,{"g":2,"potential":2,"scalar":2,"u":1,"rho":0}),
 "maxwell":(1,"potential",2,{"g":1,"potential":1}),
 "scalar":(1,"scalar",2,{"g":1,"scalar":1}),
 "geodesic":(1,"u",1,{"g":1,"u":0}),
 "continuity":(0,"rho",1,{"g":1,"u":1,"rho":0}),
}
for eq,(weight,field,principal_order,lower) in rows.items():
    assert principal_order==weights[field]-weight
    assert all(order<weights[var]-weight for var,order in lower.items())

# An oblique spatial wave covector and a future timelike background velocity.
xi0=sp.Symbol("xi0",real=True)
space=sp.Matrix([2,-3,6])
v=sp.Matrix([sp.Rational(3,5),0,0])
W=1/sp.sqrt(1-v.dot(v))
wave=-xi0**2+space.dot(space)
transport=W*(xi0+v.dot(space))
roots=sorted(sp.solve(wave*transport,xi0))
assert roots==[-7,-sp.Rational(6,5),7]
uniform_gap=(1-sp.sqrt(v.dot(v)))*sp.sqrt(space.dot(space))
assert min(roots[1]-roots[0],roots[2]-roots[1]) >=uniform_gap>0

# Flat spatial torus, pure-trace extrinsic curvature, no charge.
x,y=sp.symbols("x y",real=True)
eps=sp.Rational(1,8)
bump=sp.exp(-1/sp.sin(y/2)**2)
fp=sp.diff(bump,y);B=eps*sp.cos(x)
rho=3-(eps**2*fp**2+B**2)/2
assert sp.expand(6-2*(rho+(eps**2*fp**2+B**2)/2))==0
assert sp.diff(bump,y,2).subs(y,sp.pi).simplify()==-1/(2*sp.E)
a=sp.symbols("a",positive=True)
assert sp.simplify(sp.diff(a**3*sp.exp(-a**2),a) - a**2*(3-2*a**2)*sp.exp(-a**2))==0
assert -sp.diff(B,x)==eps*sp.sin(x)
assert 3-eps**2==sp.Rational(191,64)
# exp(3/2)>1+3/2>(3/2)**(3/2), checked by squaring positive factors.
assert sp.Rational(5,2)**2>sp.Rational(3,2)**3
assert eps**2/(3-eps**2)==sp.Rational(1,191)
print(json.dumps({"maxwell_symbol":"g(xi,xi) times the identity on all four potentials",
                  "lower_derivative_orders_checked":sum(len(row[3]) for row in rows.values()),
                  "normal_roots":list(map(str,roots)),"uniform_root_gap_lower_bound":str(uniform_gap),
                  "density_lower_bound":"191/64","bias_upper_bound":"1/191",
                  "normal_scalar_acceleration_at_pi":"-1/(16*e)",
                  "initial_electric_derivative_z":"sin(x)/8"},
                 indent=2,sort_keys=True))
