"""Check the full bordered Hessian for a density coordinate and a vanishing invariant."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import json
import sympy as s

with redirect_stdout(StringIO()):
    fold=runpy.run_path(str(Path(__file__).with_name("verify.py")))
M,H,r=fold["hessian"],fold["H"],fold["r"]
dn=s.Matrix([b.trace()-b[0,0] for b in fold["basis"]])
assert dn.dot(fold["coords"](H))==1

def bordered(covector):
    return M.row_join(-covector).col_join(covector.T.row_join(s.zeros(1)))

det=s.simplify(bordered(dn).det(method="domain-ge"))
assert det==fold["minor"] and det!=0
assert fold["F"].rank()==2 and bordered(s.zeros(10,1)).rank()==9
D,W,mu=s.symbols("D W mu", positive=True)
seed=mu**2*W/(4*D)
assert s.factor((2*seed/mu)/(seed**2/D)-8*D**2/(mu**3*W))==0
print(json.dumps({"kernel_density_derivative":1,"density_border_rank":11,
                  "density_border_determinant":str(det),"pseudoscalar_border_rank":9,
                  "physical_density_from_affine_seed":"8*det(Y)/(mu^3*Y(J,J))"},
                 sort_keys=True,indent=2))
