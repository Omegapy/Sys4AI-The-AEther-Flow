"""Capture the approved successor assessment actors through the existing reader."""

import json
import sys

import capture_g3_family_review_admission as original


ASSIGNMENTS = {
    'family-reconstruct-math-r2-g3':'reconstruction',
    'family-reconstruct-physics-r2-g3':'reconstruction',
    'family-fidelity-math-r2-g3':'fidelity',
    'family-fidelity-physics-r2-g3':'fidelity',
}


if __name__ == '__main__':
    task, assignment, actor,*dispatches = sys.argv[1:]
    assert assignment in ASSIGNMENTS
    original.ASSIGNMENTS = ASSIGNMENTS
    result = original.capture(task,assignment,actor,dispatches)
    assert result['round'] == 2
    print(json.dumps(result))
