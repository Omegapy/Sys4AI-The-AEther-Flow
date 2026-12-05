"""Check the order-three frozen metric block and the graded order calculation."""
import json
import sympy as sp

a = sp.symbols("a", real=True)
A = sp.Matrix([[0,1,0],[0,0,1],[a,1,-a]])
eigen = sp.diag(-1,-a,1)
V = sp.Matrix([[1,1,1],[-1,-a,1],[1,a**2,1]])
assert (A*V - V*eigen).applyfunc(sp.factor) == sp.zeros(3)
assert sp.factor(V.det() - 2*(1-a**2)) == 0
inv = V.inv()
H = inv.T * inv
assert (H*A-A.T*H).applyfunc(sp.simplify)==sp.zeros(3)
assert (V.T*H*V-sp.eye(3)).applyfunc(sp.simplify)==sp.zeros(3)
# Rank bounds stay finite on |a|<=vmax<1; exact tilted point.
point = H.subs(a,sp.Rational(3,5))
minors = [sp.factor(point[:j,:j].det()) for j in (1,2,3)]
assert all(v>0 for v in minors)

# A p-th spatial and q-th temporal derivative in an equation of weight b
# has order p+q-(ell-1)+b on the corresponding normalized jet.
p,q,ell,b=sp.symbols("p q ell b",integer=True)
order=sp.expand(b+p-(ell-1-q))
assert order==sp.expand(p+q-ell+b+1)
print(json.dumps({"metric_normal_roots":["-1","-a","1"],
                  "vandermonde_determinant":"2*(1-a**2)",
                  "tilted_Sylvester_minors":[str(v) for v in minors],
                  "symmetrizer_commutator_zero":True,"diagonalized_metric_energy":"identity",
                  "jet_order":"p+q-ell+b+1"},
                 indent=2,sort_keys=True))
