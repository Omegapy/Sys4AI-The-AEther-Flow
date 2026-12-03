"""Recover the selected incremental metric from affine curvature and clock current.

SymPy 1.14.0. The two exact source preparations are supplied by
magnetic-curvature-branches.py. No initial metric enters the recovery routine.
"""
import importlib.util
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import sympy as s

Q = s.Rational
PAIRS = list(combinations_with_replacement(range(4),2))
PLANES = list(combinations(range(4),2))


def compatible_space(operators):
    symmetric_basis = []
    for i,j in PAIRS:
        h = s.zeros(4)
        h[i,j] = h[j,i] = 1
        symmetric_basis.append(h)
    cols = []
    for h in symmetric_basis:
        column = []
        for R in operators.values():
            eq = h*R+R.T*h
            column.extend(eq[i,j] for i,j in PAIRS)
        cols.append(s.Matrix(column))
    kernel = s.Matrix.hstack(*cols).nullspace()
    return [sum((v[i]*h for i,h in enumerate(symmetric_basis)),s.zeros(4)) for v in kernel]


def recover(operators, K, J, particle_mass):
    basis = compatible_space(operators)
    if len(basis) != 1:
        raise ValueError("Curvature compatibility does not give one line of forms")
    h = basis[0]
    if h.det() == 0 or (J.T*h*J)[0] == 0:
        raise ValueError("The candidate form is degenerate or the current is null")
    if (J.T*h*J)[0] > 0:
        h = -h
    rest = s.Matrix.hstack(*(J.T*h).nullspace())
    spatial = rest.T*h*rest
    if any(spatial[:k,:k].det()<=0 for k in (1,2,3)):
        raise ValueError("The form has no Lorentz signature with this timelike current")
    trace_K = (h.inv()*K).trace()
    if trace_K <= 0 or particle_mass <= 0:
        raise ValueError("The positive material trace condition fails")
    scale = particle_mass**2 * (-(J.T*h*J)[0]) / (-h.det()*trace_K**2)
    return scale*h


def source_value(g,J,mass,magnetic_form,amplitude_squared):
    n2 = -(J.T*g*J)[0]
    density = mass * s.sqrt(n2/(-g.det()))
    dust_inverse = density*(g/2 + (g*J)*(g*J).T/n2)
    square = magnetic_form*g.inv()*magnetic_form.T
    maxwell = amplitude_squared*(square - g*(g.inv()*square).trace()/4)
    return dust_inverse+maxwell


def in_frame(operators,M):
    def old(p,q):
        if p==q:
            return s.zeros(4)
        return operators[p,q] if p<q else -operators[q,p]
    return {(c,d):M.inv()*sum((M[p,c]*M[q,d]*old(p,q)
                              for p in range(4) for q in range(4)),s.zeros(4))*M
            for c,d in PLANES}


def main():
    path = Path(__file__).with_name("magnetic-curvature-branches.py")
    spec = importlib.util.spec_from_file_location("magnetic_examples",path)
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    shear = s.Matrix([[1,Q(1,3),0,0],[Q(1,4),2,Q(1,5),0],[0,0,1,Q(1,6)],[0,0,0,1]])
    assert shear.det()==Q(23,12)
    K = s.diag(Q(4,3),Q(2,3),Q(4,3),Q(4,3))
    J = s.Matrix([1,0,0,0])
    form = s.zeros(4)
    form[2,3],form[3,2] = 1,-1
    results = {}
    for name,params in (("lower",(Q(1),Q(1),Q(1))),("upper",(Q(5,8),Q(5,4),Q(5,8)))):
        R,expected,_ = source.solution(*params)
        ops = {(c,d):s.Matrix(4,4,lambda i,j:R(i,j,c,d)) for c,d in PLANES}
        cases = {}
        for frame,M in (("original",s.eye(4)),("mixed_nonunit_determinant",shear)):
            transformed = in_frame(ops,M)
            current = abs(M.det())*M.inv()*J   # contravariant vector density, weight one
            curvature = M.T*K*M
            magnetic = M.T*form*M
            got = recover(transformed,curvature,current,Q(2))
            assert got == M.T*s.diag(*expected)*M
            assert source_value(got,current,2,magnetic,Q(2,3)) == curvature
            # Metric reconstruction alone does not establish the full source law.
            assert source_value(got,current,2,magnetic,0) != curvature
            cases[frame] = {"current":[str(x) for x in current],
                            "recovered_metric":[list(map(str,got.row(i))) for i in range(4)],
                            "fixed_field_source_residual":"zero","removed_field_source_residual":"nonzero"}
        results[name]=cases
    print(json.dumps(results,sort_keys=True,indent=2))


if __name__=="__main__":
    main()

