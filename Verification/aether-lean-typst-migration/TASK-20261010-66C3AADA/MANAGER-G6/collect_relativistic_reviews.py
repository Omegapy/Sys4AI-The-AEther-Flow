"""Register the exact current Relativistic Recovery mapped verdicts."""

from functools import partial
import sys

from collect_dynamics_reviews import collect, inspect
from prepare_relativistic import SID
from relativistic_review_isolation import EDITION


if __name__ == '__main__':
    fixed = int(sys.argv[1])
    version = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    recheck = version > 1
    phase = 'recheck' if recheck else 'review'
    collect(recheck=recheck, scope=SID, inspection_name=f'relativistic-mapped-{phase}-stop-inspection-r{fixed}.json',
            inspect_reviews=partial(inspect, recheck=recheck, scope=SID, fixed=fixed, paper_protocol=True, assignment_edition=EDITION),
            version=version, assignment_edition=EDITION)
