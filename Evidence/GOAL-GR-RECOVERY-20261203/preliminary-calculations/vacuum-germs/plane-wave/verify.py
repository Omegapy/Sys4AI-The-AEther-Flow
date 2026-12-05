"""Check a nonflat Ricci-flat pair with common connection and full clock covector."""
import json
import sympy as sp

u,v,x,y=coords=sp.symbols("u v x y",real=True)
scale=sp.symbols("scale",positive=True)
a,b=sp.cos(u),sp.cosh(u)
g0=sp.diag(0,0,a**2,b**2)
g0[0,1]=g0[1,0]=-1
ell=sp.Matrix([1,0,0,0])
g=scale*g0+2*scale*(scale-1)*ell*ell.T
inv=g.inv()
Tcov=sp.Matrix([1,1,0,0])/sp.sqrt(2)
observer=(-inv*Tcov).applyfunc(sp.factor)
assert sp.factor(Tcov.dot(inv*Tcov))==-1
assert sp.factor(Tcov.dot(observer))==1
def simple(e):
    return sp.factor(sp.trigsimp(sp.expand_trig(e)))
def cometric_connection(metric):
    inverse=metric.inv()
    def one(h,i,j):
        return simple(sum(inverse[h,k]*(metric[k,j].diff(coords[i])+metric[i,k].diff(coords[j])-metric[i,j].diff(coords[k])) for k in range(4))/2)
    return [[[one(h,i,j) for j in range(4)] for i in range(4)] for h in range(4)]
G0=cometric_connection(g0)
G=cometric_connection(g)
assert G==G0
assert all(G[0][i][j]==0 for i in range(4) for j in range(4))  # du is parallel.
def Riem(h,j,k,l):
    return simple(G[h][l][j].diff(coords[k])-G[h][k][j].diff(coords[l])+
                  sum(G[h][k][m]*G[m][l][j]-G[h][l][m]*G[m][k][j] for m in range(4)))
curvature=[[[[Riem(h,j,k,l) for l in range(4)] for k in range(4)] for j in range(4)] for h in range(4)]
ricci=sp.Matrix(4,4,lambda j,l:simple(sum(curvature[h][j][h][l] for h in range(4))))
assert ricci==sp.zeros(4)
# E^a_b = R^a_{cbd} U^c U^d, in units fixed by the common clock.
electric=sp.Matrix(4,4,lambda h,i:simple(sum(curvature[h][j][i][l]*observer[j]*observer[l] for j in range(4) for l in range(4))))
assert electric==sp.diag(0,0,1/(2*scale**2),-1/(2*scale**2))
tidal=sp.trace(electric*electric)
assert sp.factor(tidal-1/(2*scale**4))==0
assert observer.subs(scale,1)!=observer.subs(scale,2)
# Positive cos(u),cosh(u) near u=pi/4 permit one smooth volume expression.
volume=scale**2*a*b
k_trace=-simple(sum((volume*observer[i]).diff(coords[i]) for i in range(4))/volume)
assert simple(k_trace-(sp.tan(u)-sp.tanh(u))/(sp.sqrt(2)*scale))==0
assert sp.simplify((k_trace*sp.sqrt(2)*scale).subs(u,sp.pi/4) - (1-sp.tanh(sp.pi/4)))==0
print(json.dumps({
    "metric":"g_C=C(-2 du dv + cos(u)^2 dx^2 + cosh(u)^2 dy^2) + 2 C(C-1) du^2",
    "common_clock":"T=(u+v)/sqrt(2), normal squared=-1 for every C>0",
    "connections":"64/64 coordinate components equal to those for C=1",
    "Ricci_zero_components":16,
    "tidal_mixed_eigenvalues":["0","0","1/(2 C^2)","-1/(2 C^2)"],
    "tidal_contraction_at_scales_1_and_2":[str(tidal.subs(scale,1)),str(tidal.subs(scale,2))],
    "mean_curvature":"(tan u - tanh u)/(sqrt(2) C), strictly positive near u=pi/4",
    "scope":"Nonflat vacuum metrics and common prescribed covector checked directly. Local approximating dust families use the analytic constrained deformation. The respective timelike dust directions differ; the limiting zero current by itself contains neither direction."
},indent=2))
