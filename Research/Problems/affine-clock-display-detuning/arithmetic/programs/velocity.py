"""Check the formal-to-physical velocity bound at the two detuned timing witness phases."""
from fractions import Fraction as F
import json


def verify():
    tests = [
        ("A", 2-F(1,716), 126-F(1,27), F(3,4)),
        ("B", 2+F(19,14152), 131+F(1,27), F(1,4)),
    ]
    for _, ratio, phase, fast_quarter in tests:
        assert ratio >= F(511,256) and ratio <= F(513,256)
        assert (ratio*phase) % 1 == fast_quarter
    # The fast cosine vanishes at either quarter-cycle. The fundamental
    # cosine equals cos(2*pi/27) by its evenness and integer periodicity.
    cos_lower = 1-(F(44,7)/27)**2/2
    momentum_lower = F(3,4)*cos_lower
    proper_velocity_lower = F(97,98)*momentum_lower
    assert proper_velocity_lower > F(18,25)
    return {
        "fast_cycles": {name: str(ratio*phase) for name,ratio,phase,_ in tests},
        "cos_lower": str(cos_lower),
        "momentum_lower": str(momentum_lower),
        "proper_velocity_lower": str(proper_velocity_lower),
        "strict_lower_threshold": "18/25",
        "scope": "Two specified test phases inside the rising windows in the independent-stop 1/1080 robustness control.",
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
