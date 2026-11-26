"""Exact operational witnesses for the physical assessment, in units K = μ = ρ₀ = 1."""
from fractions import Fraction as Q
from itertools import product

axes = range(3)
unit = tuple(tuple(Q(i == j) for j in axes) for i in axes)
bulk_lame = Q(1, 3)
gap = Q(4, 3)


def matrix(entry):
    return tuple(tuple(entry(i, j) for j in axes) for i in axes)


def transpose(a):
    return matrix(lambda i, j: a[j][i])


def mul(a, b):
    return matrix(lambda i, j: sum(a[i][k] * b[k][j] for k in axes))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def mv(a, x):
    return tuple(dot(row, x) for row in a)


def outer(x, y):
    return matrix(lambda i, j: x[i] * y[j])


def pair(a, b):
    return sum(dot(x, y) for x, y in zip(a, b, strict=True))


def trace(a):
    return sum(a[i][i] for i in axes)


def symmetric(a):
    return matrix(lambda i, j: (a[i][j] + a[j][i]) / 2)


def cofactor(a):
    def entry(i, j):
        u, v = [r for r in axes if r != i]
        k, l = [c for c in axes if c != j]
        return (-1)**(i+j) * (a[u][k]*a[v][l] - a[u][l]*a[v][k])
    return matrix(entry)


def constitutive(f, law, zeta=0):
    cof = cofactor(f)
    volume = dot(f[0], cof[0])
    inv = matrix(lambda i, j: cof[j][i] / volume)
    c = mul(transpose(f), f)
    strain = matrix(lambda i, j: (c[i][j] - unit[i][j])/2)
    stress = matrix(lambda i, j: bulk_lame*trace(strain)*unit[i][j] + 2*strain[i][j])
    g1 = -1/volume + bulk_lame*(volume-1) + 4*zeta*(volume-1)**3
    g2 = 1/volume**2 + bulk_lame + 12*zeta*(volume-1)**2
    if law == 'old':
        nominal = mul(f, stress)
    elif law == 'additive':
        nominal = matrix(lambda i, j: f[i][j] + g1*cof[i][j])
    else:
        raise ValueError(law)

    def hessian(h, k, *, adjusted=False):
        x, y = mul(inv, h), mul(inv, k)
        jh, jk = volume*trace(x), volume*trace(y)
        jhk = volume*(trace(x)*trace(y)-trace(mul(x, y)))
        if law == 'old':
            eh = symmetric(mul(transpose(f), h))
            ek = symmetric(mul(transpose(f), k))
            val = (pair(stress, symmetric(mul(transpose(h), k)))
                   + bulk_lame*trace(eh)*trace(ek) + 2*pair(eh, ek))
        else:
            val = pair(h, k) + g2*jh*jk + g1*jhk
        return val + jhk if adjusted else val

    def acoustic(xi):
        increments = [outer(e, xi) for e in unit]
        return matrix(lambda i, j: hessian(increments[i], increments[j]))

    return volume, nominal, hessian, acoustic


def deformation(stretch=Q(1), shear=Q(0)):
    return matrix(lambda i, j: (stretch if (i, j)==(0, 0) else
                                shear if (i, j)==(0, 1) else unit[i][j]))


def main():
    basis = [outer(u, v) for u, v in product(unit, repeat=2)]
    _, zero_stress, at_rest, acoustic_rest = constitutive(unit, 'old')
    _, zero_add, at_rest_add, _ = constitutive(unit, 'additive')
    assert all(x == 0 for row in zero_stress + zero_add for x in row)
    assert all(at_rest(h, k) == at_rest_add(h, k) for h, k in product(basis, repeat=2))
    assert acoustic_rest(unit[1]) == matrix(
        lambda i, j: unit[i][j] + gap*unit[1][i]*unit[1][j])
    magnitude = Q(1, 100)
    backgrounds = [unit, deformation(1-magnitude), deformation(1+magnitude),
                   deformation(shear=magnitude)]
    distance2 = []
    for f, (law, zeta) in product(backgrounds, [('old', 0), ('additive', 0), ('additive', 1)]):
        vol, _, hess, _ = constitutive(f, law, zeta)
        assert vol > 0
        norm_squared = sum((hess(h, k, adjusted=True)-at_rest(h, k, adjusted=True))**2
                           for h, k in product(basis, repeat=2))
        assert norm_squared < Q(1, 9)
        assert 1/vol**2 + bulk_lame > 0
        distance2.append(norm_squared)

    for stretch in (1-magnitude, 1+magnitude):
        f = deformation(stretch)
        _, add_stress, _, qa = constitutive(f, 'additive')
        _, old_stress, _, qo = constitutive(f, 'old')
        _, _, _, qz = constitutive(f, 'additive', 1)
        assert old_stress[1][1] == (stretch**2 - 1)/6
        assert add_stress[1][1] == stretch*(stretch-1)/3
        assert add_stress[1][1] != old_stress[1][1]
        add, old, vol_change = qa(unit[1]), qo(unit[1]), qz(unit[1])
        assert all(a[i][j]==0 for a in (add,old,vol_change) for i,j in product(axes,repeat=2) if i!=j)
        for eta in (Q(0), Q(1, 1000), Q(1)):
            d = (1-eta)*(add[0][0]-add[2][2]) + eta*(old[0][0]-old[2][2])
            assert d == eta*(stretch**2-1)
        assert vol_change[0][0]==add[0][0] and vol_change[2][2]==add[2][2]
        assert vol_change[1][1]-add[1][1] == 12*stretch**2*(stretch-1)**2

    f = deformation(shear=magnitude)
    n = (Q(3,5),Q(4,5),Q(0))
    e = (-n[1],n[0],Q(0))
    xi = mv(transpose(f), n)
    vol, _, _, qa = constitutive(f, 'additive')
    a = qa(xi)
    q = dot(xi,xi)
    pt = matrix(lambda i, j: unit[i][j]-n[i]*n[j])
    assert mul(a,pt) == matrix(lambda i,j: q*pt[i][j])
    assert sum(pt[i][i] for i in axes)==2
    assert vol==1 and q == 1 + Q(24,25)*magnitude + Q(9,25)*magnitude**2
    bn = mv(mul(f,transpose(f)),n)
    assert dot(e,bn)==-(7*magnitude+12*magnitude**2)/25
    cof = cofactor(f)
    assert tuple(pair(cof,outer(p,xi)) for p in (e,unit[2],n))==(0,0,1)
    assert mv(a,n)==tuple((q+gap)*v for v in n)
    print('81 resting Hessian entries, 12 full-Hessian neighbourhood checks, two axial loads,')
    print('six mixture settings, two volume controls and an oblique rank-two projector passed.')
    print('largest squared Hessian-change Frobenius norm =', max(distance2), '< 1/9')
    print('oblique shear squared normal speed =', q)
    print('oblique tangent component of Bn =',dot(e,bn))
    print('volume-control longitudinal squared-speed increment at stretch 101/100 =',
          12*Q(101,100)**2*magnitude**2)


if __name__ == '__main__':
    main()
