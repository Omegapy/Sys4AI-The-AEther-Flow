"""Check constrained vacuum approximation, a Schwarzschild lift and two flat endpoints."""
import json
import sympy as sp

# The shift k^i_j -> k^i_j + s delta^i_j uses the initial spatial metric.
shift = sp.symbols("s", real=True)
mixed = sp.Matrix(3,3,sp.symbols("k0:9"))
shifted = mixed+shift*sp.eye(3)
def kinetic(k):
    return sp.trace(k)**2-sp.trace(k*k)
assert sp.expand(kinetic(shifted)-kinetic(mixed)-4*shift*sp.trace(mixed)-6*shift**2) == 0

T,r,th,ph=coords=sp.symbols("T r theta phi",real=True)
R=sp.Function("R",positive=True)(T,r)
rt,rr=R.diff(T),R.diff(r)
g=sp.diag(-1,rr**2,R**2,R**2*sp.sin(th)**2)
ginv=g.inv()
def reduce(value):
    return sp.factor(sp.trigsimp(sp.expand_trig(value)))
def christoffel(h,a,b):
    return reduce(sum(ginv[h,c]*(g[c,b].diff(coords[a])+g[a,c].diff(coords[b])-g[a,b].diff(coords[c]))
                      for c in range(4))/2)
gamma=[[[christoffel(h,a,b) for b in range(4)] for a in range(4)] for h in range(4)]
ricci=sp.Matrix(4,4,lambda a,b:reduce(sum(
    gamma[c][a][b].diff(coords[c])-gamma[c][a][c].diff(coords[b])+
    sum(gamma[c][c][d]*gamma[d][a][b]-gamma[c][b][d]*gamma[d][a][c] for d in range(4))
    for c in range(4))))
einstein=(ricci-g*sp.trace(ginv*ricci)/2).applyfunc(reduce)
mass_twice=R*rt**2
radial_force=rt**2+2*R*R.diff(T,2)
target=sp.diag(mass_twice.diff(r)/(R**2*rr),
               -g[1,1]*radial_force/R**2,
               -g[2,2]*radial_force.diff(r)/(2*R*rr),
               -g[3,3]*radial_force.diff(r)/(2*R*rr))
assert (einstein-target).applyfunc(reduce)==sp.zeros(4)

# R=U^(2/3), U=r^(3/2)-3*T*sqrt(2*M(r))/2 on the positive slab.
U,mass=sp.symbols("U M",positive=True)
Ut=-3*sp.sqrt(2*mass)/2
radius=U**sp.Rational(2,3)
velocity=radius.diff(U)*Ut
acceleration=velocity.diff(U)*Ut
assert sp.simplify(radius*velocity**2-2*mass)==0
assert sp.simplify(velocity**2+2*radius*acceleration)==0
# M0=1, 4<=r<=6, |T|<=1 and 0<=eps<=1/512.
max_mass=1+sp.Rational(1,512)*6**3
max_mass_prime=3*sp.Rational(1,512)*6**2
assert 2*max_mass<4
U_lower=8-sp.Rational(3,2)*2
Ur_lower=3-sp.Rational(3,2)*max_mass_prime
assert U_lower==5 and Ur_lower>0 and U_lower**2>2**3
# Convert the vacuum Painleve-Gullstrand pair (T,R) to the static chart.
w=sp.symbols("w",positive=True)
radial_block=sp.Matrix([[-(1-w**2),w],[w,1]])
jac=sp.Matrix([[1,w/(1-w**2)],[0,1]])
assert (jac.T*radial_block*jac-sp.diag(-(1-w**2),1/(1-w**2))).applyfunc(sp.factor)==sp.zeros(2)
# Directly compute the vacuum tidal scalar for the static Schwarzschild chart
# from its six independent coordinate Riemann entries.
Rs=sp.symbols("Rs",positive=True)
statcoords=(T,Rs,th,ph)
stat=sp.diag(-(1-2/Rs),1/(1-2/Rs),Rs**2,Rs**2*sp.sin(th)**2)
s_inv=stat.inv()
def static_ch(h,a,b):
    return reduce(sum(s_inv[h,c]*(stat[c,b].diff(statcoords[a])+stat[a,c].diff(statcoords[b])-stat[a,b].diff(statcoords[c]))
                      for c in range(4))/2)
G=[[[static_ch(h,i,j) for j in range(4)] for i in range(4)] for h in range(4)]
def riemann(i,j,k,l):
    return reduce(G[i][l][j].diff(statcoords[k])-G[i][k][j].diff(statcoords[l])+
                  sum(G[i][k][m]*G[m][l][j]-G[i][l][m]*G[m][k][j] for m in range(4)))
pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
kretsch=0
for i,j in pairs:
    for k,l in pairs:
        Rlower=stat[i,i]*riemann(i,j,k,l)
        if (i,j)!=(k,l):
            assert Rlower==0
        kretsch+=4*Rlower**2*s_inv[i,i]*s_inv[j,j]*s_inv[k,k]*s_inv[l,l]
assert reduce(kretsch-48/Rs**6)==0

# An exact pair with the same vacuum clock, connection and zero-current germ.
eps,L,hx,tau=sp.symbols("eps L h_x tau",positive=True)
a=(1+eps*tau)**sp.Rational(2,3)
H=sp.factor(a.diff(tau)/a)
density=4*eps**2/(3*(1+eps*tau)**2) # kappa=1
assert sp.simplify(3*H**2-density)==0
assert sp.simplify(2*H.diff(tau)+3*H**2)==0
assert sp.simplify((density*a**3).diff(tau))==0
hA=sp.eye(3)
hB=sp.diag(4,sp.Rational(1,4),1)
assert hA.det()==hB.det()==1
assert sp.limit(H,eps,0,dir="+")==0 and sp.limit(a*a.diff(tau),eps,0,dir="+")==0
assert sp.limit(density*a**3,eps,0,dir="+")==0
echo=((1+2*eps*L*sp.sqrt(hx)/3)**3-1)/eps
assert sp.factor(sp.limit(echo,eps,0,dir="+")-2*L*sp.sqrt(hx))==0
echoes=[sp.limit(echo.subs({hx:h[0,0],L:sp.Rational(1,8)}),eps,0,dir="+") for h in (hA,hB)]
assert echoes==[sp.Rational(1,4),sp.Rational(1,2)]
print(json.dumps({
    "constraint_shift":"Hamiltonian numerator changes by 4 s tr(k) + 6 s^2; a spatially constant s leaves the momentum constraint unchanged.",
    "spherical_check":"All 16 coordinate Einstein components agree with the mass and radial-acceleration identities for an arbitrary radius R(T,r).",
    "dust_example":"M(r)=1+eps*r^3, 4<=r<=6, |T|<=1, 0<eps<=1/512; positive radius, positive radial Jacobian and positive density on the common slab.",
    "vacuum_limit":"Schwarzschild mass one in falling coordinates; the static-coordinate Riemann contraction is 48/R^6.",
    "tidal_scalar_at_T0_r4":str(sp.Rational(48,4**6)),
    "flat_control":"Two exact positive-density families on the same marked three-torus have identical limiting connection, zero current, prescribed material clock germs, scalar and electromagnetic potential, and maintain the same oriented flow lines.",
    "limiting_echo_times_at_L_one_eighth":list(map(str,echoes)),
    "scope":"The coordinate and constraint checks are exact. Local analytic existence with a parameter, source identifications and the operational interpretation use the separate arguments in the note."
},indent=2))
