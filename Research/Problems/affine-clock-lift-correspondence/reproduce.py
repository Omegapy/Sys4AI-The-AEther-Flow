"""Reproduce the article's clock, constraint, cutoff and uncertainty calculations."""
import argparse
from fractions import Fraction
import json
from math import isclose
from pathlib import Path
import runpy
import subprocess
import sys


HERE = Path(__file__).resolve().parent
CALC = HERE / "calculations"


def invoke(name):
    result = subprocess.run(
        [sys.executable, "-I", "-B", str(CALC / name)],
        capture_output=True, text=True, check=True, timeout=150,
    )
    return result.stdout


def outward(value, digits=10):
    scale = 10**digits
    return Fraction(-(-value.numerator * scale // value.denominator), scale)


def decimal_bound(value, digits, *, upper):
    scale = 10**digits
    scaled = int(outward(value, digits) * scale) if upper else value.numerator * scale // value.denominator
    return f"{scaled // scale}.{scaled % scale:0{digits}d}"


def check_printed_table(certificate):
    manuscript = (HERE / "note.typ").read_text()
    numeric = manuscript.split("== Reproducing the two timing bounds <certificate>", 1)[1]
    numeric = numeric.split("= Formal scope, interpretation and sources", 1)[0]
    for row in certificate["printed_table"]:
        items = [row[k] for k in ("K2_upper", "K3_upper", "distance_upper", "rank_lower")]
        listed = "[$" + row["r"] + "$], " + ", ".join("[" + item + "]" for item in items)
        if listed not in manuscript:
            raise ValueError("A displayed decimal row differs from the outward calculation.")
    nonzero = [r for r in certificate["rational_certificates"] if r["eta"] == "1/8"]
    for key in ("K2", "K3", "ball_variation", "central_derivative_error", "center_error",
                "singular_value_floor", "zero_displacement_upper"):
        pair = ", ".join("[" + r[key].replace("/", " / ") + "]" for r in nonzero)
        if pair not in numeric:
            raise ValueError("The printed exact certificate differs for " + key + ".")
    for key, decimal in (("central_derivative_error", "0.001962492"),
                         ("center_error", "0.000190500"), ("ball_variation", "0.000244084")):
        if Fraction(nonzero[1][key]) > Fraction(decimal) or decimal not in manuscript:
            raise ValueError("The matched-radius bound differs for " + key + ".")
    if certificate["cutoff_third_derivative_lower"] not in manuscript:
        raise ValueError("The stated cutoff lower bound differs from the exact expression.")


def table_certificate():
    """Reproduce the rational certificate and both printed rows for section 10."""
    primary = runpy.run_path(str(CALC / "clock_controls.py"))["response"]
    independent = runpy.run_path(str(CALC / "timing_enclosure.py"))["run"]
    saved = json.loads((CALC / "expected.json").read_bytes())["rational_certificates"]
    originals = {(row["eta"], row["r"]): row for row in saved}
    radius, delta = Fraction(1, 32), Fraction(1, 10**8)
    cases = []
    display = []
    for r in (Fraction(1, 16), Fraction(1, 8)):
        for eta in (Fraction(-1, 8), Fraction(0), Fraction(1, 8)):
            row = primary(eta, r)
            other = independent(eta, r, radius, delta)
            key = (str(eta), str(r))
            if key in originals and row != originals[key]:
                raise ValueError("The coefficient recurrence disagrees with its frozen original row.")
            k2, k3 = Fraction(row["K2"]), Fraction(row["K3"])
            variation = Fraction(other["true_jacobian_variation"])
            ej = outward(3 * k3 * r**2 / 2 + 3 * delta / (4 * r**3))
            ex = outward(Fraction(7, 4) * (k2 * r**2 / 3 + delta / (4 * r**2)))
            if (str(k2), str(k3), str(variation), str(ej), str(ex)) != (
                other["K2"], other["K3"], row["ball_variation"], other["central_jacobian_error"],
                other["center_vorticity_error"]
            ) or (str(ej), str(ex)) != (row["central_derivative_error"], row["center_error"]):
                raise ValueError("The two interval algorithms disagree on the derivative or error bounds.")
            margin = max(Fraction(0), abs(eta) / 3 - ej) - ej - variation
            distance = outward(2 * ex / margin) if margin > 0 else None
            lower = str(margin) if margin > 0 else None
            upper = str(distance) if distance is not None else None
            if lower != row["singular_value_floor"] or upper != row["zero_displacement_upper"]:
                raise ValueError("The recomputed displacement or rank margin differs from the certificate.")
            if (distance is not None and distance < radius) != other["passes_contraction"]:
                raise ValueError("The independent localization tests disagree.")
            cases.append({"eta": str(eta), "r": str(r), "in_original_signed_file": key in originals,
                          "sampling_half_width": str(2*r), "K2": str(k2), "K3": str(k3),
                          "ball_variation": str(variation), "central_derivative_error": str(ej),
                          "center_error": str(ex), "singular_value_floor": lower,
                          "zero_displacement_upper": upper, "phase": "synthetic constrained reference"})
            if eta > 0:
                display.append({"r": str(r), "K2_upper": decimal_bound(k2, 6, upper=True),
                                "K3_upper": decimal_bound(k3, 6, upper=True),
                                "distance_upper": decimal_bound(distance, 6, upper=True),
                                "rank_lower": decimal_bound(margin, 5, upper=False)})
    matched = Fraction(1, 8)
    cutoff_lower = 4 * matched * (1 - matched**2 / 6)**2 / (3 * matched**2)
    certificate = {"search_radius": str(radius), "per_loop_error": str(delta), "rational_certificates": cases,
                   "printed_table": display, "cutoff_third_derivative_lower": str(cutoff_lower)}
    check_printed_table(certificate)
    return certificate


def check_calculations(symbolic=False):
    current = json.loads(invoke("clock_controls.py"))
    expected = json.loads((CALC / "expected.json").read_bytes())
    # Trigonometric quadratures are numerical. The other recorded controls are exact.
    rows = current["quadrature_and_cutoff"].pop("oriented_quadrature")
    original = expected["quadrature_and_cutoff"].pop("oriented_quadrature")
    if len(rows) != len(original) or current != expected:
        raise ValueError("The exact controls differ from the frozen signed calculation.")
    for actual, saved in zip(rows, original, strict=True):
        if actual.keys() != saved.keys() or not all(
            isclose(actual[k], saved[k], rel_tol=1e-11, abs_tol=2e-15) for k in saved
        ):
            raise ValueError("An oriented edge quadrature changed outside its tolerance.")
    enclosure = runpy.run_path(str(CALC / "timing_enclosure.py"))["run"]
    confirmations = []
    for row in current["rational_certificates"]:
        r, eta = Fraction(row["r"]), Fraction(row["eta"])
        test = enclosure(eta, r, Fraction(1, 32), Fraction(1, 10**8))
        for key in ("K2", "K3"):
            if test[key] != row[key]:
                raise ValueError(f"The two independent constructions disagree on {key}.")
        for first, second in (("ball_variation", "true_jacobian_variation"),
                              ("central_derivative_error", "central_jacobian_error"),
                              ("center_error", "center_vorticity_error")):
            if Fraction(row[first]) != Fraction(test[second]):
                raise ValueError(f"Independent enclosures disagree on {first}.")
        confirmations.append(test)
    checks = {
        "signed_torus_clock_controls": current,
        "oriented_quadrature": rows,
        "independent_intervals": confirmations,
        "physical_section_changes": json.loads(invoke("reslicing.py")),
        "table_certificate": table_certificate(),
    }
    if symbolic:
        checks["symbolic_constraint_and_cutoff"] = invoke("cutoff_symbolic.py").splitlines()
    return checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--symbolic", action="store_true", help="also run the optional SymPy constraint calculation")
    parser.add_argument("--certificate", action="store_true", help="print the exact section 10 table certificate")
    args = parser.parse_args()
    result = table_certificate() if args.certificate else check_calculations(args.symbolic)
    print(json.dumps(result, ensure_ascii=False, indent=2))
