"""Independent rational enclosure in inverse volume and proper-time mechanical readout."""
from fractions import Fraction as F
from itertools import product
from math import cos, exp, log, pi, sin
import json


def decimal_out(q, places, upper):
    numerator = q.numerator*10**places
    integer = -((-numerator)//q.denominator) if upper else numerator//q.denominator
    sign = "-" if integer<0 else ""
    whole, rem = divmod(abs(integer),10**places)
    return f"{sign}{whole}.{rem:0{places}d}"


def interval(lo, hi, places=10):
    return [decimal_out(lo,places,False),decimal_out(hi,places,True)]


def inverse_volume_certificate():
    # s=1/y. g(s)=(2/3) A(s) B(s) C(s) with A=s(1-s^2)^2,
    # B=1/(2+s), C=(1+s^2)^-3. On [1/8,1] derivative bounds of
    # orders 0,1,2 are (1,12,32), (1/2,1/4,1/4), and (1,6,54).
    # The product rule then bounds |g''| by 497/6 < 83.
    N = 16384
    width = F(7,8*N)
    scale = 10**20
    lower = 0
    for i in range(N):
        s = F(1,8)+(i+F(1,2))*width
        mass = width*F(2,3)*s*(1-s*s)**2/((2+s)*(1+s*s)**3)
        lower += (mass*scale).__floor__()
    # Every mass is less than one upward rounding unit from its floor.
    # Taylor's theorem for the symmetric midpoint gives M*length*h^2/24.
    error = 83*F(7,8)*width**2/24
    w0, w1 = F(lower,scale)-error,F(lower+N,scale)+error

    # log(17/3)=2 atanh(7/10); a geometric majorant encloses the tail.
    z = F(7,10)
    terms = 80
    time0 = F(2,3)*sum(z**(2*i+1)/(2*i+1) for i in range(terms))
    time1 = time0+F(2,3)*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    omega_t_cycles = F(513,4)
    d0, d1 = omega_t_cycles*w0/(2*time1),omega_t_cycles*w1/(2*time0)
    assert F(27538,10000)<d0<d1<F(27540,10000)
    kmin = F(511,256)
    sine_ceiling = (F(1,5)+1/kmin)/3
    assert sine_ceiling==F(597,2555) and sine_ceiling<F(1,4)
    assert 1-sine_ceiling**2>F(97,100)**2
    # sin(pi/12)^2=(2-sqrt(3))/4 > 1/16 since 3<(7/4)^2.
    # cos(pi/12)^2=(2+sqrt(3))/4 > (19/20)^2 since 3>(161/100)^2.
    assert 3<F(7,4)**2 and 3>F(161,100)**2
    width_cycles = F(1,24)
    phase_error = omega_t_cycles*F(28,27)/2500
    minima = []
    rows = {}
    for name,m,low,high in [('minimal',128,F(0),F(0)),('coupled_A',125,-d1,-d0),
                             ('coupled_B',131,d0,d1)]:
        bottom = F(3,20)+omega_t_cycles+low-phase_error
        top = F(7,20)+omega_t_cycles+high+phase_error
        clearance = min(bottom-m-width_cycles,m+1-width_cycles-top)
        assert clearance>F(1,20) and width_cycles<F(3,20)<F(7,20)<1-width_cycles
        minima.append(clearance)
        rows[name] = {'phase':interval(bottom,top),'count':m,
                      'stop_window_distance_lower':decimal_out(clearance,10,False)}
    return dict(variable='s=1/y', midpoint_cells=N, mass_floor_precision=str(F(1,scale)),
                midpoint_error_bound=str(error), travel_time=interval(time0,time1,13),
                W=interval(w0,w1,12), phase_displacement=interval(d0,d1,10),
                start_cycles=['3/20','7/20'], threshold_root_sine_ceiling=str(sine_ceiling),
                upward_root_derivative_lower='191/400',
                physical_upward_speed_lower=str(F(191,400)*F(26,27)),
                half_window_cycles=str(width_cycles),phase_error_bound=str(phase_error),
                rows=rows,minimum_clearance_lower=decimal_out(min(minima),10,False))


def rate(t, gamma):
    y = (3*exp(3*t)-1)/2
    x = 1/y**2
    return 1+gamma*x*(x-1)**2/(1+x)**3


def midpoint_step(state, h, c):
    # Implicit midpoint in the four physical, dimensionless coordinates.
    # Solve (I+(h/2)^2 S) x_mid = x_old+(h/2) p_old with the spring matrix S.
    q,Q,p,P = state
    a = h/2
    diag = 1+a*a*(1+c)
    off = -a*a*c
    denominator = (diag-off)*(diag+off)
    q0,Q0 = q+a*p, Q+a*P
    qm,Qm = (diag*q0-off*Q0)/denominator,(diag*Q0-off*q0)/denominator
    elastic = c*(qm-Qm)
    return (2*qm-q,2*Qm-Q,p-h*(qm+elastic),P-h*(Qm-elastic))


def energy(state,c):
    q,Q,p,P=state
    return (q*q+Q*Q+p*p+P*P+c*(q-Q)**2)/2


W1 = 1/(2-2**(1/3))
W0 = 1-2*W1


def composed_step(state,h,c):
    # For the constant spring matrix, the symmetric composition cancels the
    # O(h^3) term of the implicit midpoint propagator.
    for weight in (W1,W0,W1):
        state=midpoint_step(state,weight*h,c)
    return state


def run_clock(gamma,delta,alpha,mesh):
    t0 = log(17/3)/3
    omega = 2*pi*(513/4)/t0
    c = ((2+delta)**2-1)/2
    state = (0.,0.,1.,.5)
    for _ in range(512):
        state=composed_step(state,2*pi*alpha/512,c)
    marks=(-0.05,0.0,0.05,0.0137)
    counts=[0]*len(marks)
    pulled_ticks=naive_ticks=0
    old_shift = 2.0
    max_energy_drift = abs(energy(state,c)-5/8)
    start=0.0
    at=[]
    for end,n in [(t0*(1-1/2500),mesh),(t0,64),(t0*(1+1/2500),64)]:
        dt=(end-start)/n
        for i in range(n):
            t=start+i*dt
            step=omega*dt*(rate(t,gamma)+4*rate(t+dt/2,gamma)+rate(t+dt,gamma))/6
            next_state=composed_step(state,step,c)
            for j,mark in enumerate(marks):
                counts[j]+=state[1]<mark<=next_state[1]
            # Time-dependent canonical translation of Q with P unchanged.
            shift = 2+0.2*sin(omega*(start+(i+1)*dt))
            x_old, x_new = state[1]+old_shift, next_state[1]+shift
            pulled_ticks += x_old-old_shift < 0 <= x_new-shift
            naive_ticks += x_old < 0 <= x_new
            max_energy_drift=max(max_energy_drift,abs(energy(next_state,c)-5/8))
            state,old_shift=next_state,shift
        at.append(tuple(counts))
        start=end
    assert pulled_ticks==counts[1] and naive_ticks==0
    # Closed modal solution at the late stop. Composite Simpson in proper
    # time evaluates only the reference phase for this discretization check.
    n=2048
    dt=start/n
    integral=dt*(rate(0,gamma)+rate(start,gamma)+sum((4 if i%2 else 2)*
                rate(i*dt,gamma) for i in range(1,n)))/3
    th=2*pi*alpha+omega*integral
    k=2+delta
    sym,anti=.75*sin(th),sin(k*th)/(4*k)
    v,w=.75*cos(th),.25*cos(k*th)
    exact=(sym+anti,sym-anti,v+w,v-w)
    return at,state,max_energy_drift,max(abs(x-y) for x,y in zip(state,exact))


def sampled_clocks():
    rows=list(product([0,-0.5,0.5],[-1/256,1/256],[0.15,0.35]))
    rows.extend((gamma,d,a) for gamma in [0,-0.5,0.5]
                for d,a in [(0,0.25),(1/1031,0.219),(-1/977,0.312)])
    summary=[]
    for g,d,a in rows:
        coarse,sc,_,ce=run_clock(g,d,a,16384)
        fine,sf,dr,fe=run_clock(g,d,a,32768)
        expected={0:128,-0.5:125,0.5:131}[g]
        assert coarse==fine and all(x==expected for times in fine for x in times)
        assert dr<1e-9 and fe<0.0002 and fe<ce
        summary.append(dict(rate_coefficient=g,delta=d,alpha=a,count=expected,
                            max_fine_energy_change=dr,fine_modal_state_error=fe,
                            coarse_modal_state_error=ce,
                            coarse_fine_final_state_diff=max(abs(p-q) for p,q in zip(sc,sf))))
    return dict(method='proper-time Simpson quadrature and fourth-order symmetric composition of implicit midpoint on omega*q,omega*Q,p,P',
                preparation_steps=512,flight_meshes=[16384,32768],stop_settings=['early','ideal','late'],
                fixed_marks=[-0.05,0,0.05,0.0137],cases=summary,
                readings_per_mesh=12*len(rows),naive_translated_zero_counts=0,
                canonical_test='Physical zero-mark counts recovered after subtracting the time-dependent shift.',
                largest_fine_energy_drift=max(r['max_fine_energy_change'] for r in summary),
                largest_fine_modal_state_error=max(r['fine_modal_state_error'] for r in summary),
                mesh_discretization='Finite trajectory checks only. The independent interval proof covers missed events, detuning pairs and every continuous tolerance.')


if __name__ == '__main__':
    print(json.dumps({'certified':inverse_volume_certificate(),'sampled':sampled_clocks()},indent=2))
