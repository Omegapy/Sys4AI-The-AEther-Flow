"""Reproduce the two individual field ratios from the four true-readout enclosures."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

SOURCE_HASH = "6823301d10fccad63c5c1c6ec449c8a7b1731fef07f79aaad21b1555637577b9"


def enclose(bounds, channel, law, error):
    weak = [Q(x) for x in bounds[f"B_{channel}"][law]]
    strong = [Q(x) for x in bounds[f"2B_{channel}"][law]]
    assert weak[0] > 2 * error and strong[0] > 2 * error
    return [
        (strong[0] - 2 * error) / (weak[1] + 2 * error),
        (strong[1] + 2 * error) / (weak[0] - 2 * error),
    ]


def result(source):
    content = source.read_bytes()
    assert hashlib.sha256(content).hexdigest() == SOURCE_HASH
    bounds = json.loads(content)["component_bounds"]
    endpoint_error = Q(1, 10**7)
    channels = {}
    for channel in ("phase", "scalar"):
        low = enclose(bounds, channel, "incremental", endpoint_error)
        high = enclose(bounds, channel, "direct", endpoint_error)
        assert low[1] < Q(26, 25) < Q(21, 20) < high[0]
        channels[channel] = {"incremental": list(map(str, low)), "direct": list(map(str, high))}
    return {
        "input_sha256": SOURCE_HASH,
        "error_per_endpoint": str(endpoint_error),
        "certified_cut_interval": ["26/25", "21/20"],
        "bounds": channels,
        "identity": "The original material double ratio is the phase-only field ratio divided by the scalar-only field ratio.",
        "meaning": "A common multiplicative choice of phase or scalar unit cancels within its field ratio. The preparations still require matched initial rates and reflector distances, a common calibration rule, and the stated bounds on errors in those units.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("enclosures", type=Path)
    print(json.dumps(result(parser.parse_args().enclosures), sort_keys=True, indent=2))
