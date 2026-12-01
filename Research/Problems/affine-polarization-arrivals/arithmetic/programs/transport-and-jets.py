"""Senior exact tests for transport at a repeated root and the finite receiver jet.

Run from the project root with the offline SymPy 1.14.0 environment. No candidate
implementation is imported. The initial history, actions and receiver are shared.
"""
import json
import sympy as sp

R = sp.Rational
g = sp.diag(-1, 1, 1, 1)
F = sp.zeros(4)
B, e, b, h = sp.symbols('B e b h', real=True)
F[1, 2], F[2, 1] = B, -B


def twoform(i, j, value):
    a = sp.zeros(4)
    a[i, j], a[j, i] = value, -value
    return a


def excitation(q, f):
    """First variation of sqrt(-det g) F^ab in the inertial frame."""
    inv = -g * q * g
    return (g * f * g + inv * F * g + g * F * inv
            + (g * q).trace() * g * F * g / 2)


def field_stress(f):
    """First variation of T_ab at fixed metric and fixed background F."""
    contraction = sum(F[i, j] * (g * f * g)[i, j]
                      for i in range(4) for j in range(4))
    return f * g * F.T + F * g * f.T - g * contraction / 2


def mixing():
    # +x front, ordinary electric vector along y. h_yy=-h_zz=h.
    q = sp.diag(0, 0, h, -h)
    f = twoform(2, 0, e) + twoform(1, 2, b)
    response = excitation(q, f)
    stress = field_stress(f)
    tt = (stress[2, 2] - stress[3, 3]) / 2
    assert (response[0, 2], response[1, 2], tt) == (e, b - B*h, B*b)
    # First-order state (h_t,h_x,e,b). Rows have form U_t + P U_x = C U.
    # Keep only the two cross-sector terms in C. Expansion and diagonal
    # transport terms do not contribute to these two projections.
    P = sp.diag(sp.Matrix([[0,-1],[-1,0]]), sp.Matrix([[0,1],[1,0]]))
    C = sp.zeros(4)
    C[0, 3] = 2*tt.diff(b)
    C[2, 1] = -response[1, 2].diff(h)
    right = sp.Matrix([[1, 0], [-1, 0], [0, 1], [0, 1]])
    left = right.T / 2
    assert P*right == right and left*P == left and left*right == sp.eye(2)
    transfer = left*C*right
    weight = sp.diag(1, 2)
    assert transfer == sp.Matrix([[0,B], [-B/2,0]])
    assert weight*transfer + transfer.T*weight == sp.zeros(2)
    assert transfer**2 == -B**2*sp.eye(2)/2
    # Axial +z fronts have transverse magnetic increments. Their TT sources
    # on the x,y screen vanish. Both independent axial tensor modes supply no
    # projected Maxwell current in this frame.
    zero = sp.zeros(4)
    for axial_field in (twoform(1,0,e)+twoform(3,1,e), twoform(2,0,e)+twoform(3,2,e)):
        source = field_stress(axial_field)
        assert source[1,1]-source[2,2] == 0 and source[1,2] == 0
    axial_plus = sp.diag(0,h,-h,0)
    axial_cross = sp.zeros(4)
    axial_cross[1,2] = axial_cross[2,1] = h
    for axial_metric in (axial_plus, axial_cross):
        q_response = excitation(axial_metric, zero)
        assert all(q_response[j,i] == 0 for j in (0,3) for i in (1,2))
    return {
        'ordinary_transverse': {'delta_H0y':str(response[0,2]), 'delta_Hxy':str(response[1,2]),
                                'field_TT_stress':str(tt), 'right_principal_eigenvalue':1,
                                'projected_off_diagonal':str(transfer), 'positive_transfer_weight':[1,2],
                                'projected_square_at_B_squared_one_half':'-I/4'},
        'axial': 'Both physical axial EM basis vectors have zero TT source on x,y; both axial TT basis vectors give zero projected current.',
        'scope':'Frozen off-diagonal transport coefficients on the ordinary +x front. Actual expansion and other lower-order terms enter full transport. The energy equality tested here applies to the isolated projected exchange.'
    }


def receiver():
    # x is the signed ordinary optical distance measured from the crossing.
    # Along each field D_x=a D_t. Initial comoving receiver distance is -x_e.
    a,H,J,u,s = sp.symbols('a H J u s', positive=True)
    theta = 2*H+J
    initial = {a:1, H:R(1,2), J:R(11,8), u:R(1,4), s:sp.sqrt(3)/2}
    dt = {a:a*H, H:1+u-theta*H, J:1-u-theta*J, u:-4*H*u, s:-theta*s}

    def dx(expr):
        return a*sum(sp.diff(expr,z)*rate for z,rate in dt.items())

    def at(expr):
        return sp.simplify(expr.subs(initial))

    chi_prime = a*s
    A = 1+4*u/(1-u**2)
    results = {}
    for law in (0,1):
        v = sp.Integer(1) if law == 0 else 1/sp.sqrt(A)
        v0,v1,v2 = at(v),at(dx(v)),at(dx(dx(v)))
        c1,c2,c3 = at(chi_prime),at(dx(chi_prime)),at(dx(dx(chi_prime)))
        d = 1/v0-1
        g2 = sp.simplify(v1*(1-d**2)/(2*v0))
        g3 = sp.simplify(-(v1*d*g2+v2*(d**3+1)/6)/v0)
        ell = sp.simplify((c1*g2+c2*(d**2+d)/2)/c1**2)
        n = sp.simplify((c1*g3+c2*d*g2+c3*(d**3-d)/6+ell*c1*c2)/c1**3)
        expected = (1+d)*((1-(1+d))*15/4+(2-(1+d))*R(544,465))/(2*sp.sqrt(3))
        if law == 1:
            assert sp.simplify(ell-expected)==0
        else:
            assert (d,ell,n) == (0,0,0)
        results[str(law)] = {'distance_velocity_jet':[str(ev) for ev in (v0,v1,v2)],
                             'scalar_jet':[str(ev) for ev in (c1,c2,c3)],
                             'delta_coefficients_exact':[str(ev) for ev in (d,ell,n)],
                             'delta_coefficients_approximate':[str(sp.N(ev,23)) for ev in (d,ell,n)]}
    umax=R(31,100)
    return {'variable':'signed ordinary comoving distance X, dX=dt/a',
            'couplings':results,
            'EM_energy_uniform_upper_relative_to_Euclidean':str(1+4*umax/(1-umax**2))}


if __name__ == '__main__':
    print(json.dumps({'sympy':sp.__version__,'transport':mixing(),'finite_jet':receiver()},indent=2,sort_keys=True))
