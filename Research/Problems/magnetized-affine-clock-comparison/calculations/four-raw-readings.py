"""Bound the raw magnetic clock data in the Director's finite two-field experiment."""
from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path


def load_released_calculation():
    path = Path(__file__).resolve().parent / "director-echo" / "two-field-echo.py"
    stamp = hashlib.sha256(path.read_bytes()).hexdigest()
    if stamp != "2d3303776a07db148e74a7820671946860abfb8dcd206d14223306774a50f6b2":
        raise ValueError("The two-field calculation differs from the released source.")
    spec = spec_from_file_location("director_two_field_echo", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def noiseless_readings(calc, field, direct):
    # A is the axial scale factor, C the transverse factor. Both start at 1
    # and stay in [1,U]; b = B_initial² A / (2 C²). The scalar rate is 1/(A C²).
    U = F(5001, 5000)
    L, length_error, field_error = F(1, 50000), F(1, 10**9), F(1, 10**6)
    r_min = r_max = v_min = v_max = F(1)
    if direct:
        b_lo = (field - field_error)**2 / (2 * U**2)
        b_hi = (field + field_error)**2 * U / 2
        def root(b):
            return calc.bracket_zero(lambda t: t**4*(1+t) - b**4*(1-t)**3, F(0), F(1))
        lo, hi = root(b_lo)[0], root(b_hi)[1]
        assert 0 < lo <= hi < F(1, 4)
        def v_sq(t):
            return (1+t+2*t*t) / ((1+t)*(1+2*t))
        # v² decreases on this interval, with derivative 2(2t²-1)/(1+3t+2t²)².
        assert 2*hi**2 < 1
        v_min = calc.bracket_zero(lambda v: v*v-v_sq(hi), F(0), F(1))[0]
        v_max = calc.bracket_zero(lambda v: v*v-v_sq(lo), F(0), F(1))[1]
        r_min, r_max = calc.direct_clock(b_lo)[0], calc.direct_clock(b_hi)[1]
    # Each leg covers L in comoving coordinates with speed v/A.
    tau_lo, tau_hi = 2*(L-length_error)/v_max, 2*(L+length_error)*U/v_min
    return {"phase": (tau_lo*r_min, tau_hi*r_max),
            "scalar": (tau_lo/U**3, tau_hi)}


def main():
    calc = load_released_calculation()
    known = calc.finite_comparison(F(1, 10**7))
    assert known["common_ratio_proved_attainable"] and known["common_ratio_target"] == "251/250"
    diffs, bounds = {}, {}
    for arm, field in (("B", F(1,3)), ("2B", F(2,3))):
        inc, direct = noiseless_readings(calc, field, False), noiseless_readings(calc, field, True)
        for name in ("phase", "scalar"):
            i, d = inc[name], direct[name]
            # Each band's endpoints are an enclosure. The whole direct band is above
            # the incremental band; hence subtraction bounds every allowed pair.
            assert d[0] > i[1]
            key = arm + "_" + name
            diffs[key] = d[0] - i[1], d[1] - i[0]
            bounds[key] = {label: calc.outward(band, 14) for label, band in
                           (("incremental", i), ("direct", d), ("direct_minus_incremental", diffs[key]))}
    lower = max(band[0] for band in diffs.values())
    upper = max(band[1] for band in diffs.values())
    assert lower == diffs["2B_phase"][0] and upper == diffs["2B_phase"][1]
    assert diffs["2B_phase"][0] > max(diffs[k][1] for k in diffs if k != "2B_phase")
    # Per-increment comparison: split a signed shift equally between the initial
    # and return readings. An error e per endpoint permits a shift of 2e per law.
    # Full endpoint comparison: choose common exact initial readings; the midpoint
    # of the two true returns requires a shift of half their difference per law.
    medium, coarser = F(2,10**6), F(3,10**6)
    assert 4*F(1,10**7) < lower and upper/4 < medium < lower/2 and upper/2 < coarser
    # One fixed set of displayed returns works for both laws throughout the
    # preparation bounds. Initial true phase and scalar readings are all zero.
    common = {"B_phase":F(41,10**6), "B_scalar":F(41,10**6),
              "2B_scalar":F(171,4*10**6), "2B_phase":F(42921,10**9)}
    assert (common["2B_phase"]*common["B_scalar"] /
            (common["2B_scalar"]*common["B_phase"])) == F(251,250)
    for key, value in common.items():
        for law in ("direct","incremental"):
            lo, hi = map(F, bounds[key][law])
            assert max(abs(lo-value),abs(hi-value)) < coarser
    return {"component_bounds":bounds,
            "largest_difference_in_all_preparations":"high-field phase",
            "noise_free_maximum_component_difference":calc.outward((lower,upper),14),
            "threshold_equal_four_increments":calc.outward((lower/4,upper/4),14),
            "threshold_equal_eight_endpoints_with_identical_initial_true_values":calc.outward((lower/2,upper/2),14),
            "common_ratio_at_endpoint_error_1e-7":known["common_ratio_target"],
            "coarse_endpoint_error_permitting_identical_eight_readings":str(coarser),
            "common_returns_with_all_starts_zero":{key:str(value) for key,value in common.items()},
            "double_ratio_of_common_returns":"251/250",
            "intermediate_endpoint_error":str(medium),
            "intermediate_result":"All four increments can coincide by splitting each required shift between its initial and return readings. The eight recorded endpoints cannot all coincide at this precision with common true origins.",
            "construction":"At three millionths per endpoint, hold the four common starting readings exact and set the four observed returns to the stated numbers. Every required return error is within tolerance for any pair of allowed preparations."}


if __name__ == "__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))
