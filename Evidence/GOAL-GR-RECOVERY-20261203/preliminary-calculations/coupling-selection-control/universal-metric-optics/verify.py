"""Check the constrained transverse Hessian and an attained finite-tolerance bound."""
import json
import sympy as sp

E, B, phase = sp.symbols("E B c", real=True)
k, w = sp.symbols("k w", positive=True)
hxx, hxy, hyy = sp.symbols("hxx hxy hyy", real=True)
ax, ay, az = sp.symbols("ax ay az", real=True)
H = sp.Matrix([[hxx,hxy],[hxy,hyy]])
amp = sp.Matrix([ay,az])
de = sp.Matrix([phase*ax,phase*ay,phase*az])
db = sp.Matrix([0,-az,ay])
electric = sp.Matrix([0,0,E])
magnetic = sp.Matrix([0,0,B])
di = sp.Matrix([magnetic.dot(db)-electric.dot(de),
                electric.dot(db)+magnetic.dot(de)])
M = sp.Matrix([[B,-E],[E,B]])
assert sp.simplify(di - M*sp.diag(1,phase)*amp) == sp.zeros(2,1)
assert de.dot(db) == 0 and M.T*M == (B**2+E**2)*sp.eye(2)
# The first derivative l_X=-k and the theta-density l_Y has vanishing
# second plane-wave variation. ax represents the longitudinal electric mode.
second = -k*(db.dot(db)-de.dot(de)) + (di.T*H*di)[0]
assert sp.simplify(second.diff(ax) - 2*k*phase**2*ax) == 0
Q = M.T*H*M
pencil = sp.hessian(second.subs(ax,0),(ay,az))/2
d = sp.diag(1,phase)
reduced = (d.inv()*pencil*d.inv() - Q).applyfunc(sp.simplify)
assert (reduced - k*sp.diag(phase**2-1,1-1/phase**2)).applyfunc(sp.factor) == sp.zeros(2)
normal = Q+k*sp.diag(w-1,1-1/w)
assert normal.diff(w) == k*sp.diag(1,1/w**2)
assert sp.simplify((B**2+E**2)**2-4*((B**2-E**2)**2/4+(E*B)**2)) == 0

# Compare a local l=-X+Y**2/2 to Maxwell. Both backgrounds have positive
# longitudinal coefficient. The checks use only the physical 2x2 determinant.
laws = {k:1,hxx:0,hxy:0,hyy:1,B:sp.Rational(1,8)}
samples = []
for value in (sp.Rational(1,8),sp.Integer(0)):
    at = {**laws,E:value}
    roots = sorted(sp.solve(sp.factor(normal.subs(at).det()),w))
    assert roots[-1]==1 and 0<roots[0]<1
    delta = 1-roots[0]
    norm_Q = max(abs(i) for i in Q.subs(at).eigenvals())
    assert norm_Q == value**2+laws[B]**2
    assert norm_Q <= delta/(1-delta)
    samples.append({"E":str(value),"B":"1/8","squared_speeds":[str(i) for i in roots],
                    "operator_norm":str(norm_Q),"upper_bound":str(delta/(1-delta)),
                    "upper_bound_attained":norm_Q==delta/(1-delta)})
assert samples[0]["squared_speeds"]==["63/65","1"]
assert samples[1]["squared_speeds"]==["64/65","1"] and samples[1]["upper_bound_attained"]
print(json.dumps({"congruence":"Q + k*diag(w-1,1-1/w)",
                  "derivative":"k*diag(1,1/w**2)","samples":samples}, indent=2, sort_keys=True))
