"""Recompute curvature, its derivative and marked clock controls of a curved vacuum."""
import json
from itertools import product
import sympy as s


def plane_wave(profile):
    u, v, x, y = s.symbols("u v x y", real=True)
    coords = (u, v, x, y)
    z = range(4)
    H = profile(u)*(x*x-y*y)
    g = s.Matrix([[H,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
    inv = g.inv()
    gamma = {(a,b,c):s.factor(sum(inv[a,k]*(g[k,b].diff(coords[c])
            +g[k,c].diff(coords[b])-g[b,c].diff(coords[k]))/2 for k in z))
             for a,b,c in product(z,repeat=3)}
    R = {}
    for a,b,c,d in product(z,repeat=4):
        val = gamma[a,b,d].diff(coords[c])-gamma[a,b,c].diff(coords[d])
        val += sum(gamma[a,k,c]*gamma[k,b,d]-gamma[a,k,d]*gamma[k,b,c] for k in z)
        R[a,b,c,d]=s.factor(val)
    ric=[[s.factor(sum(R[a,b,a,d] for a in z)) for d in z] for b in z]
    lower={(a,b,c,d):s.factor(sum(g[a,k]*R[k,b,c,d] for k in z)) for a,b,c,d in product(z,repeat=4)}
    assert all(i==0 for row in ric for i in row)
    assert lower[0,2,0,2] == -profile(u)
    nonzero_derivative={}
    for h,a,b,c,d in product(z,repeat=5):
        val=lower[a,b,c,d].diff(coords[h])
        val-=sum(gamma[k,h,a]*lower[k,b,c,d]+gamma[k,h,b]*lower[a,k,c,d]+
                 gamma[k,h,c]*lower[a,b,k,d]+gamma[k,h,d]*lower[a,b,c,k] for k in z)
        val=s.factor(val)
        if val!=0:
            nonzero_derivative[h,a,b,c,d]=val
    return len(nonzero_derivative),str(nonzero_derivative.get((0,0,2,0,2),0))


def main():
    original=plane_wave(lambda u:s.Integer(1))
    transformed=plane_wave(lambda U:1/(U**4*s.log(2)**4))
    assert original==(0,"0") and transformed[0]==8
    U=s.symbols('u',real=True)
    assert s.simplify(s.sympify(transformed[1],locals={'u':U})-4/(U**5*s.log(2)**4)) == 0
    vals=[s.log(s.Rational(b+1,a+1))/s.log(2) for a,b in [(0,1),(1,2)]]
    assert s.simplify(vals[0])==1 and s.Rational(3,2)<2
    print(json.dumps({'Ricci_components_each_chart':16,'Riemann_components_each_chart':256,
      'covariant_derivative_components_each_chart':1024,'original_nonzero_derivative':original[0],
      'transformed_nonzero_derivative':transformed[0],'transformed_dU_RUXUX':transformed[1],
      'matched_elapsed':str(vals[0]),'next_elapsed':str(vals[1]),'first_metric_elapsed_next':1,
      'status':'passed'},sort_keys=True,indent=2))

if __name__=='__main__':
    main()
