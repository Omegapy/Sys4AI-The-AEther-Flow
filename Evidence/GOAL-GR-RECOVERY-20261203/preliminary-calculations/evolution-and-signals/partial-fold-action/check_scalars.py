"""Differentiate the proper number density and Maxwell invariants along the null-fold kernel."""
import json
import sympy as s

r=s.sqrt(2)
b=1+r
g=s.diag(-1,1,1,1)
eye=s.eye(4)
e=s.Matrix([1,0,0,0])
H=s.Matrix([[3+2*r,0,0,-2-r],[0,1+r,0,0],[0,0,-1-r,0],[-2-r,0,0,1]])
t=s.symbols("t",real=True)
Z=eye+t*H
det=Z.det()
h=Z[0,0]
F=s.Matrix([[0,-1,0,0],[1,0,0,-1],[0,0,0,0],[0,1,0,0]])
number=det/h
assert s.expand(number.diff(t).subs(t,0))==1
dg=((h*Z-2*(Z*e)*(Z*e).T)/det).diff(t).subs(t,0).applyfunc(s.expand)
ray=s.Matrix([1,0,0,1]);ray_norm_change=s.expand((ray.T*dg*ray)[0])
assert ray_norm_change==2
inv_change=-g*dg*g
direct=b*(F*inv_change*F.T*g+F*g*F.T*inv_change).trace()
assert s.expand(direct)==-4*b
assert F.rank()==2 and (F*g*F.T*g).trace()==0
print(json.dumps({"proper_number_log_slope":"1","null_direction_metric_slope":"2",
                  "Maxwell_FabFab_slope":str(s.expand(direct)),"F_wedge_F_is_zero":True,
                  "kernel_metric_entries_00_03_33":[str(dg[0,0]),str(dg[0,3]),str(dg[3,3])]},
                 sort_keys=True,indent=2))
