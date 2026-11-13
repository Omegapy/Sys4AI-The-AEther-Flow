"""Measure the exact G05T acceptance path with one comparison reused in memory."""

from datetime import datetime, timezone
from functools import wraps
import json
import os
from pathlib import Path
import signal
import sys
import threading
from time import monotonic

sys.path.insert(0, str(Path(__file__).resolve().parent))
from geometry_board import preserve
from prepare_geometry import PLAN, load
from task_operations import MANAGER, ROOT, TASK, ref


ROOT_PROOF = ROOT / 'tools/physics'
sys.path.insert(0, str(ROOT_PROOF))
import formal_check as formal
from run_confined import _supervise_native


BOUND = 1896
INSPECTION = MANAGER / f'geometry-G05T-originating-public-manager-inspection-r{BOUND}.json'
DRIVER = Path(__file__)
RESULT_NAME = 'geometry-G05T-comparison-reuse-diagnostic-r1896.json'


class ReuseComparison:
    """Reused only for the exact in-memory row pair and theorem-target set."""

    def __init__(self, compare, row_type):
        self.compare = compare
        self.row_type = row_type
        self.initial = None
        self.performed = 0
        self.reused = 0

    def __call__(self, actual_header, actual, frozen_header, frozen, theorem_targets):
        selected = frozenset(theorem_targets)
        if self.initial is not None:
            old_header, old_actual, old_frozen_header, old_frozen, old_selected = self.initial
            if actual is old_actual and frozen is old_frozen and actual_header == old_header and frozen_header == old_frozen_header and selected == old_selected:
                self.reused += 1
                return
        self.compare(actual_header, actual, frozen_header, frozen, theorem_targets)
        self.performed += 1
        if self.initial is None and type(actual) is self.row_type and type(frozen) is self.row_type:
            self.initial = (formal.copy.deepcopy(actual_header), actual, formal.copy.deepcopy(frozen_header), frozen, selected)


def comparisons():
    class Rows:
        pass

    a, b, replacement = Rows(), Rows(), Rows()
    original, alternate = {'scope': 'a'}, {'scope': 'b'}
    calls = []

    def compare(*args):
        calls.append(args)

    checked = ReuseComparison(compare, Rows)
    checked(original, a, original, b, {'x'})
    checked(dict(original), a, dict(original), b, {'x'})
    assert (checked.performed, checked.reused) == (1, 1)
    for actual_head, actual, frozen_head, frozen, targets in (
        (alternate, a, original, b, {'x'}), (original, a, alternate, b, {'x'}),
        (original, replacement, original, b, {'x'}), (original, a, original, replacement, {'x'}),
        (original, a, original, b, {'x', 'y'}), (original, a, original, b, set()),
    ):
        checked(actual_head, actual, frozen_head, frozen, targets)
    assert len(calls) == checked.performed == 7 and checked.reused == 1
    return {'exact_reuse': checked.reused, 'checked_variant_count': checked.performed - 1}


def worker():
    installed = ref(ROOT_PROOF / 'formal_check.py')
    checked = load(ref(INSPECTION))
    assert checked['status'] == 'installed_public_check_refused' and checked['observed_terminal_status'] == 'timeout'
    exact = checked['retained_attempt']
    handoff = load(checked['handoff'])
    target = formal.records.target(handoff['target'])
    env = formal._leaf(target['environment_closure'], 'environment')
    assert env['adapter'] == installed
    old_compare = formal._compare_environment
    reused = ReuseComparison(old_compare, formal._RowMap)
    statistics = {}

    def instrument(name, function):
        @wraps(function)
        def observed(*args, **kwargs):
            start = monotonic()
            try:
                return function(*args, **kwargs)
            finally:
                row = statistics.setdefault(name, {'calls': 0, 'inclusive_seconds': 0.0})
                row['calls'] += 1
                row['inclusive_seconds'] += monotonic() - start
        return observed

    names = ('_environment', '_raw_export', '_statement', '_execution', '_trusted_references')
    old = {name: getattr(formal, name) for name in names}
    formal._compare_environment = instrument('_compare_environment', reused)
    for name, function in old.items():
        setattr(formal, name, instrument(name, function))
    begin = monotonic()
    try:
        diagnostic = formal.validate_record(exact)
    finally:
        formal._compare_environment = old_compare
        for name, function in old.items():
            setattr(formal, name, function)
    elapsed = monotonic() - begin
    assert diagnostic['record'] == exact and diagnostic['status'] == 'current'
    assert reused.performed == 1 and reused.reused == 7
    assert ref(ROOT_PROOF / 'formal_check.py') == installed and ref(exact['path']) == exact
    print(json.dumps({'status': 'diagnostic_whole_validation_returned', 'seconds': round(elapsed, 6), 'exact_attempt': exact,
                      'installed_adapter': installed, 'statistics': statistics, 'completed_comparisons': reused.performed,
                      'identical_comparisons_reused': reused.reused, 'actual_public_calls': 0, 'new_lean_calls': 0}), flush=True)


def supervise():
    unit = comparisons()
    current, plan = ref(TASK), ref(PLAN)
    checked = load(ref(INSPECTION))
    packet = load(load(checked['handoff'])['packet'])
    limits = packet['native_limits']
    assert limits['total_seconds'] == 300 and limits['observed_rss_bytes'] == 8 << 30
    staging = MANAGER / 'geometry-G05T-comparison-diagnostic-stage-r1896'
    staging.mkdir()
    cancelled = threading.Event()

    def cancel(_number, _frame):
        cancelled.set()

    for name in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(name, cancel)
    print(json.dumps({'supervisor_pid': os.getpid(), 'seconds': limits['total_seconds'], 'originating_attempt': checked['retained_attempt']}), flush=True)
    started = monotonic()
    observation, launched = _supervise_native([sys.executable, '-I', '-B', '-u', str(DRIVER), 'worker'],
            os.environ.copy(), cwd=ROOT, staging=staging, limits=limits, timeout=limits['total_seconds'], cancel=cancelled)
    assert observation['terminal_reaped'] and observation['descendants_terminal'] and not observation['remaining_processes']
    assert ref(TASK) == current and ref(PLAN) == plan
    result = preserve(RESULT_NAME, {'kind': 'bounded_diagnostic_only', 'at': datetime.now(timezone.utc).isoformat(),
        'driver': ref(DRIVER), 'task': current, 'plan': plan, 'originating_timeout': checked['terminal'],
        'installed_adapter': ref(ROOT_PROOF / 'formal_check.py'), 'comparison_checks': unit,
        'limits': limits, 'observation': observation, 'seconds': round(monotonic() - launched, 6),
        'total_seconds': round(monotonic() - started, 6), 'installed_writes': 0, 'public_proof_credit': 0})
    print(json.dumps({'result': result, 'status': observation['status'], 'stdout': observation['stdout'], 'stderr': observation['stderr']}), flush=True)


if __name__ == '__main__':
    worker() if sys.argv[1:] == ['worker'] else supervise()
