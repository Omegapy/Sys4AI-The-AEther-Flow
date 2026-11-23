"""Capture the exact round-eight actors using the existing confined admission."""

from hashlib import sha256
import json
import sys

import capture_g3_family_review_admission as original


ASSIGNMENTS = {
    f'family-{role}-{lens}-r8-g3': domain
    for role, domain in (('reconstruct', 'reconstruction'), ('fidelity', 'fidelity'))
    for lens in ('math', 'physics')
}


def capture(task, assignment, actor, dispatches):
    assert assignment in ASSIGNMENTS
    original.ASSIGNMENTS = ASSIGNMENTS
    result = original.capture(task, assignment, actor, dispatches)
    assert result['round'] == 8
    admission = result['admission']
    raw = original.confined(admission['path']).read_bytes()
    assert sha256(raw).hexdigest() == admission['sha256']
    admitted = json.loads(raw)
    own = admitted['orchestration']['assignments'][assignment]
    assert (admitted['revision'], own['native_id'], own['baseline']) == (result['revision'], actor, result['baseline'])
    return {**result, 'read_grants': own['fit']['reads'], 'write_grants': own['fit']['writes']}


if __name__ == '__main__':
    task, assignment, actor, *dispatches = sys.argv[1:]
    print(json.dumps(capture(task, assignment, actor, dispatches)))
