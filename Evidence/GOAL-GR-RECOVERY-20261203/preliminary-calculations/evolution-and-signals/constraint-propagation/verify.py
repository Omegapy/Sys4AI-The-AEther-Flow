"""Check the Einstein residual divergence for all first jets in a Gaussian normal frame."""
import json
import sympy as sp


def normal_constraints():
    h, h_dot = sp.symbols("H H_dot")
    grad_h = sp.Matrix(sp.symbols("H_1:4"))
    momentum = sp.Matrix(sp.symbols("M_1:4"))
    m_dot = sp.Matrix(sp.symbols("Mdot_1:4"))
    div_m = sp.symbols("div_M")
    k11,k12,k13,k22,k23,k33 = sp.symbols("k11 k12 k13 k22 k23 k33")
    k = sp.Matrix([[k11,k12,k13],[k12,k22,k23],[k13,k23,k33]])
    tr_k = sp.trace(k)
    gamma = sp.MutableDenseNDimArray.zeros(4,4,4)
    for i in range(3):
        for j in range(3):
            gamma[0,i+1,j+1] = -k[i,j]
            gamma[i+1,0,j+1] = gamma[i+1,j+1,0] = -k[i,j]
    residual = sp.eye(4)*h/2
    for i in range(3):
        residual[i+1,0] = residual[0,i+1] = momentum[i]
    partial_spatial = m_dot + 2*k*momentum + grad_h/2
    partial = [h_dot/2 + div_m, *partial_spatial]
    divergence = []
    for n in range(4):
        conn = sum(gamma[a,a,b]*residual[b,n] + gamma[n,a,b]*residual[a,b]
                   for a in range(4) for b in range(4))
        divergence.append(sp.expand(partial[n] + conn))
    expected = [h_dot/2 + div_m-tr_k*h, *(m_dot-tr_k*momentum+grad_h/2)]
    assert all(sp.expand(a-b)==0 for a,b in zip(divergence, expected))
    h_evol = 2*tr_k*h-2*div_m
    m_evol = tr_k*momentum-grad_h/2
    m2 = momentum.dot(momentum)
    curvature_term = momentum.dot(k*momentum)
    energy_dot = 2*h*h_evol+8*momentum.dot(m_evol)+8*curvature_term-tr_k*(h**2+4*m2)
    energy_source = 3*tr_k*h**2+4*tr_k*m2+8*curvature_term
    flux_div = 4*(h*div_m+momentum.dot(grad_h))
    assert sp.expand(energy_dot+flux_div-energy_source)==0
    return {"dimension": 4, "independent_extrinsic_curvature_components": 6,
            "divergence_residuals":["0"]*4, "energy_balance_residual":"0",
            "Hamiltonian_equation":"d_t H = 2 tr(k) H - 2 div(M)",
            "momentum_equation":"d_t M_i = tr(k) M_i - D_i H/2"}


def gauss_constraint():
    x,y,z = sp.symbols("x y z")
    e = [sp.Function(name)(x,y,z) for name in ("a","b","c")]
    components = [e[2].diff(y)-e[1].diff(z), e[0].diff(z)-e[2].diff(x),
                  e[1].diff(x)-e[0].diff(y)]
    residual = sum(component.diff(axis) for component,axis in zip(components,(x,y,z)))
    assert sp.expand(residual)==0
    return {"exterior_derivative_squared":str(residual),
            "applies_to":["spatial F", "spatial lambda times Hodge dual F"]}


if __name__ == "__main__":
    print(json.dumps({"einstein":normal_constraints(),"maxwell":gauss_constraint()},indent=2))
