"""Test the physical reach of the frozen four-reading corner theorem.

In the incremental homogeneous model each run measures phase and scalar at
one return event. Varying reflector distance changes both increments together.
Even the tight marginal intervals need not form a physically attainable box.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


def main():
    area=Path(__file__).resolve().parent
    model=area/"director-echo/echo-observations.json"
    assert hashlib.sha256(model.read_bytes()).hexdigest()=="563f0111b372939b141f6b2ac882acfd2ecf5e35459e6e68344c3b4a5dcda70c"
    fine=json.loads(model.read_bytes())["fine_readout"]
    assert fine["magnetic_strengths_and_absolute_error"][:2]==["1/3","2/3"]
    # Both incremental preparations have proper oscillator rate one,
    # positive scalar rate 1/V, and axial light speed one.
    scale=F(5001,5000)
    volume=scale**3
    short=F(1,100000)
    long=2*short
    time_domain=F(1,10000)
    assert 2*scale*long<time_domain
    endpoint_error=F(fine["per_endpoint_phase_and_scalar_absolute_error"])
    increment_error=2*endpoint_error
    # For every allowed L, 2L <= T <= 2*scale*L, and T/Vmax <= dphi <= T.
    min_increment=2*short/volume
    d=increment_error/min_increment
    assert 0<d<1
    # At a single return, true dalpha/dphi is in [1,Vmax], independently of L.
    physical_low=(1-d)**2/((1+d)**2*volume)
    physical_high=volume*(1+d)**2/(1-d)**2
    cut=F(99,100)
    assert physical_low>cut
    # With zero readout error, let b,s come from the shorter runs and t,a
    # from the longer runs. Each coordinate occurs in an admissible history.
    # The mixed tuple therefore belongs to any product covering all marginals.
    # Its two readings within either run come from different return events.
    mixed_high=(2*scale*short)**2/((2*long/volume)*(2*long))
    assert mixed_high==scale**5/4 and mixed_high<cut
    print(json.dumps({
        "model":"Incremental dust, Maxwell and scalar on the previously bounded homogeneous interval",
        "preparation":"Same two nominal magnetic strengths. The changed distance range is [1/100000,1/50000].",
        "threshold":str(cut),"absolute_per_endpoint_error":str(endpoint_error),
        "all_physical_observed_ratios_at_least":str(physical_low),
        "all_physical_observed_ratios_at_most":str(physical_high),
        "product_contains_a_mixed_ratio_at_most":str(mixed_high),
        "approximate_bounds":[float(physical_low),float(physical_high),float(mixed_high)],
        "interpretation":"The threshold holds for all physical runs in this changed preparation. Every enclosing Cartesian product also contains a subthreshold tuple from mixing two actual distances. For a fixed true four-reading record and independent bounded reading errors, its error box has accessible corners. Which box is physically attainable is a separate modeling premise."
    },sort_keys=True,indent=2))


if __name__=="__main__":
    main()

