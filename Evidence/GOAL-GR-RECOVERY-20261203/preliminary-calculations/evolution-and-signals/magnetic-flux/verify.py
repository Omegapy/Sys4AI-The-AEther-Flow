"""Check the constrained Bianchi I development and the nonzero torus flux."""
import json
import sympy as sp


def check():
    h, j, rho, b = sp.symbols("h j rho B", real=True)
    theta = h + 2*j
    rates = {
        h: -theta*h + rho/2 - b**2/2,
        j: -theta*j + rho/2 + b**2/2,
        rho: -theta*rho,
        b: -2*j*b,
    }
    energy = rho + b**2/2
    constraint = 2*h*j + j**2 - energy
    derivative = sum(sp.diff(constraint,z)*rate for z,rate in rates.items())
    assert sp.expand(derivative + 2*theta*constraint) == 0
    initial = {h:1, j:1, rho:sp.Rational(95,32), b:sp.Rational(1,4)}
    assert constraint.subs(initial) == 0
    assert (b**2/rho).subs(initial) == sp.Rational(2,95) < sp.Rational(1,8)
    assert rates[h].subs(initial) == -sp.Rational(99,64)
    assert rates[j].subs(initial) == -sp.Rational(95,64)
    y, z = sp.symbols("y z", real=True)
    local_potential_z = y*initial[b]
    flux = sp.integrate(sp.diff(local_potential_z,y),(y,0,2*sp.pi),(z,0,2*sp.pi))
    assert flux == sp.pi**2
    return {"units":{"kappa":1,"lambda":1,"initial_expansion_rate":1},
            "proper_density":"95/32","weak_bias":"2/95",
            "Hamiltonian_residual_at_initial_slice":"0",
            "Hamiltonian_propagation":"dC/dt = -2 theta C",
            "initial_directional_expansion_derivatives":["-99/64","-95/64","-95/64"],
            "magnetic_flux_through_the_closed_yz_torus":str(flux),
            "area_units":"Spatial periods 2π and unit initial scale factors."}


if __name__ == "__main__":
    print(json.dumps(check(),indent=2))
