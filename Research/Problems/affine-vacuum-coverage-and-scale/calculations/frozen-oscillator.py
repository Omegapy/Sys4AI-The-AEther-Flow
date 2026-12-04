"""Test earlier geometry and reviewer preparations. The printed R2 preparation is family-and-scale.py, changed_tilt."""
import json
from fractions import Fraction as F


def compare(mass, frequency, amplitude, covector_time, tilt, scale):
    # Proper time sigma has covector scale*(covector_time, tilt, 0, 0).
    assert covector_time**2 - tilt**2 == 1
    mu = mass + (frequency * amplitude)**2 / 2
    chi_t, chi_x = mu * scale * covector_time, mu * scale * tilt
    contraction = -chi_t**2 + chi_x**2
    wrong_scale = contraction + mu**2
    right_scale = contraction / scale**2 + mu**2
    assert right_scale == 0
    assert wrong_scale == (1 - scale**2) * mu**2
    assert mu > 0

    # Both preparations take q=B, p=0 at this mark. The derivatives refer
    # to the same prescribed proper time sigma and oscillator phase convention.
    results = {}
    for name, dp in (("harmonic", -frequency**2 * amplitude), ("frozen", F(0))):
        q, p = amplitude, F(0)
        dq, dtheta = F(0), mu
        assert mass + (p**2 + frequency**2 * q**2) / 2 == mu
        assert dtheta + p*dq == mu
        assert p*dp + frequency**2*q*dq == 0
        r = F(0)
        # With v=1 in this orthonormal frame, J^sigma = r*mu.
        current = r*mu
        assert current*dq - r*mu*p == 0
        assert current*dp + r*mu*frequency**2*q == 0
        assert r*mu**2 == 0
        results[name] = {
            "dq_dsigma": str(dq),
            "dp_dsigma": str(dp),
            "chi_along_unit_germ": str(dtheta + p*dq),
            "zero_density_oscillator_residual": str(current * (dp + frequency**2 * q)),
            "positive_density_residual_per_particle": str(dp + frequency**2*q),
        }
    assert results["harmonic"]["positive_density_residual_per_particle"] == "0"
    assert results["frozen"]["positive_density_residual_per_particle"] != "0"
    return {
        "mu": str(mu),
        "tilt": str(tilt),
        "scale": str(scale),
        "normalization_residual_old_metric": str(wrong_scale),
        "normalization_residual_prescribed_metric": str(right_scale),
        "germs_at_mark": results,
    }


if __name__ == "__main__":
    output = {
        "earlier_geometry_preparation": compare(F(1), F(1), F(1), F(5, 4), F(3, 4), F(2)),
        "first_assessment_preparation": compare(F(7, 3), F(5, 4), F(3, 2), F(5, 3), F(4, 3), F(3)),
    }
    assert output["earlier_geometry_preparation"]["normalization_residual_old_metric"] == "-27/4"
    assert output["first_assessment_preparation"]["germs_at_mark"]["harmonic"]["dp_dsigma"] == "-75/32"
    print(json.dumps(output, indent=2))
