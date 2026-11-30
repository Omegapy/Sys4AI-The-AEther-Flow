from fractions import Fraction as F

# A finite dictionary represents a Laurent polynomial in q=exp(x/L).
def multiply(p, r):
    terms = {}
    for i, a in p.items():
        for j, b in r.items():
            terms[i+j] = terms.get(i+j, 0) + a*b
    return {k: v for k, v in terms.items() if v}

def difference(p, r):
    return {k: p.get(k, 0)-r.get(k, 0) for k in set(p) | set(r) if p.get(k, 0) != r.get(k, 0)}

def derivative_times_L(p):
    return {k: k*v for k, v in p.items() if k}

C = {1: F(1, 2), -1: F(1, 2)}
S = {1: F(1, 2), -1: F(-1, 2)}
assert difference(multiply(C, C), multiply(S, S)) == {0: 1}
dC, dS = derivative_times_L(C), derivative_times_L(S)
assert dC == S and dS == C
assert difference(multiply(dS, dS), multiply(dC, dC)) == {0: 1}
print('C^2-S^2 = 1; L dC/dx = S; L dS/dx = C; L^2 (nabla V)^2 = 1')
