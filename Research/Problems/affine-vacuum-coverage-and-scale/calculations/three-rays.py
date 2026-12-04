"""Independent bounded-ray test on symmetric connection jets at one marked event."""
import json
from fractions import Fraction as F


def main():
    H = [[F(weight) if i == j else F(0) for j, weight in enumerate((1, 4, 9, 16))]
         for i in range(4)]
    v = (F(1), F(1), F(0), F(0))
    chi = (F(4, 5), F(-1, 5), F(1, 3), F(0))
    kappa = F(7, 5)
    values = []
    momenta = []
    for c in [F(1, 2), F(3, 4), F(1)]:
        previous = None
        for t in [F(1, 11), F(1, 37), F(1, 71)]:
            # C^a_bc = delta^a_b f_c + delta^a_c f_b, with f(0)=0.
            def derivative(d, a, b, k):
                return -kappa*t*((a == b)*H[k][d] + (a == k)*H[b][d])/3
            ricci = [[sum(derivative(a, a, d, b) - derivative(d, a, a, b)
                          for a in range(4)) for d in range(4)] for b in range(4)]
            K = [[entry/kappa for entry in row] for row in ricci]
            assert K == [[t*entry for entry in row] for row in H]
            J = [t*c*x for x in v]
            D = 24*t*t
            W = sum(K[i][j]*J[i]*J[j] for i in range(4) for j in range(4))
            L0 = -W/D  # mu=2
            pi = [[-L0*((1/K[i][i] if i == j else 0)-2*J[i]*J[j]/W)
                   for j in range(4)] for i in range(4)]
            full_slope = (L0 + sum(x*y for x, y in zip(J, chi))) / t
            assert full_slope == -F(5, 24)*c*c + F(3, 5)*c
            if previous is not None:
                assert previous == pi
            previous = pi
        values.append(full_slope)
        momenta.append(pi)
    assert momenta[0] != momenta[1] and momenta[1] != momenta[2]
    second = values[2]-2*values[1]+values[0]
    assert second == -F(5, 192)
    print(json.dumps({"c": ["1/2", "3/4", "1"], "v_dot_chi": "3/5",
                      "seed_coefficient": "-5/24", "full_slopes": [str(x) for x in values],
                      "second_difference": str(second), "connection_curvature_components_per_sample": 16,
                      "actual_curvature_jet_realization": True, "samples_per_ray": 3,
                      "constant_but_distinct_momenta": True}, indent=2))


if __name__ == "__main__":
    main()
