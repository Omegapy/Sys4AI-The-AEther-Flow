"""Exact check of the stationary affine response and physical polarization dimensions."""

import json

import sympy as sp


PAIRS_S = [(i, j) for i in range(4) for j in range(i, 4)]
PAIRS_F = [(i, j) for i in range(4) for j in range(i + 1, 4)]
ZERO = sp.zeros(4)
HALF = sp.Rational(1, 2)


def components(pairs, parity):
    matrices = []
    for i, j in pairs:
        matrix = sp.zeros(4)
        matrix[i, j] = 1
        matrix[j, i] = parity
        matrices.append(matrix)
    return matrices


def pfaffian(f):
    return f[0, 1]*f[2, 3] - f[0, 2]*f[1, 3] + f[0, 3]*f[1, 2]


def local_response(h, k, f, coupling):
    g = h.inv()
    volume = sp.sqrt(-h.det())
    area = sp.sqrt(-k.det())
    assert pfaffian(f) == 0 and volume > 0 and area > 0
    field = g * f
    scalar = (g*k).trace()/2 - 1 + (field*field).trace()/4
    directions = ([(m, ZERO, ZERO) for m in components(PAIRS_S, 1)]
                  + [(ZERO, m, ZERO) for m in components(PAIRS_S, 1)]
                  + [(ZERO, ZERO, m) for m in components(PAIRS_F, -1)])
    first = []
    for dh, dk, df in directions:
        dg = -g*dh*g
        da = dg*f + g*df
        dv = volume*(g*dh).trace()/2
        ds = (dg*k+g*dk).trace()/2 + (field*da).trace()/2
        first.append((dg, da, dv, ds))
    assert all(dv*scalar + volume*ds == 0 for _, _, dv, ds in first[:10])
    second = sp.zeros(len(directions))
    for i, (hi, ki, fi) in enumerate(directions):
        gi, ai, vi, si = first[i]
        for j in range(i, len(directions)):
            hj, kj, fj = directions[j]
            gj, aj, vj, sj = first[j]
            gij = -gi*hj*g - gj*hi*g
            aij = gij*f + gi*fj + gj*fi
            vij = vi*vj/volume - volume*(g*hi*g*hj).trace()/2
            sij = (gij*k + gi*kj + gj*ki).trace()/2 + (ai*aj + field*aij).trace()/2
            second[i, j] = second[j, i] = vij*scalar + vi*sj + vj*si + volume*sij
    hessian_h = second[:10, :10]
    cross = second[:10, 10:]
    reduced = second[10:, 10:] - cross.T*hessian_h.inv()*cross
    # On a simple background F, the source deformation changes only the F,F block.
    dq = sp.Matrix([pfaffian(f+df) - pfaffian(f) - pfaffian(df)
                    for df in components(PAIRS_F, -1)])
    optical_added = 2*coupling*dq*dq.T / area
    frozen_k = reduced[10:, 10:] + optical_added
    fixed_momentum = frozen_k - reduced[10:, :10]*reduced[:10, :10].inv()*reduced[:10, 10:]
    # This identity uses all ten independent K variations.
    assert fixed_momentum == second[20:, 20:] + optical_added
    assert hessian_h.rank() == reduced[:10, :10].rank() == 10
    return frozen_k, fixed_momentum


def potential_map(covector):
    columns = []
    for basis in sp.eye(4).columnspace():
        f = covector*basis.T - basis*covector.T
        columns.append(sp.Matrix([f[i, j] for i, j in PAIRS_F]))
    matrix = sp.Matrix.hstack(*columns)
    assert matrix.rank() == 3 and (matrix*covector).applyfunc(sp.expand) == sp.zeros(6, 1)
    return matrix


def potential_rank(response, covector):
    lift = potential_map(covector)
    principal = (lift.T*response*lift).applyfunc(sp.expand)
    assert (principal*covector).applyfunc(sp.expand) == sp.zeros(4, 1)
    return principal.rank()


def main():
    # This nonorthonormal chart realizes the specified B^2=1/2 using rational components.
    h = sp.diag(-1, 2, 1, HALF)
    k = sp.diag(-sp.Rational(3, 4), sp.Rational(5, 2), sp.Rational(5, 4), sp.Rational(3, 8))
    f = sp.zeros(4)
    f[1, 2], f[2, 1] = 1, -1
    ricci = k + sp.diag(sp.Rational(3, 4), 0, 0, 0)
    assert ricci.rank() == 3 and k.rank() == 4
    assert -(h.inv()*f*h.inv()*f).trace()/2 == HALF
    transform = sp.eye(4)
    transform[0, 1], transform[1, 0], transform[1, 2], transform[2, 3] = [sp.Rational(1, d) for d in (3, 4, 5, 6)]
    assert transform.det() == sp.Rational(11, 12)
    compound = sp.Matrix([[transform[i, a]*transform[j, b] - transform[i, b]*transform[j, a]
                           for i, j in PAIRS_F] for a, b in PAIRS_F])
    assert compound.det() == transform.det()**3
    points = {
        'oblique_metric': sp.Matrix([-sp.sqrt(5), 2, 1, 1]),
        'oblique_extra': sp.Matrix([-sp.sqrt(sp.Rational(107, 31)), 2, 1, 1]),
        'oblique_off_shell': sp.Matrix([-3, 2, 1, 1]),
        'transverse_metric': sp.Matrix([-1, 0, 1, 0]),
        'transverse_extra': sp.Matrix([-sp.sqrt(sp.Rational(15, 31)), 0, 1, 0]),
        'axial': sp.Matrix([-sp.sqrt(2), 0, 0, 1]),
        'static_spatial': sp.Matrix([0, 2, 1, 1]),
    }
    cases = []
    for coupling in (0, 1):
        raw, response = local_response(h, k, f, coupling)
        raw_t, response_t = local_response(*(transform.T * x * transform for x in (h, k, f)), coupling)
        for old, new in ((raw, raw_t), (response, response_t)):
            assert compound.T*new*compound == transform.det()*old
        counts = {}
        counts_frozen = {}
        for label, wave in points.items():
            rank = potential_rank(response, wave)
            assert rank == potential_rank(response_t, transform.T*wave)
            counts[label] = 3-rank  # four potentials minus one exact gauge direction
            counts_frozen[label] = 3-potential_rank(raw, wave)
        expected = ((2, 0, 0, 2, 0, 2, 0) if coupling == 0 else (1, 1, 0, 1, 1, 2, 0))
        assert tuple(counts.values()) == expected
        assert raw != response
        cases.append({'lambda':coupling, 'physical_polarization_counts':counts,
                      'counts_if_curvature_held_fixed':counts_frozen,
                      'fixed_K_and_fixed_momentum_difference_rank':(raw-response).rank()})
    print(json.dumps({'sympy':sp.__version__,'method':'26-variable second differential and successive exact Schur complements',
                      'tests':['full stationary metric variation','invertible ten-component curvature response',
                               'density covariance under a time-space coordinate shear',
                               'Gauss and gauge quotient at seven covectors in two charts'],
                      'cases':cases},ensure_ascii=False,sort_keys=True,indent=2))


if __name__ == '__main__':
    main()

