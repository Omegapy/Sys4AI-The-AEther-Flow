"""Re-extremize the magnetic affine action for physical displacements (mpmath 1.3)."""
import json
import mpmath as mp

mp.mp.dps = 62
pairs = [(j, j) for j in range(4)] + [(j, k) for j in range(4) for k in range(j + 1, 4)]


def matrix(entries):
    value = mp.matrix(4)
    for (j, k), entry in zip(pairs, entries):
        value[j, k] = value[k, j] = entry
    return value


def matter_action(k, density, field2, mixing):
    # mu=lambda=1. The determinant and axial Schur complement are in affine coordinates.
    longitudinal = k[1, 1] - k[0, 1]**2 / k[0, 0]
    z = 2 * field2 * longitudinal / density**2
    t = (1 - mp.sqrt(1-4*z)) / 2
    fi = (1+t)**mp.mpf('1.5') * mp.sqrt(1-t)
    return -density**2 * k[0, 0] * ((1-mixing)*fi+mixing*(1+z)) / (4*mp.sqrt(mp.det(k)))


def point(mixing, ratio):
    x0 = mp.mpf('0.5')
    rho0 = mp.mpf(1)
    t = (ratio**2 - 1) / (ratio**2 + 1)
    z0 = t*(1-t)

    def dual(entries, n, field2):
        k = matrix(entries)
        pairing = (-k[0, 0] + k[1, 1] + k[2, 2] + k[3, 3])/2
        return pairing - matter_action(k, n, field2, mixing)

    def rest_equations(d, n, field2):
        return [mp.diff(lambda y: dual([*(d[:j]), y, *(d[j+1:])], n, field2), d[j])
                for j in range(4)]

    def fixed_preparation(a, b, c, d, field2):
        return (*rest_equations([a,b,c,d],rho0,field2),2*field2*b-z0)

    base = mp.findroot(fixed_preparation, (x0,x0,x0,x0,z0), tol=mp.mpf('1e-53'))
    start = tuple(base[j] for j in range(4))
    field2 = base[4]
    assert 0 < field2 <= mp.mpf(1)/8 and min(start)>0
    assert max(map(abs,fixed_preparation(*base))) < mp.mpf('1e-48')
    # Against all ten independent entries, including six shears held free at the saddle.
    zero = mp.mpf(0)
    ten = list(start) + [zero]*6
    grad = mp.matrix([mp.diff(lambda u: dual(ten[:j]+[u]+ten[j+1:],rho0,field2),ten[j]) for j in range(10)])
    hess = mp.matrix(10)
    for i in range(10):
        for j in range(i,10):
            orders = tuple(int(k==i)+int(k==j) for k in range(10))
            entry = mp.diff(lambda *u: dual(list(u),rho0,field2), tuple(ten), orders)
            hess[i,j] = hess[j,i] = entry
    spectrum = [e for e in mp.eigsy(hess,eigvals_only=True)]
    assert max(map(abs,grad)) < mp.mpf('1e-48') and min(map(abs,spectrum)) > mp.mpf('1e-3')
    cache = {}

    def reference_energy(stretch, speed):
        # Lagrangian x=X+xi. F23 is fixed by axial motion, including the longitudinal boost.
        n = mp.sqrt(1-speed**2)/(1+stretch)
        if n not in cache:
            d = mp.findroot(lambda *entries: rest_equations(list(entries),n,field2),start,tol=mp.mpf('1e-53'))
            if max(map(abs,rest_equations(list(d),n,field2))) > mp.mpf('1e-48'):
                raise ArithmeticError("Unsettled affine response")
            cache[n] = dual(list(d),n,field2)
        return (1+stretch)*cache[n]

    center = reference_energy(zero,zero)
    def coefficients(h):
        g = (reference_energy(h,zero)+reference_energy(-h,zero)-2*center)/h**2
        kinetic = -(reference_energy(zero,h)+reference_energy(zero,-h)-2*center)/h**2
        return kinetic,g
    def richardson(a,b):
        return [(4*y-x)/3 for x,y in zip(a,b)]
    h = mp.mpf('0.00012')
    first, second, third = (coefficients(h/m) for m in (1,2,4))
    low, high = richardson(first,second), richardson(second,third)
    repeat_error = max(abs(x-y) for x,y in zip(low,high))
    kinetic, gradient = high
    assert kinetic>0 and gradient<0 and repeat_error<mp.mpf('2e-15')

    def physical_bias(p):
        z = 2*(p**2-1)/(p**2+1)**2
        f = (1-mixing)*4*p**3/(p**2+1)**2+mixing*(1+z)
        D = f-2*z*((1-mixing)*p+mixing)
        return z*f**mp.mpf('.25')/D**mp.mpf('.75')
    def chemical_rate(p):
        z = 2*(p**2-1)/(p**2+1)**2
        f = (1-mixing)*4*p**3/(p**2+1)**2+mixing*(1+z)
        fp = (1-mixing)*p+mixing
        return (f-z*fp)/(f*(f-2*z*fp))**mp.mpf('.25')
    analytic_root = -(mp.diff(chemical_rate,ratio)/chemical_rate(ratio)) / (mp.diff(physical_bias,ratio)/physical_bias(ratio))
    numeric_root = gradient/kinetic
    assert abs(physical_bias(ratio)-field2) < mp.mpf('1e-48')
    assert abs(numeric_root-analytic_root) < mp.mpf('2e-15')
    return {k:mp.nstr(v,22) for k,v in {
        'mixing':mixing,'P':ratio,'proper_bias':field2,'kinetic':kinetic,'gradient':gradient,
        'displacement_squared_speed':numeric_root,'independent_rate_derivative_root':analytic_root,
        'absolute_root_difference':abs(numeric_root-analytic_root),'richardson_coefficient_difference':repeat_error,
        'smallest_abs_ten_dimensional_eigenvalue':min(map(abs,spectrum)),'max_stationarity_residual':max(map(abs,grad)),
    }.items()} | {'hessian_inertia':[sum(v>0 for v in spectrum),sum(v<0 for v in spectrum)],'density':1,'fixed':'material mass, physical magnetic flux and metric target'}


if __name__ == '__main__':
    print(json.dumps({'required_interior':point(mp.mpf(2)/5,mp.mpf(17)/16),
                      'additional_interior':point(mp.mpf(3)/7,mp.mpf(18)/17)},indent=2,sort_keys=True))
