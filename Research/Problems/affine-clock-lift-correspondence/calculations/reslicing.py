"""Exact tangent-vector controls for a shifted oscillator initialization surface."""
from fractions import Fraction as Q
from itertools import product
import json


def check(q, p, dq, dp, df, w, mass, cosine, sine):
    assert cosine * cosine + sine * sine == 1 and w > 0 and mass > 0
    energy = (p * p + w * w * q * q) / 2
    # New clock zero occurs at old material time t = -f.
    dt = -df
    q_t = cosine * q + sine * p / w
    p_t = cosine * p - sine * w * q
    dq_t = cosine * dq + sine * dp / w + p_t * dt
    dp_t = cosine * dp - sine * w * dq - w * w * q_t * dt
    d_action = (p_t * dq_t + q_t * dp_t - p * dq - q * dp) / 2
    primitive_error = p_t * dq_t - p * dq - d_action - energy * dt
    residual_change = -(mass + energy) * df - (p_t * dq_t - p * dq)
    reslice_error = residual_change + mass * df + d_action
    assert primitive_error == reslice_error == 0
    return energy, p_t * dq_t - p * dq, residual_change


if __name__ == "__main__":
    values = [Q(-3, 2), Q(0), Q(5, 4)]
    phases = [(Q(1), Q(0)), (Q(-3, 5), Q(4, 5)), (Q(5, 13), Q(-12, 13))]
    results = []
    for point in product(values, repeat=5):
        for w in [Q(2, 3), Q(7, 5)]:
            for cosine, sine in phases:
                results.append(check(*point, w, Q(9, 7), cosine, sine))
    print(json.dumps({"exact_directional_controls": len(results),
                      "nonzero_energy_controls": sum(a != 0 for a, b, c in results),
                      "nonzero_primitive_shifts": sum(b != 0 for a, b, c in results),
                      "nonzero_material_residual_shifts": sum(c != 0 for a, b, c in results),
                      "errors_in_both_identities": 0}, sort_keys=True))
