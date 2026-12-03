"""Cycle-seven geometry candidate. Run with Python 3.10+; standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import isqrt
import json

DIGITS = 18
SCALE = 10**DIGITS
PAIRS = tuple(combinations_with_replacement(range(4), 2))

def rational(x):
    return x if isinstance(x, F) else F(x)

def down(x):
    return F(x * SCALE // 1, SCALE)

def up(x):
    return -down(-x)

@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    def __add__(self, other):
        b = interval(other)
        return Interval(down(self.lo + b.lo), up(self.hi + b.hi))

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -interval(other)

    def __rsub__(self, other):
        return interval(other) - self

    def __mul__(self, other):
        b = interval(other)
        products = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Interval(down(min(products)), up(max(products)))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = interval(other)
        assert b.lo > 0
        return self * Interval(down(1/b.hi), up(1/b.lo))

    def __rtruediv__(self, other):
        return interval(other) / self

    def root(self):
        assert self.lo >= 0
        def floor_root(a):
            return F(isqrt(a.numerator*SCALE**2//a.denominator), SCALE)
        return Interval(floor_root(self.lo), floor_root(self.hi) + F(1,SCALE))

    def show(self, decimals=10):
        scale = 10**decimals
        def show_integer(n):
            sign = "-" if n < 0 else ""
            n = abs(n)
            return f"{sign}{n//scale}.{n%scale:0{decimals}d}"
        return [show_integer(self.lo*scale//1), show_integer(-((-self.hi)*scale//1))]

def interval(x, y=None):
    if isinstance(x, Interval):
        return x
    return Interval(rational(x), rational(x if y is None else y))

def root_x(z):
    """G(x)=z^2 strictly increases for x>1. Bisection endpoints are exact."""
    def isolate(s):
        low, high = F(1), F(2)
        def g(x):
            return 2*x*(x*x-1)**2/(1+x*x)
        assert g(low) <= s*s <= g(high)
        for _ in range(76):
            m = (low+high)/2
            if g(m) < s*s:
                low = m
            else:
                high = m
        return low, high
    return Interval(down(isolate(z.lo)[0]), up(isolate(z.hi)[1]))

def coefficients(law, z):
    x = root_x(z) if law == "direct" else interval(1)
    X = x*x
    # r(x) and t(x) are monotone for x>=1. Endpoint evaluation avoids
    # artificial cancellation in the interval for the small detuning.
    def rate(a):
        return interval((a+1/a)/2).root()
    r = Interval(rate(x.lo).lo,rate(x.hi).hi)
    t = (X-1)/(X+1)
    h = 1/x
    gamma_over_h = 1-1/X
    speed = ((1+gamma_over_h*t)/(1+gamma_over_h*t+gamma_over_h)).root()
    csq = -((X-1)*(X-1))/(3*X*X+6*X-1)
    if law == "incremental":
        return x, interval(1), interval(1), interval(0), z/2, interval(1)
    return x, r, speed, csq, t, h

def mechanics(law, z, rho):
    _, r, _, _, t, _ = coefficients(law,z)
    # epsilon = w + p_perp, p_perp = -p_parallel, w = rho*r.
    pressure = rho*r*t/2
    return rho*r+pressure, pressure

def run_preparation(law, z0, *, phase_error=F(1,10**10),
                    scalar_error=F(2,10**11), distance_error=F(1,10**8)):
    # Units rho_0=mu=2, n=1, sigma_0=kappa=lambda=1, omega=8.
    # z0=B0^2 in these units; a and a_perp start at 1.
    end = F(1,10000)
    scale = interval(1,F(10003,10000))
    volume = scale*scale*scale
    rho = 2/volume
    z = z0*scale/(scale*scale)
    x, r, v, csq, t, _ = coefficients(law,z)
    x0, r0, v0, csq0, _, _ = coefficients(law,interval(z0))
    energy, pressure = mechanics(law,z,rho)
    e0,_ = mechanics(law,interval(z0),interval(2))
    initial_h = ((e0+F(1,2))/3).root()
    total_e = energy + (1/volume)*(1/volume)/2
    pressure_l = -pressure + (1/volume)*(1/volume)/2
    pressure_t = pressure + (1/volume)*(1/volume)/2
    h_box=interval(0,2)
    # Cauchy box closes via first exit: H in [0,2], a in [1,1.0003].
    for p_i in (pressure_l,pressure_t):
        derivative = -3*h_box*h_box + p_i + (total_e-pressure_l-2*pressure_t)/2
        h_enclosure = initial_h + interval(0,end)*derivative
        assert 0 < h_enclosure.lo and h_enclosure.hi < 2
    assert 1 + end*2*scale.hi < scale.hi
    assert z.hi < 1   # incremental fold z/2=1/2
    assert 1 <= x.lo <= x.hi < F(3,2) and t.hi < 1
    if law == "direct":
        assert csq.hi < 0 and v.hi < 1
    else:
        assert csq == interval(0) and v == interval(1)
    # The speed integral is strictly increasing. Distance calibration
    # covers both legs, which use the same comoving reflector.
    distance = interval(F(1,100000)-distance_error,F(1,100000)+distance_error)
    speed_along_coordinates = v/scale
    path_error = F(1,10**9)  # absolute two-leg error in emission rulers
    T = (2*distance + interval(-path_error,path_error))/speed_along_coordinates
    assert 0 < T.lo <= T.hi < end
    sigma=1/volume
    scalar = sigma*T
    phase = 8*r*T
    assert phase.lo > phase_error and scalar.lo > scalar_error
    # The time-weighted ratio lies between pointwise rates d(alpha)/d(phi).
    S = 8*r*volume
    relative_scalar = interval(scalar_error)/scalar.lo
    observed_S = ((S+interval(-phase_error,phase_error)/scalar.lo)/
                  (1+interval(-relative_scalar.hi,relative_scalar.hi)))
    assert observed_S.lo > 0
    return {"x0":x0,"r0":r0,"v0":v0,"csq0":csq0,"h0":initial_h,"z_during":z,
            "v_during":v,"T":T,"delta_scalar":scalar,"delta_phase":phase,"S":observed_S,
            "return_coordinate_speed":speed_along_coordinates}

def experiments(phase_error=F(1,10**10), scalar_error=F(2,10**11)):
    rows = {}
    for law in ["incremental","direct"]:
        small = run_preparation(law,F(1,8),phase_error=phase_error,scalar_error=scalar_error)
        large = run_preparation(law,F(1,2),phase_error=phase_error,scalar_error=scalar_error)
        lim = large["r0"]/small["r0"]
        obs = large["S"]/small["S"]
        rows[law] = {"B": {k:v.show(11) for k,v in small.items()},
                     "2B":{k:v.show(11) for k,v in large.items()},
                     "R_limit":lim.show(11),"R_observed":obs.show(11)}
    return rows

def eliminate(matrix):
    a = [[F(x) for x in row] for row in matrix]
    rank, determinant = 0, F(1)
    for j in range(len(a[0])):
        pivot = next((i for i in range(rank,len(a)) if a[i][j]),None)
        if pivot is None:
            continue
        if pivot != rank:
            a[pivot],a[rank] = a[rank],a[pivot]
            determinant *= -1
        val = a[rank][j]
        determinant *= val
        for i in range(rank+1,len(a)):
            m = a[i][j]/val
            for k in range(j,len(a[i])):
                a[i][k] -= m*a[rank][k]
        rank += 1
    return (determinant if rank==len(matrix) else F(0)),rank

def zeros(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]

def incremental_jacobian(b):
    # Differentiate g(Y) from its reflection formula and the inverse metric
    # in T, not the supplied eigenvalue/product. J=e0, mu=2, F23=1.
    eta = [-1,1,1,1]
    M = zeros(10)
    field = zeros(4)
    field[2][3],field[3][2] = 1,-1
    for col,(i,j) in enumerate(PAIRS):
        a = zeros(4)
        a[i][j]=a[j][i]=F(1)
        tr = sum(a[k][k] for k in range(4))
        dg = zeros(4)
        for m in range(4):
            for n in range(4):
                dg[m][n] = ((a[0][0]-tr)*eta[m]*(m==n)+a[m][n]
                            -2*((m==0)*a[0][n]+(n==0)*a[m][0]-(m==n==0)*a[0][0]))
        dinv = [[-eta[m]*eta[n]*dg[m][n] for n in range(4)] for m in range(4)]
        d_invariant = 2*(dinv[2][2]+dinv[3][3])
        for row,(m,n) in enumerate(PAIRS):
            dT = sum(field[m][k]*dinv[k][h]*field[n][h] for k in range(4) for h in range(4))
            dT -= dg[m][n]/2 + (m==n)*eta[m]*d_invariant/4
            M[row][col]=a[m][n]+2*b*dT
    return M

def direct_hessian(t):
    # Pair-coordinate Hessian of -L/r in K=S(I+A)S, at A=0.
    m=zeros(10)
    for i,(p,q) in enumerate(PAIRS):
        for j,(k,l) in enumerate(PAIRS):
            if p!=q or k!=l:
                if i==j: m[i][j]=1-t if (p,q)==(0,1) else 1+t
                continue
            n_p = (1+t)*(p==0)+t*(p==1)
            n_k = (1+t)*(k==0)+t*(k==1)
            m[i][j] = (t*({p,k}=={0,1})-(n_p+n_k)/2
                       +(1+t)*(F(1,4)+F(1,2)*(p==k)))
    return m

def polynomial_det():
    # Five nodes determine the degree <=4 diagonal Hessian determinant.
    idx=[i for i,(a,b) in enumerate(PAIRS) if a==b]
    result=[F(0)]*5
    for k in range(5):
        matrix=direct_hessian(F(k))
        value=eliminate([[matrix[i][j] for j in idx] for i in idx])[0]
        coeff=[F(1)]
        for j in range(5):
            if j==k: continue
            out=[F(0)]*(len(coeff)+1)
            for p,c in enumerate(coeff):
                out[p] -= j*c/(k-j)
                out[p+1] += c/(k-j)
            coeff=out
        result=[a+value*b for a,b in zip(result,coeff)]
    return result

def linear_controls():
    for i in range(11): # interpolation identity, each entry affine in b
        b=F(i,13)
        M=incremental_jacobian(b)
        assert eliminate(M)[0]==(1-2*b)*(1-b)**2*(1+b)**7
        assert M[PAIRS.index((1,2))][PAIRS.index((1,2))]==1-b
    rows={}
    for b in [F(1,16),F(1,4),F(1,2)]:
        matrix=incremental_jacobian(b)
        det,rank=eliminate(matrix)
        rows[str(b)]={"rank":rank,"det":str(det),"mixed12":str(matrix[PAIRS.index((1,2))][PAIRS.index((1,2))])}
    b=F(1,3)
    imgs=[]; metrics=[]
    for A in [(F(1),)*4,(F(4,5),F(2),F(4,5),F(4,5))]:
        aa,w,c,d=A
        imgs.append([aa*(1+b*w),w*(1-b*w),c*(1+b*w),d*(1+b*w)])
        factor=aa/(aa*w*c*d)
        metrics.append([-factor*aa,factor*w,factor*c,factor*d])
    assert imgs[0]==imgs[1] and metrics[0]!=metrics[1]
    poly=polynomial_det()
    return {"incremental":rows,"direct_diagonal_polynomial_constant_first":[str(q) for q in poly],
            "duplicate_source":[str(q) for q in imgs[0]],"metrics":[list(map(str,row)) for row in metrics]}

def optical_schur():
    # Independent finite rational parameter check using x=5/4; eliminate K03
    # then J3 using the directly expanded action. Scale E by B, K03 by y,
    # and the Hessian by r to avoid the square roots of its frame units.
    x=F(5,4); X=x*x
    t=(X-1)/(X+1)
    a=-1-t; b=-2; c=-2+4*t
    f=-2*t; g=-4*t; h=2*t
    rest=h-f*f/a
    eff=rest-(g-b*f/a)**2/(c-b*b/a)
    full=h/eff
    held=h/rest
    assert full==(2*X*X-X+1)/(3*X*X-X) and F(0)<held<full<1
    return {"x":str(x),"held_current_squared":str(held),"moving_current_squared":str(full)}

if __name__=="__main__":
    normal=experiments()
    intermediate=experiments(phase_error=F(1,10**7),scalar_error=F(2,10**8))
    relaxed=experiments(phase_error=F(2,10**7),scalar_error=F(6,10**8))
    assert F(normal["incremental"]["R_observed"][1]) < F(normal["direct"]["R_observed"][0])
    assert F(intermediate["incremental"]["R_observed"][1]) < F(intermediate["direct"]["R_observed"][0])
    assert F(relaxed["incremental"]["R_observed"][1]) > F(relaxed["direct"]["R_observed"][0])
    print(json.dumps({"primary":normal,"intermediate_readout":{law:row["R_observed"] for law,row in intermediate.items()},"looser_readout":{
        law:row["R_observed"] for law,row in relaxed.items()},
        "curvature":linear_controls(),"optical_schur":optical_schur()},indent=2))

