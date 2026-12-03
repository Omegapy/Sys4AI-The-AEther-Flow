"""Replay the four endpoint bands and test a changed, explicitly calibrated display."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import sys

file = Path(sys.argv[1])
raw = file.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "6823301d10fccad63c5c1c6ec449c8a7b1731fef07f79aaad21b1555637577b9"
data = json.loads(raw)
error = Q(1, 10**7)
target = Q(26,25)
channels = {}
for channel in ('phase','scalar'):
    row = {}
    for law in ('incremental','direct'):
        lo = [Q(x) for x in data['component_bounds']['B_'+channel][law]]
        hi = [Q(x) for x in data['component_bounds']['2B_'+channel][law]]
        assert lo[0] > 2*error and hi[0] > 2*error
        true_ratio_range = [(hi[0]-2*error)/(lo[1]+2*error),
                            (hi[1]+2*error)/(lo[0]-2*error)]
        # Post-readout scale factor applied to the high-field reported increment.
        # Its possible value is treated as an unknown calibration in a single channel.
        low, high = true_ratio_range
        one_percent = [Q(99,100)*low, Q(101,100)*high]
        if law == 'incremental':
            assert one_percent[1] < target
        else:
            assert one_percent[0] > target
        all_factors_needed = [target/high,target/low]
        assert Q(94,100) < all_factors_needed[0] <= all_factors_needed[1] < Q(106,100)
        row[law] = {'unscaled_observed_ratio_enclosure':list(map(str,true_ratio_range)),
                    'one_percent_post_readout_drift':list(map(str,one_percent)),
                    'relative_calibration_required_to_report_26_over_25':list(map(str,all_factors_needed))}
    channels[channel] = row
# The single fixed full record is direct arithmetic against all outward true bands.
errors = {}
common = data['common_returns_with_all_starts_zero']
assert Q(common['2B_phase'])*Q(common['B_scalar'])/(Q(common['B_phase'])*Q(common['2B_scalar'])) == Q(251,250)
for name,val in common.items():
    errors[name] = {}
    for law in ('incremental','direct'):
        extremes = map(Q, data['component_bounds'][name][law])
        highest = max(abs(Q(val)-v) for v in extremes)
        assert highest < Q(3,10**6)
        errors[name][law] = str(highest)
print(json.dumps({'raw_source_sha256':hashlib.sha256(raw).hexdigest(),'channel_cut':str(target),
  'channel_calibration_test':channels,'universal_fixed_raw_record_worst_endpoint_movement':errors,
  'scope':'One channel at a time. A known common calibration multiplies both law predictions. The 6% ambiguity lets nuisance high-to-low gain differ between fitted hypotheses. The rescaling is downstream of the stipulated bounded readings, with no additional noise. No joint fit of both channels is inferred.'},sort_keys=True,indent=2))
