"""Independent finite-difference test of the unreduced variations on a tilted current."""
from decimal import Decimal as D, getcontext
import json

getcontext().prec = 66
I = range(4)


def ratio(p, q):
    return D(p) / D(q)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def matvec(a, b):
    return [dot(row, b) for row in a]


def transpose(a):
    return list(zip(*a))


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * v * det([r[:j] + r[j+1:] for r in a[1:]])
               for j, v in enumerate(a[0]))


def inverse(a):
    denominator = det(a)
    return [[(-1)**(i+j) * det([r[:i]+r[i+1:] for k, r in enumerate(a) if k!=j])
             / denominator for j in I] for i in I]


def metric(legs):
    sign = [-1, 1, 1, 1]
    return [[sum(sign[k]*legs[k][i]*legs[k][j] for k in I)
             for j in I] for i in I]


def reconstruct(K, J, mu):
    v = matvec(K, J)
    M = -dot(J, v)
    negdet = -det(K)
    lhs = mu**2 * M / negdet
    # Bracket the density using the squared monotone source equation.
    lo, hi = D(0), D(6)
    assert 0 < lhs < 36/D(6)**3
    for _ in range(224):
        rho = (lo + hi)/2
        if rho**2 < lhs*(3+rho/2)**3:
            lo = rho
        else:
            hi = rho
    rho = (lo+hi)/2
    S, T = 3+rho/2, 3-rho/2
    particle = (M/T).sqrt()
    h = [[(K[i][j]-rho*v[i]*v[j]/(M*T))/S for j in I] for i in I]
    stationary = negdet.sqrt()*T.sqrt()/(S*S.sqrt())
    return rho, particle, h, stationary


def f(x):
    return x*(x-1)**2/(1+x)**3


def run():
    legs = [[D(1),ratio(1,4),D(0),D(0)],[D(0),ratio(3,2),ratio(1,3),D(0)],
            [D(0),D(0),ratio(4,3),ratio(1,5)],[D(0),D(0),D(0),D(2)]]
    g = metric(legs)
    vol, mu = (-det(g)).sqrt(), D(2)
    assert abs(vol-4) < D('1e-63')
    u = matvec(inverse(legs),[ratio(5,4),ratio(3,4),D(0),D(0)])
    cov_u = matvec(g,u)
    assert abs(dot(cov_u,u)+1) < D('1e-64')
    rho, S = D(2), D(4)
    J = [rho*vol/mu*component for component in u]
    K = [[S*g[i][j]+rho*cov_u[i]*cov_u[j] for j in I] for i in I]
    grad = matvec(transpose(legs),[ratio(1,3),-ratio(1,5),ratio(1,7),ratio(1,9)])
    ricci = [[K[i][j]+grad[i]*grad[j] for j in I] for i in I]
    L = [ratio(2,5),-ratio(3,7),ratio(5,9),ratio(4,11)]
    inverse_g = inverse(g)
    base_rho, particle, h, _ = reconstruct(K,J,mu)
    recon_error = max(abs(h[i][j]-g[i][j]) for i in I for j in I)
    assert abs(base_rho-rho) < D('1e-63') and recon_error < D('1e-62')
    target_f = f(dot(u,grad)**2/ratio(3,2))
    assert ratio(1,100)<target_f<ratio(2,27)
    names = [f'R{i}{j}' for i in I for j in I if i<=j]
    names += [f'J{i}' for i in I]+[f'phi{i}' for i in I]+['EA','EB']
    gamma_values = [D(0),ratio(1,2)]

    def derivative(name, gamma, gap, step):
        # gap changes E_B-E_A at fixed mu. The gradient varies with fixed Ricci.
        def lag(epsilon):
            dR = [[ricci[i][j] + (epsilon if name==f'R{min(i,j)}{max(i,j)}' else 0)
                   for j in I] for i in I]
            dj = [J[i]+(epsilon if name==f'J{i}' else 0) for i in I]
            dphi = [grad[i]+(epsilon if name==f'phi{i}' else 0) for i in I]
            ea = ratio(5,8)-gap/2+(epsilon if name=='EA' else 0)
            eb = ratio(5,8)+gap/2+(epsilon if name=='EB' else 0)
            dk = [[dR[i][j]-dphi[i]*dphi[j] for j in I] for i in I]
            _, d, _, gstat = reconstruct(dk, dj, ratio(3,4)+ea+eb)
            x = (dot(dj,dphi)/d)**2/ratio(3,2)
            return gstat + dot(dj,L) - gamma*d*(eb-ea)*f(x)
        return (lag(step)-lag(-step))/(2*step)

    errors = {}
    for gamma in gamma_values:
        targets = {}
        for i in I:
            for j in range(i,4):
                targets[f'R{i}{j}'] = vol*inverse_g[i][j]/(2 if i==j else 1)
            targets[f'J{i}'] = mu*cov_u[i]+L[i]
            targets[f'phi{i}'] = -vol*dot(inverse_g[i],grad)
        targets['EA'] = -particle*(1-gamma*target_f)
        targets['EB'] = -particle*(1+gamma*target_f)
        by_step = {}
        for exponent in [10,16]:
            ev = {name:abs(derivative(name,gamma,D(0),D(10)**(-exponent))-targets[name])
                  for name in names}
            largest = max(ev.values())
            assert largest < D(10)**(-2*exponent+2)
            by_step[str(exponent)] = {'maximum_absolute_residual':str(largest),
                                      'worst_direction':max(ev,key=ev.get)}
        errors[str(gamma)] = by_step
    off = {}
    for name in ['R00','J0','phi0']:
        difference = derivative(name,gamma_values[1],ratio(1,4),D('1e-16')) - derivative(
            name,gamma_values[0],ratio(1,4),D('1e-16'))
        assert abs(difference)>D('1e-6')
        off[name] = str(difference)
    return dict(precision_digits=66, density_bisections=224, density=str(base_rho),volume=str(vol),
                tilted_coordinate_current=list(map(str,J)),metric_reconstruction_error=str(recon_error),
                f_at_fixture=str(target_f),directions=names,equal_energy_residuals=errors,
                unequal_energy_negative_control=dict(energy_difference='1/4', gamma_difference=off),
                scope='Pointwise finite differences with respect to Ricci, J, scalar covector, and independent internal-energy slots. The analytic variation proves the prepared-sector equations.')


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
