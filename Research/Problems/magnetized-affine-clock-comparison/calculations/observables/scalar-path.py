"""Bound the high-field scalar directly by changing variables along the two optical legs."""
from fractions import Fraction
import json

Q = Fraction


def observations():
    # The initial axes have unit scale, so the coordinate path is 2D.
    # dphi/dtau = 1/(A C^2) and |dchi|/dtau = v/A on either leg.
    radius = Q(1, 50000)
    radius_error = Q(1, 10**9)
    field = Q(2, 3)
    field_error = Q(1, 10**6)
    reading_error = Q(1, 10**7)
    scale_upper = Q(5001, 5000)
    bias_low = (field - field_error)**2 / (2 * scale_upper**2)
    bias_high = (field + field_error)**2 * scale_upper / 2

    def bias_fourth(t):
        return t**4 * (1 + t) / (1 - t)**3

    slow, fast = Q(1, 6), Q(1, 4)
    assert bias_fourth(slow) < bias_low**4 < bias_high**4 < bias_fourth(fast)
    # The exact derivative is -2(1-2t^2)/(1+3t+2t^2)^2.
    assert 2 * fast**2 < 1
    speed_squared_bound = (1 + slow + 2 * slow**2) / ((1 + slow) * (1 + 2 * slow))
    speed_bound = Q(887, 1000)
    assert speed_squared_bound == Q(11, 14) < speed_bound**2

    true_incremental_upper = 2 * (radius + radius_error)
    true_direct_lower = 2 * (radius - radius_error) / (speed_bound * scale_upper**2)
    incremental_upper = true_incremental_upper + 2 * reading_error
    direct_lower = true_direct_lower - 2 * reading_error
    cut = Q(21, 500000)
    common_reading_necessary_error = (true_direct_lower - true_incremental_upper) / 4
    assert incremental_upper < cut < direct_lower
    assert common_reading_necessary_error > reading_error

    quantities = {
        "incremental_observed_upper": incremental_upper,
        "direct_observed_lower": direct_lower,
        "separating_cut": cut,
        "necessary_per_endpoint_scalar_error_for_possible_overlap": common_reading_necessary_error,
    }
    return {
        "identity": "delta_phi = integral_legs (v C^2)^(-1) abs(dchi)",
        "bounds": {name: str(value) for name, value in quantities.items()},
        "decimals": {name: f"{float(value):.14g}" for name, value in quantities.items()},
        "interpretation": "This high-field scalar alone distinguishes the complete records within the specified error and propagation box. Either law can give the same reported double ratio. The error lower bound is a necessary condition for overlapping raw scalar records.",
    }


if __name__ == "__main__":
    print(json.dumps(observations(), sort_keys=True, indent=2))
