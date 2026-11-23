"""Capture the approved successor assessment actors through the existing reader."""

from hashlib import sha256
import json
import sys

import capture_g3_family_review_admission as original


ASSIGNMENTS = {
    'family-reconstruct-math-r5-g3':'reconstruction',
    'family-reconstruct-physics-r5-g3':'reconstruction',
    'family-fidelity-math-r5-g3':'fidelity',
    'family-fidelity-physics-r5-g3':'fidelity',
}


if __name__ == '__main__':
    task, assignment, actor,*dispatches = sys.argv[1:]
    assert assignment in ASSIGNMENTS
    original.ASSIGNMENTS = ASSIGNMENTS
    result = original.capture(task,assignment,actor,dispatches)
    assert result['round'] == 5
    admission = result['admission']
    raw = original.confined(admission['path']).read_bytes()
    assert sha256(raw).hexdigest() == admission['sha256']
    admitted = json.loads(raw)
    own = admitted['orchestration']['assignments'][assignment]
    assert (admitted['revision'],own['native_id'],own['baseline']) == (
        result['revision'],actor,result['baseline'])
    result['read_grants'] = own['fit']['reads']
    result['write_grants'] = own['fit']['writes']
    print(json.dumps(result))
