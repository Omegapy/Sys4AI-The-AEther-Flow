"""Check stress compatibility and the coincident-cone control at the magnetic event."""

import json
import sympy as s


g = s.diag(-1,1,1,1)
B = s.sqrt(2)/2
F = s.zeros(4)
F[1,2],F[2,1] = B,-B


def stress_derivative(f):
    raised = g*f*g
    coeff = sum(F[i,j]*raised[i,j] for i in range(4) for j in range(4))
    return s.simplify(f*g*F.T + F*g*f.T - g*coeff/2)


def ricci_wave(k,h):
    # Columns k are covectors; minus is i^2 from two spatial/temporal derivatives of the phase.
    C=[[[sum(g[a,d]*(k[b]*h[d,c]+k[c]*h[d,b]-k[d]*h[b,c]) for d in range(4))/2
         for c in range(4)] for b in range(4)] for a in range(4)]
    return s.Matrix(4,4,lambda i,j:s.simplify(sum(-k[c]*C[c][i][j]+k[j]*C[c][i][c] for c in range(4))))


A = s.Rational(31,15)
observations=[]
for constitutive in (s.Integer(1),A):
    dielectric=s.diag(1,1,constitutive)
    for px,pz in ((1,0),(0,1),(s.Rational(4,5),s.Rational(3,5)),(1,2)):
        n=s.Matrix([px,0,pz])
        for family,frequency_squared,polarization in [
                ('ordinary',n.dot(n),s.Matrix([0,1,0])),
                ('extraordinary',s.sympify(pz)**2+s.sympify(px)**2/constitutive,s.Matrix([constitutive*pz,0,-px]))]:
            w=s.sqrt(frequency_squared)
            assert (n.T*dielectric*polarization)[0]==0
            assert ((w**2*dielectric+n*n.T-n.dot(n)*s.eye(3))*polarization).applyfunc(s.simplify)==s.zeros(3,1)
            k=s.Matrix([-w,px,0,pz]); a=s.Matrix([0,*polarization])
            f=k*a.T-a*k.T
            stress=stress_derivative(f)
            assert (k.T*g*stress).applyfunc(s.simplify)==s.zeros(1,4)
            assert s.simplify((g*stress).trace())==0
            # The non-Maxwell part of the ordinary current lies in the kernel of this background two-form.
            J=(k.T*g*f*g).T
            assert (F*J).applyfunc(s.simplify)==s.zeros(4,1)
            k_sq=s.simplify((k.T*g*k)[0])
            if k_sq!=0:
                h=s.simplify(2*stress/k_sq)
                assert (k.T*g*h).applyfunc(s.simplify)==s.zeros(1,4)
                assert (ricci_wave(k,h)-stress).applyfunc(s.simplify)==s.zeros(4)
            observations.append((family,str(constitutive),str(px),str(pz),str(k_sq)))
k=s.Matrix([-1,1,0,0]);a=s.Matrix([0,0,1,0]);f=k*a.T-a*k.T
S=stress_derivative(f)
assert s.simplify(S[2,2]-S[3,3])==2*B and (k.T*g*k)[0]==0
time,x,k0=s.symbols('t x k', real=True, nonzero=True)
trial=time*s.sin(k0*(time-x))/(2*k0)
assert s.simplify(trial.diff(time,2)-trial.diff(x,2)-s.cos(k0*(time-x)))==0
print(json.dumps({'status':'passed','sympy':s.__version__,'amplitude_checks':observations,
    'ordinary_transverse_stress_difference':str(S[2,2]-S[3,3]),'ordinary_metric_norm':'0',
    'transverse_extraordinary_metric_norm':str(1-1/A),
    'resonant_control':'(d_t^2-d_x^2)[t sin(k(t-x))/(2k)] = cos(k(t-x))',
    'scope':'Event-level stress, non-null forced metric amplitude and resonant scalar-wave control. Full gauge-constrained transport and nonlinear well-posedness are separate questions.'},
    sort_keys=True,indent=2))
