import json
import sympy as sp

s, epsilon, b = sp.symbols('s epsilon b', real=True, positive=True)
x=epsilon*s**2
v=(s+epsilon**2*(4*s**3/3+s**5/5))/2
velocity=sp.Matrix([1,sp.diff(v,s),sp.diff(x,s),0])
metric=sp.Matrix([[x**2,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
assert sp.expand((velocity.T*metric*velocity)[0])==-1
original_x=sp.diff(x,s,2)-x
assert sp.expand(original_x-epsilon*(2-s**2))==0
sigma=b*(1+s)
inv=metric.inv(); grad=inv*sp.Matrix([b,0,0,0]); assert grad[0]==0
image_u= -sigma*(b*velocity[0]+grad[0]);assert sp.expand(image_u+b*sigma)==0
e=sp.Rational(1,64); far=[q.subs({epsilon:e,s:2}) for q in [x,v]]
assert far[0]<sp.Rational(1,8) and far[1]<2
lengths=[sp.integrate(1/(sp.log(2)*(1+s)),(s,k,k+1)) for k in [0,1]]
assert sp.simplify(sp.expand_log(lengths[0],force=True)-1)==0
assert sp.simplify(sp.expand_log(lengths[1]-sp.log(sp.Rational(3,2))/sp.log(2),force=True))==0
print(json.dumps({'source_squared_speed':-1,'source_x_acceleration':str(original_x),'target_u_acceleration':str(image_u),'epsilon':str(e),'maximum_x_and_v':[str(q) for q in far],'two_target_intervals':['1','log(3/2)/log(2)']},sort_keys=True,indent=2))

