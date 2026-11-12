"""Measure unchanged guard phases over bounded prospective Task sizes."""

from pathlib import Path
import json
import subprocess
import sys
import tempfile
import time

from guard_bundle import ENGINE
from prepare import HELPER, PLAN, POLICY, ROOT, STAGE, TASK, encoded, exact, ref, save, sha
from verify_guards import copy_fixture, measure
from verify_owners import load, make_larger, put


def selected_files():
    return (json.loads((STAGE / 'candidate-manifest.json').read_bytes()),
            json.loads((STAGE / 'guard-bundle.json').read_bytes()))


def worker(root):
    assert root.is_relative_to(STAGE) and root.name.startswith('guard-fixture-')
    manifest, bundle = selected_files()
    policy = next(row for row in bundle['companions'] if row['target'] == POLICY)
    for name in ('bridge', 'final'):
        for row in bundle['editions'][name]['changes']:
            current = root / row['path']
            actual = sha(current.read_bytes()) if current.exists() else None
            assert actual == row['expected_sha256']
            put(root, row['path'], exact(row['candidate']))
        if name == 'bridge':
            assert sha((root / POLICY).read_bytes()) == policy['preimage']['sha256']
            put(root, POLICY, exact(policy['candidate']))
    assert sha((root / HELPER).read_bytes()) == manifest['final_helper']

    sys.path.insert(0, str((root / ENGINE).parent))
    import ontology_guards as guard
    import ontology_standards as standards

    assert Path(guard.__file__) == root / ENGINE
    assert guard.ENGINE_SOURCE_SHA256 == ref(ENGINE)['sha256']
    owner = load(root / HELPER, 'selected_guard_timing_owner')
    actual_snapshot = guard._snapshot
    actual_validate = standards.validate
    task = root / TASK
    current = task.read_bytes()
    original = json.loads(current)
    outcomes = []
    for size in (10_000_000, 12_000_000, 14_000_000):
        raw, thread_rows = make_larger(owner, original, task.parent, size)
        task.write_bytes(raw)
        phases = []

        def snapshot(path, paths, **kwargs):
            start = time.monotonic()
            result = actual_snapshot(path, paths, **kwargs)
            phases.append({'phase': 'target_snapshot' if set(paths) == {'Tasks'} else 'context_snapshot',
                           'seconds': round(time.monotonic() - start, 5), 'entries': len(result)})
            return result

        def validate(*args, **kwargs):
            start = time.monotonic()
            result = actual_validate(*args, **kwargs)
            phases.append({'phase': 'actual_backend', 'seconds': round(time.monotonic() - start, 5),
                           'status': result['status']})
            return result

        guard._snapshot = snapshot
        standards.validate = validate
        try:
            measured = measure(root, guard, owner, f'TIMING{size}')
        finally:
            guard._snapshot = actual_snapshot
            standards.validate = actual_validate
        outcomes.append({'actual': measured, 'phases': phases, 'same_ancestry_synthetic_thread_rows': thread_rows})
    task.write_bytes(current)
    print(json.dumps({'outcomes': outcomes}), flush=True)


def main():
    manifest, bundle = selected_files()
    exact(manifest['task'])
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='guard-fixture-') as temporary:
        root = Path(temporary).resolve()
        inventory = copy_fixture(root, manifest, bundle)
        args = [sys.executable, '-B', '-u', str(Path(__file__).resolve()), 'worker', str(root)]
        result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=60, check=False)
        actual = json.loads(result.stdout) if result.returncode == 0 else None
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    receipt = save('guard-size-timing-diagnostic.json', encoded({
        'manifest': ref(STAGE / 'guard-bundle.json'), 'actual_fixture_inventory': inventory,
        'actual_exit': result.returncode, 'actual_stderr': result.stderr, 'results': actual,
        'instrumentation': 'Pass-through timing around all independent snapshots and the actual backend. Original budget, engine, decisions and calls are exercised. Owner dispatches are zero.',
    }))
    print(json.dumps({'receipt': receipt, 'actual': actual, 'stderr': result.stderr[-1200:]}), flush=True)
    assert result.returncode == 0


if __name__ == '__main__':
    if len(sys.argv) == 1:
        main()
    else:
        worker(Path(sys.argv[2]))
