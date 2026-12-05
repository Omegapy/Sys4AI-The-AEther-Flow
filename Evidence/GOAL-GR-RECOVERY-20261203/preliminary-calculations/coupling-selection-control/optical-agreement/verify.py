"""A covariant fourth-power excitation test at equal orthonormal parallel E and B."""
import json
import sympy as sp


def metric_hessian():
    flat = sp.diag(-1,1,1,1)
    field = sp.zeros(4)
    field[0,1] = field[2,3] = 1
    field[1,0] = field[3,2] = -1
    directions = []
    for i in range(4):
        for j in range(i,4):
            h = sp.zeros(4)
            h[i,j] = h[j,i] = 1
            directions.append(h)

    def quadratic(h):
        c = flat*h
        v1 = sp.trace(c)/2
        v2 = sp.trace(c)**2/8-sp.trace(c*c)/4
        first_inv = -flat*h*flat
        second_inv = flat*h*flat*h*flat
        n1 = -(v1*flat[0,0]+first_inv[0,0])
        n2 = -(v2*flat[0,0]+v1*first_inv[0,0]+second_inv[0,0])
        dust = n2/2-n1**2/8
        z0 = -sp.trace(flat*field*flat*field)
        z1 = -2*sp.trace(flat*field*h*field)
        z2 = -sp.trace(h*field*h*field)
        maxwell = (z2-v1*z1+(v1**2-v2)*z0)/4
        quartic = -(6*v1**2-3*v2)
        return sp.Matrix([dust,maxwell,quartic])

    blocks = [sp.zeros(10) for _ in range(3)]
    single = [quadratic(h) for h in directions]
    for i,left in enumerate(directions):
        for j in range(i,10):
            mixed = 2*single[i] if i==j else quadratic(left+directions[j])-single[i]-single[j]
            for k in range(3):
                blocks[k][i,j] = blocks[k][j,i] = mixed[k]
    return tuple(blocks)


def matrix_norm(matrix):
    return max(sum(abs(value) for value in matrix.row(i)) for i in range(matrix.rows))


def run():
    dust, maxwell, quartic = metric_hessian()
    inverse = dust.inv()
    strength = sp.Rational(1,8)
    upper = strength**2*matrix_norm(inverse*maxwell)+strength**8*matrix_norm(inverse*quartic)
    assert upper < 1
    current = dust + strength**2*maxwell + strength**8*quartic
    assert current.det() != 0
    x,y = sp.symbols("E B")
    correction = (x*y)**4
    d = correction.diff(x).subs({x:strength,y:strength})
    e_shift = (x*correction.diff(x) - correction).subs({x:strength,y:strength})
    assert d==4*strength**7 and e_shift==3*strength**8
    kinetic_margin = 1 - 12*strength**6
    assert kinetic_margin > 0
    return {"parallel_strength":str(strength),"units":"kappa=lambda=gamma=mu=J0=1 at the marked event",
            "zero_field_dust_hessian_determinant":str(dust.det()),
            "relative_matrix_norm_coefficients":[str(matrix_norm(inverse*maxwell)),str(matrix_norm(inverse*quartic))],
            "entire_segment_inverse_neumann_bound":str(upper),
            "marked_mixed_to_curvature_hessian_determinant":str(current.det()),
            "electric_displacement_shift":str(d),"energy_density_shift":str(e_shift),
            "squared_initial_expansion_rate_shift":str(e_shift/3),
            "convex_Hamiltonian_magnetic_Schur_margin":str(kinetic_margin)}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))
