"""Exact controls for the preliminary magnetic-clock synthesis (Python standard library)."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
import json


def rank(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    pivot = 0
    for col in range(len(a[0])):
        at = next((i for i in range(pivot, len(a)) if a[i][col]), None)
        if at is None:
            continue
        a[pivot], a[at] = a[at], a[pivot]
        denominator = a[pivot][col]
        a[pivot] = [x / denominator for x in a[pivot]]
        for i in range(pivot + 1, len(a)):
            coefficient = a[i][col]
            if coefficient:
                a[i] = [x - coefficient * y for x, y in zip(a[i], a[pivot])]
        pivot += 1
    return pivot


def compatible(dimension, diagonal_sectionals):
    """Independent diagonal algebraic curvatures, R_ijij fixed for each i<j."""
    signature = [-1] + [1] * (dimension - 1)
    components = list(combinations_with_replacement(range(dimension), 2))
    index = {pair: j for j, pair in enumerate(components)}
    ricci = [0] * dimension
    equations = []
    for (i, j), k in diagonal_sectionals.items():
        ricci[i] += signature[j] * k
        ricci[j] += signature[i] * k
        op = [[0] * dimension for _ in range(dimension)]
        op[i][j], op[j][i] = signature[i] * k, -signature[j] * k
        for a, b in components:
            row = [0] * len(components)
            for c in range(dimension):
                row[index[tuple(sorted((c, a)))]] += op[c][b]
                row[index[tuple(sorted((c, b)))]] += op[c][a]
            equations.append(row)
    return {"ricci_diagonal": ricci, "curvature_operator_rank": len(diagonal_sectionals),
            "compatible_forms_dimension": len(components) - rank(equations)}


def current_scale():
    # x_old = M x_new, det M=6. h_old is seven times the Minkowski metric.
    # J=(1,0,0,0), mu=3, B²=1/2, hence K=(7,5,7,7)/4.
    # The charge density is one per coordinate spatial volume in the old frame.
    M = [[1, 0, 0, 0], [1, 2, 1, 0], [1, 0, 3, 0], [0, 0, 0, 1]]
    inverse = [[1, 0, 0, 0], [Q(-1, 3), Q(1, 2), Q(-1, 6), 0],
               [Q(-1, 3), 0, Q(1, 3), 0], [0, 0, 0, 1]]
    def transform(diagonal, M):
        return [[sum(M[k][i] * diagonal[k] * M[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            assert sum(M[i][k] * inverse[k][j] for k in range(4)) == (i == j)
    h = transform([-7, 7, 7, 7], M)
    K = transform([Q(7,4), Q(5,4), Q(7,4), Q(7,4)], M)
    inv_t = list(map(list, zip(*inverse)))
    h_inv = transform([Q(-1,7), Q(1,7), Q(1,7), Q(1,7)], inv_t)
    tau = sum(h_inv[i][j]*K[i][j] for i in range(4) for j in range(4))
    det_M = 6
    densitized = [det_M*row[0] for row in inverse]
    vector = [row[0] for row in inverse]
    def scale(current):
        norm = sum(current[i]*h[i][j]*current[j] for i in range(4) for j in range(4))
        return -9*norm/(7**4 * det_M**2 * tau**2)
    assert tau == Q(3,7) and scale(densitized) == Q(1,7)
    assert scale(vector) == Q(1,252)
    return {"map_det": det_M, "representative_factor": 7, "trace_h_K": str(tau),
            "weight_one_current": list(map(str, densitized)), "calibrated_scale": str(scale(densitized)),
            "incorrect_weight_zero_scale": str(scale(vector))}


def high_field_scalar():
    # Same Director preparation and coarse endpoint instrument as the 251/250 reading.
    # A and C are positive scale factors in [1,U]. sigma=1/(A*C²).
    U, L = Q(5001,5000), Q(1,50000)
    distance_error, field_error, reading_error = Q(1,10**9), Q(1,10**6), Q(1,10**7)
    b_min = (Q(2,3)-field_error)**2/(2*U**2)
    b_max = (Q(2,3)+field_error)**2*U/2
    # b^4=t^4(1+t)/(1-t)^3 is strictly increasing on [0,1).
    def bias_fourth(t):
        return t**4*(1+t)/(1-t)**3
    assert bias_fourth(Q(1,6)) < b_min**4 and b_max**4 < bias_fourth(Q(1,4))
    # On [1/6,1/4], v² decreases: (v²)'=-2(1-2t²)/(1+3t+2t²)^2.
    t = Q(1,6)
    v2_max = (1+t+2*t*t)/((1+t)*(1+2*t))
    assert v2_max == Q(11,14) < Q(9,10)**2
    delta = 2*reading_error
    incremental_upper = 2*(L+distance_error)*U + delta
    direct_lower = 2*(L-distance_error)/(Q(9,10)*U**3) - delta
    cut = Q(42,10**6)
    assert incremental_upper < cut < direct_lower
    def decimal_bounds(x):
        k = x.numerator * 10**14 // x.denominator
        return [f"{n//10**14}.{n%10**14:014d}" for n in (k, k+1)]
    return {"direct_parameter_range":["1/6","1/4"], "upper_direct_v_squared":str(v2_max),
            "incremental_observed_high_scalar_upper": str(incremental_upper),
            "incremental_upper_decimal_enclosure": decimal_bounds(incremental_upper),
            "direct_observed_high_scalar_lower": str(direct_lower),
            "direct_lower_decimal_enclosure": decimal_bounds(direct_lower),
            "separating_cut":str(cut),"coarse_absolute_error_per_endpoint":str(reading_error),
            "consequence":"The four-component data sets are disjoint although the reported double ratios can agree exactly."}


def main():
    sparse = compatible(4, {(0,1):1, (1,2):2, (2,3):1})
    flat_line = compatible(4, {(0,1):1, (0,2):1, (1,2):2})
    product = compatible(5, {(0,1):1, (0,2):1, (1,2):2, (3,4):1})
    assert (sparse["ricci_diagonal"], sparse["compatible_forms_dimension"]) == ([1,1,3,1],1)
    assert (flat_line["ricci_diagonal"], flat_line["compatible_forms_dimension"]) == ([2,1,1,0],2)
    assert (product["ricci_diagonal"], product["compatible_forms_dimension"]) == ([2,1,1,1,1],2)
    print(json.dumps({"sparse_four_dimensional":sparse, "four_dimensional_flat_factor":flat_line,
                      "five_dimensional_product":product, "metric_scale":current_scale(),
                      "coarse_raw_scalar":high_field_scalar()}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
