"""Covariant screen stress with incident electric and both tensor polarizations."""
import json
import sympy as sp

z, B, beta, zeta, e, e_cross, h, c = sp.symbols('z B beta zeta e e_cross h c', real=True)
g = sp.diag(-1, 1, 1 + z*h, 1 - z*h)
g[2,3] = g[3,2] = z*c
field = sp.zeros(4)
for i,j,value in [(1,2,B+z*beta),(1,3,z*zeta),(0,2,z*e),(0,3,z*e_cross)]:
    field[i,j],field[j,i] = value,-value
inv=g.inv()
up=inv*field*inv
f2=sum(field[i,j]*up[i,j] for i in range(4) for j in range(4))
T=field*inv*field.T-g*f2/4
tt=sp.factor((T[2,2]-T[3,3])/2)
cross=sp.factor(T[2,3])
linear=lambda expr:sp.expand(sp.diff(expr,z).subs(z,0))
field_TT=linear(tt)
cross_TT=linear(cross)
Hx=linear(sp.sqrt(-g.det())*up[1,2]);Hy=linear(sp.sqrt(-g.det())*up[1,3])
assert field_TT==B*beta-B**2*h/2 and cross_TT==B*zeta-B**2*c/2
assert Hx==beta-B*h and Hy==zeta-B*c
plus=sp.factor(tt.subs({c:0,zeta:0,e_cross:0}))
remainder=sp.factor(plus-B**2/2-z*field_TT)
assert sp.factor(plus-((B+z*beta)**2-z**2*e**2)/(2*(1+z*h)))==0
assert sp.factor(remainder-z**2*((beta-B*h)**2-e**2)/(2*(1+z*h)))==0
print(json.dumps(dict(assumptions='Fixed coordinates, real quantities, signature -+++, local positive screen determinant. F_xy=B+z*beta, F_xz=z*zeta, F_ty=z*e, F_tz=z*e_cross, g_yy=1+zh, g_zz=1-zh, g_yz=zc. Finite plus-only sets c=zeta=e_cross=0.',sympy_version=sp.__version__,total_plus_linear=str(field_TT),total_cross_linear=str(cross_TT),excitation_xy=str(Hx),excitation_xz=str(Hy),finite_plus=str(plus),finite_remainder_including_electric=str(remainder)),sort_keys=True,indent=2))

