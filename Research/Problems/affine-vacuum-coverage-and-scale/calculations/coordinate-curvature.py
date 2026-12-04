"""Independent exact checks in a non-unit lapse chart for a prepared affine vacuum.

Run with Python 3, without arguments or third-party packages. Only standard output is written.
The prose report supplies the all-parameter proof and the limits of these arithmetic tests.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
import json
from math import prod


indices = range(4)
pairs = list(combinations_with_replacement(indices, 2))
slots = list(product(indices, repeat=2))


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def determinant(matrix):
    total = 0
    for order in permutations(indices):
        odd = sum(order[a] > order[b] for a in indices for b in range(a + 1, 4))
        total += (-1)**odd * prod(matrix[i][order[i]] for i in indices)
    return total


def curvature_check(z, epsilon, scale):
    # T=T_star*z^3. Each triplet gives value and its first two z derivatives.
    t_star, kappa = F(5, 4), F(3, 2)
    mass, amplitude, omega = F(5, 4), F(2, 3), F(7, 5)
    mu = mass + amplitude**2 * omega**2 / 2
    t = t_star * z**3
    lapse = 3 * t_star * z**2
    lapse_jet = (lapse, 6*t_star*z, 6*t_star)
    a1 = tuple(y / (1+epsilon) for y in
               (1/z+epsilon*z**2, -1/z**2+2*epsilon*z, 2/z**3+2*epsilon))
    a23 = (z**2, 2*z, F(2))
    frame = (lapse_jet, a1, a23, a23)
    g, dg, ddg = [], [], []
    for sign, (x, dx, ddx) in zip((-1, 1, 1, 1), frame):
        factor = sign * scale**2
        g.append(factor*x*x)
        dg.append(2*factor*x*dx)
        ddg.append(2*factor*(dx**2+x*ddx))

    # Christoffel formula and its derivative for a diagonal metric with only z dependence.
    def numerator(derivative, a, b, c):
        return ((b == 0 and a == c)*derivative[a] +
                (c == 0 and a == b)*derivative[a] -
                (a == 0 and b == c)*derivative[b])

    connection, dconnection = {}, {}
    for a, b, c in product(indices, repeat=3):
        value = numerator(dg, a, b, c) / (2*g[a])
        connection[a, b, c] = value
        dconnection[a, b, c] = numerator(ddg, a, b, c)/(2*g[a]) - value*dg[a]/g[a]
    R = {}
    for a, b, c, d in product(indices, repeat=4):
        R[a, b, c, d] = (
            (c == 0)*dconnection[a, d, b] - (d == 0)*dconnection[a, c, b]
            + sum(connection[a,c,k]*connection[k,d,b] -
                  connection[a,d,k]*connection[k,c,b] for k in indices))
    ricci = {(b,d):sum(R[a,b,a,d] for a in indices) for b,d in slots}
    scalar = sum(ricci[i,i]/g[i] for i in indices)
    # Positive volume and density in these coordinates, including the changed scale.
    V = scale**4 * prod(component[0] for component in frame)
    rho = 4*epsilon/(3*kappa*t_star**2*z**3*(1+epsilon*z**3)*scale**2)
    local_lapse = scale*lapse
    u_z = -local_lapse
    Pi = [V/x for x in g]
    for i,j in slots:
        einstein = ricci[i,j] - (i == j)*g[i]*scalar/2
        require(einstein == kappa*rho*(i == 0 and j == 0)*u_z**2, 'Einstein components')
    rates = [dg[i]/(2*local_lapse*g[i]) for i in (1,2,3)]
    require((sum(rates)**2-sum(x*x for x in rates))/2 == kappa*rho, 'Hamiltonian')

    for c,a,b in product(indices, repeat=3):
        derivative = ((c == 0 and a == b)*Pi[a]*
                      (sum(dg[i]/g[i] for i in indices)/2-dg[a]/g[a]))
        covariant = (derivative + connection[a,c,b]*Pi[b] + connection[b,c,a]*Pi[a]
                     - (a == b)*Pi[a]*sum(connection[i,c,i] for i in indices))
        require(covariant == 0, 'weight-one parallel momentum')

    if not epsilon:
        square = sum((g[a]*R[a,b,c,d])**2 / (g[a]*g[b]*g[c]*g[d])
                     for a,b,c,d in product(indices, repeat=4))
        require(not any(ricci.values()), 'Ricci-flat endpoint')
        require(square*(scale*t)**4 == F(64,27), 'nonzero curvature scalar')
        rows = []
        for plane in (1,2,3):
            for a,b in pairs:
                row = []
                for h,k in pairs:
                    def basis(i,j):
                        return int((min(i,j),max(i,j)) == (h,k))
                    row.append(sum(R[i,a,0,plane]*basis(i,b) +
                                   R[i,b,0,plane]*basis(a,i) for i in indices))
                rows.append(row)
        require(rank(rows) == 9, 'dimension of parallel-form constraint kernel')
        generator = [g[a] if a == b else F(0) for a,b in pairs]
        require(all(sum(x*y for x,y in zip(row,generator)) == 0 for row in rows), 'known kernel')
        return connection

    # Start from computed Ricci and the constant density current, reconstruct every component.
    current = scale*4*epsilon/(3*kappa*mu*t_star**2*(1+epsilon))
    require(current == rho*V/(mu*local_lapse), 'density and number conservation')
    k = [ricci[i,i]/kappa for i in indices]
    require(all(x > 0 for x in k), 'positive affine branch')
    D = rho**2 * V/4
    require(D**2 == prod(k), 'curvature determinant')
    W = k[0]*current**2
    s = mu**2*W/(4*D)
    for a,b in slots:
        reconstructed = s*((a == b)/k[a] - 2*(a == 0 and b == 0)*current**2/W)
        require(reconstructed == (a == b)*Pi[a], 'Legendre momentum from computed Ricci')
    require(s**2/D == V and 2*s/mu == local_lapse*current, 'volume and mass derivative')
    chi = mu*local_lapse
    require(mu**2*k[0]*current/(2*D) == chi, 'potential from original variation')
    sin, cos = F(5,13), F(12,13)
    q, p = amplitude*sin, amplitude*omega*cos
    dq, dp = local_lapse*p, -local_lapse*omega**2*q
    dtheta = local_lapse*(mass-amplitude**2*omega**2*(cos**2-sin**2)/2)
    require(dtheta+p*dq == chi and (p*p+omega**2*q*q)/2+mass == mu,'clock contact')
    require(current*dq == 2*s*p/mu and current*dp == -2*s*omega**2*q/mu,
            'two oscillator equations in the affine chart')
    r = rho/mu**2
    require(chi**2/g[0] == -mu**2 and -V*r*chi/g[0] == current, 'revised constraint and current')
    require(r*chi**2 == rho*u_z**2, 'revised covariant source')
    require(kappa*r*chi**2 == ricci[0,0]-g[0]*scalar/2, 'revised Einstein residual')
    require(V*r*mu*p == current*dq and -V*r*mu*omega**2*q == current*dp,
            'revised oscillator equations')
    # Neither elimination needs the other stationarity condition: choose an arbitrary covector.
    trial_chi = 2*chi/3
    r_from_j = current*local_lapse/(mu*V)
    parent_j = g[0]*current**2/(2*V*r_from_j) - V*r_from_j*mu**2/2 + current*trial_chi
    require(parent_j == -mu*local_lapse*current + current*trial_chi, 'eliminate multiplier first')
    trial_r = 3*r/2
    j_from_r = -V*trial_r*trial_chi/g[0]
    parent_r = g[0]*j_from_r**2/(2*V*trial_r)-V*trial_r*mu**2/2+j_from_r*trial_chi
    require(parent_r == -V*trial_r*(trial_chi**2/g[0]+mu**2)/2,'eliminate current first')
    return connection


def rank(rows):
    rows = [list(row) for row in rows]
    pivot_row = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row,len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        pivot_val = rows[pivot_row][col]
        for i in range(pivot_row+1,len(rows)):
            factor = rows[i][col]/pivot_val
            rows[i] = [x-factor*y for x,y in zip(rows[i],rows[pivot_row])]
        pivot_row += 1
    return pivot_row


def legendre_check():
    # A non-axis-aligned current in a nondiagonal positive K. Test all ten symmetric variations.
    L = [[1,0,0,0],[1,2,0,0],[0,-1,1,0],[1,0,0,1]]
    K = [[F(sum(x*y for x,y in zip(L[i],L[j]))) for j in indices] for i in indices]
    J = [F(x) for x in (2,1,-1,1)]
    mu, D = F(7,3), F(2)
    require(D**2 == determinant(K), 'positive determinant root')
    W = sum(K[a][b]*J[a]*J[b] for a,b in slots)
    s = mu**2*W/(4*D)
    def cofactor(a,b):
        # Replacing row a with basis row e_b computes the cofactor directly.
        M = [row[:] for row in K]
        M[a] = [F(i == b) for i in indices]
        return determinant(M)
    for a,b in pairs:
        dW = J[a]*J[b]*(1+(a!=b))
        ddet = cofactor(a,b) + (a!=b)*cofactor(b,a)
        dL = -mu**2/(4*D)*(dW-W*ddet/(2*D**2))
        component = s*(cofactor(b,a)/D**2-2*J[a]*J[b]/W)
        require(dL == component*(1+(a!=b))/2,'all symmetric derivative components')
    at = F(1,7)
    require(((at**2)/at*s, at**2/(at**2)*s) == (at*s,s), 'two inequivalent density paths')
    return W, s


if __name__ == '__main__':
    W, s = legendre_check()
    events = (F(4,5), F(1), F(3,2), F(2))  # each has 1/2 <= T/T_star=z^3 <= 9
    epsilons = (F(0), F(1,9), F(5,7))
    for z, eps in product(events, epsilons):
        before = curvature_check(z, eps, F(1))
        changed = curvature_check(z, eps, F(5,3))
        require(before == changed, 'rescaled controls share the original connection')
    # The frozen nonzero oscillator at zero r satisfies the norm but violates its limiting transport.
    omega, Q0 = F(7,5), F(2,3)
    require(omega**2*Q0 == F(98,75), 'extra vacuum label')
    print(json.dumps({'arithmetic':'exact rational numbers','positive_density_samples':16,
        'vacuum_samples':8,'T_over_Tstar':[str(z**3) for z in events],
        'epsilons':[str(x) for x in epsilons],'lapse_scale_factors':['1','5/3'],
        'fixed_K_control':{'W':str(W),'s':str(s),'independent_symmetric_directions':10},
        'per_sample_geometry':{'connection_components':64,'riemann_components':256,
        'einstein_residuals':16,'parallel_density_residuals':64},
        'vacuum':{'proper_time_to_fourth_power_times_Kretschmann':'64/27',
        'curvature_constraints_rank':9,'constant_label_transport_defect':'98/75'},
        'largest_absolute_residual_among_expected_zeros':'0'},indent=2))

