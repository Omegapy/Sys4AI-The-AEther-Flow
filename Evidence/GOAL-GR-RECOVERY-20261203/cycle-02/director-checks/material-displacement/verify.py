"""Take the moving material-cell Hessian before eliminating the four curvature entries."""
import json
import sympy as sp

s, v = sp.symbols("s v", real=True)
k0, k1, k2, k3 = curvature = sp.symbols("k0 k1 k2 k3", positive=True)
A, B = sp.symbols("A B", real=True)  # z f'/f and z**2 f''/f at the base cell
D_over_f = 1 - 2*A
at_rest = {s:1, v:0, **dict.fromkeys(curvature,1)}
density_factor = sp.sqrt(k0/(k1*k2*k3))
jet = 1 + A*(k1-1) + B*(k1-1)**2/2
# The Schur coordinate is K11-K01**2/K00. K01 has already been varied.
potential = (-s*k0/(1-v**2) + D_over_f*(1-v**2)*k1/s + s*(k2+k3)
             + 2*density_factor*jet)
assert all(sp.simplify(sp.diff(potential,k).subs(at_rest))==0 for k in curvature)
variables = (s,v,*curvature)
H = sp.hessian(potential,variables).subs(at_rest)
C = H[2:,2:]
coupling = H[:2,2:]
effective = (H[:2,:2] - coupling*C.inv()*coupling.T).applyfunc(sp.factor)
assert effective[0,1] == effective[1,0] == 0
kinetic = -effective[1,1]
assert sp.simplify(kinetic - 4*(1-A)) == 0
speed = sp.factor(effective[0,0]/kinetic)
expected = (B*(1-3*A)-A**2*(1-A))/((1-A)*(2-2*A-A**2+3*B))
assert sp.factor(speed-expected)==0

P = sp.symbols("P", positive=True)
z = 2*(P**2-1)/(P**2+1)**2
f_inc = 4*P**3/(P**2+1)**2
def sample(eta, p_value):
    f = (1-eta)*f_inc + eta*(1+z)
    fp = sp.factor(sp.diff(f,P)/sp.diff(z,P))
    fpp = sp.factor(sp.diff(fp,P)/sp.diff(z,P))
    substitution = {A:sp.factor((z*fp/f).subs(P,p_value)),
                    B:sp.factor((z**2*fpp/f).subs(P,p_value))}
    bias4 = sp.factor((z**4*f/(f-2*z*fp)**3).subs(P,p_value))
    result = {"eta":str(eta),"P":str(p_value), "bias_fourth_power":str(bias4),
              "kinetic_in_units_of_x0_over_four":str(kinetic.subs(substitution)),
              "stationary_curvature_determinant":str(C.det().subs(substitution)),
              "squared_axial_speed":str(speed.subs(substitution))}
    assert bias4 > 0 and sp.Rational(result["stationary_curvature_determinant"]) != 0
    return result, bias4

cases = []
for eta, val, sign in [(sp.Rational(2,5),sp.Rational(17,16),-1),
                       (sp.Rational(3,7),sp.Rational(13,12),-1),
                       (sp.Integer(0),sp.Rational(13,12),0),
                       (sp.Integer(1),sp.Rational(13,12),-1),
                       (sp.Rational(1,8),sp.Rational(7,5),1)]:
    case, bias4 = sample(eta,val)
    assert (bias4 <= sp.Rational(1,8)**4) == (sign <= 0)
    assert sp.sign(sp.Rational(case["squared_axial_speed"])) == sign
    assert sp.Rational(case["kinetic_in_units_of_x0_over_four"]) > 0
    cases.append(case)
print(json.dumps({"method":"Material-coordinate curvature Hessian, with the dependent K01 varied and eliminated first.",
                  "curvature_determinant":str(sp.factor(C.det())),
                  "kinetic":str(sp.factor(kinetic)), "squared_speed":str(speed),
                  "samples":cases}, indent=2, sort_keys=True))
