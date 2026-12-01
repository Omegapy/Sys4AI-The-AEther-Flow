"""Linearized constitutive response in the paper's magnetic frame, using its sections 2–5."""
from fractions import Fraction as Q
import json

metric = (-1, 1, 1, 1)
u = Q(1, 4)
alpha = 1 + 4*u/(1-u*u)
pairs = [(1, 0), (2, 0), (3, 0), (2, 3), (3, 1), (1, 2)]
readout = [(0, 1), (0, 2), (0, 3), *pairs[3:]]

def zero():
    return [[Q(0) for j in range(4)] for i in range(4)]

field = zero()                           # F/B in the magnetic tetrad
field[1][2], field[2][1] = 1, -1

def response(pair):
    f = zero()
    i,j = pair
    f[i][j], f[j][i] = 1,-1
    contraction = sum(field[a][b]*metric[a]*metric[b]*f[a][b]
                      for a in range(4) for b in range(4))
    Y = zero()                           # -T_F(f)/B
    for a in range(4):
        for b in range(4):
            Y[a][b] = ((metric[a]*contraction/2 if a==b else 0)
                       -sum(metric[c]*(f[a][c]*field[b][c]+field[a][c]*f[b][c])
                            for c in range(4)))
    tr = (Y[1][1]+Y[2][2])/(1-u)
    X = zero()                           # δh/B at fixed K by the three J_h blocks
    for a in range(4):
        for b in range(4):
            if a in (1,2) and b in (1,2):
                X[a][b]=(Y[a][b]+(u*tr if a==b else 0))/(1+u)
            elif a in (0,3) and b in (0,3):
                X[a][b]=(Y[a][b]-(u*metric[a]*tr if a==b else 0))/(1-u)
            else:
                X[a][b]=Y[a][b]/(1-u)
    trace = sum(metric[a]*X[a][a] for a in range(4))
    out=[]
    for a,b in readout:
        d = metric[a]*metric[b]*f[a][b]
        d += 2*u*metric[a]*metric[b]*(trace*field[a][b]/2 -
              sum(X[a][c]*metric[c]*field[c][b]+field[a][c]*metric[c]*X[c][b]
                  for c in range(4)))
        if (a,b)==(0,3) and pair==(3,0):
            d+=alpha-1
        out.append(d)
    return out

matrix=list(map(list,zip(*(response(pair) for pair in pairs))))
A=(1+u)/(1-u)
expected=[A,A,alpha,A,A,A*A]
assert all(matrix[i][j]==(expected[i] if i==j else 0)
           for i in range(6) for j in range(6))
physical=[1,1,alpha,1,1,1]
assert sum(x!=y for x,y in zip(expected,physical))==5
print(json.dumps({'basis':'reviewer calculation at u = 1/4 from the printed stationary Jacobian, field derivative and excitation','axis_order':['Ex','Ey','Ez','Bx','By','Bz'],'factor_A':str(A),'fixed_curvature_matrix':[[str(x) for x in row] for row in matrix],'fixed_metric_diagonal':[str(x) for x in physical],'rank_difference':5,'oblique_transverse_squared_speed_coefficients':{'fixed_curvature':[str(A),str(A/alpha)],'physical':['1',str(1/alpha)]}},indent=2))
