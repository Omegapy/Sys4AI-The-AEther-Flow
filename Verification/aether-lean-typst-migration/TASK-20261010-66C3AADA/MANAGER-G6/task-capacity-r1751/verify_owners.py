"""Verify staged owner limits and companion readers in isolated fixtures."""

from copy import deepcopy
from pathlib import Path
import importlib.util
import json
import os
import resource
import shutil
import subprocess
import sys
import tempfile
import time

from prepare import (ADAPTER, APP, HELPER, INSTALLER, MANAGER, NEW_INTENT, NEW_STATE,
                     OLD_POLICY_SHA, OTHER_POLICY, PLAN, POLICY, ROOT, SKILL, STAGE,
                     TASK, TEST, encoded, exact, ref, save, sha)


SOURCE_RECORDS = 'tools/physics/source_records.py'
PROJECT = 'project.json'
TARGET = 'G6-FOUNDATIONS-INTEGRATION-TARGETS'


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def put(root, relative, raw):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return path


def read_manifest():
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    for row in manifest['changes']:
        assert (ROOT / row['target']).read_bytes() == exact(row['preimage']), row['target']
        exact(row['candidate'])
    for row in manifest['installed_preimages']:
        exact(row)
    assert exact(manifest['retained_task']) == exact(manifest['task'])
    exact(manifest['plan'])
    return manifest


def make_larger(owner, original, folder, target):
    state = deepcopy(original)
    stamp = state['created_at']
    threads = list(state['thread_refs'])

    def entry(index):
        return {'thread_id': f'isolated-capacity-r1751-{index:06}', 'title': 'z' * 180,
                'first_seen_at': stamp, 'last_seen_at': stamp}

    first = len(owner.task_json_encoding(owner.canonical_state(state)).encode())
    state['thread_refs'] = [*threads, entry(0)]
    one = len(owner.task_json_encoding(owner.canonical_state(state)).encode())
    state['thread_refs'].append(entry(1))
    two = len(owner.task_json_encoding(owner.canonical_state(state)).encode())
    count = 1 + (target - one) // (two - one)
    assert target > first and 2 <= count < 100_000
    state['thread_refs'] = [*threads, *(entry(index) for index in range(count))]
    remaining = target - len(owner.task_json_encoding(owner.canonical_state(state)).encode())
    assert 0 <= remaining <= 320
    state['thread_refs'][-1]['title'] += 'x' * remaining
    canonical = owner.canonical_state(state)
    raw = owner.task_json_text(canonical, folder).encode()
    assert len(raw) == target and canonical['orchestration'] == original['orchestration']
    return raw, count


def refusal(code, error, operation, *args):
    try:
        operation(*args)
    except error as exc:
        actual = getattr(exc, 'code', str(exc))
        assert actual == code, (actual, code)
        return actual
    raise AssertionError(f'Expected {code}')


def selected_tests(root):
    snapshot = MANAGER.parent / 'MANAGER-G5/admitted-revision268.json'
    assert ref(snapshot)['sha256'] == '3bad129365c22e48a92692344b8bdeb6d1639334b8446caebf84c1c33385e08d'
    legacy = root / 'legacy'
    shutil.copytree(MANAGER.parent / 'MANAGER-G5/capacity-r1484-proposal/legacy-fixture', legacy)
    tests = [
        (TEST, {'AETHER_MIGRATION_CAPACITY_SNAPSHOT': str(snapshot), 'AETHER_CAPACITY_SCRATCH': str(root)}),
        (f'{SKILL}/tests/test_task_capacity_exception.py', {'AETHER_CAPACITY_EVIDENCE': str(legacy)}),
    ]
    rows = []
    for name, overrides in tests:
        argv = [sys.executable, '-B', str(STAGE / 'final' / name)]
        start = time.monotonic()
        run = subprocess.run(argv, cwd=ROOT, env={**os.environ, **overrides}, capture_output=True, text=True,
                             timeout=300, check=False)
        rows.append({'test': name, 'argv': argv, 'exit': run.returncode, 'stdout': run.stdout, 'stderr': run.stderr,
                     'seconds': round(time.monotonic() - start, 5)})
        if run.returncode:
            save('existing-test-failure.json', encoded(rows))
            raise AssertionError(run.stderr[-4000:])
    return rows


def isolated_owners(root, manifest, *, target=None, actor=None, prior_state=8_000_000, current_label='exact_current_r1751'):
    target = target or TARGET
    actor = actor or '/root/migration_manager_g6/foundations_integration_targets'
    raw = exact(manifest['retained_task'])
    state = json.loads(raw)
    task = put(root, TASK, raw)
    put(root, PROJECT, (ROOT / PROJECT).read_bytes())
    provider_files = ['.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                      '.agents/skills/collaborate/scripts/collaboration_store.py',
                      SOURCE_RECORDS]
    for name in provider_files:
        put(root, name, (ROOT / name).read_bytes())
    for name in (HELPER, POLICY, OTHER_POLICY, ADAPTER, INSTALLER, APP,
                 f'{SKILL}/scripts/orchestration_state.py', f'{SKILL}/scripts/native_observations.py'):
        put(root, name, (STAGE / 'final' / name).read_bytes())
    fixture_retained = manifest['retained_task']
    put(root, fixture_retained['path'], raw)
    selected = json.loads((root / POLICY).read_bytes())['exceptions'][0]
    predecessor = selected['successor']['predecessor']
    predecessor_raw = exact(predecessor)
    put(root, predecessor['path'], predecessor_raw)
    formal_scope = root / state['orchestration']['assignments'][target]['fit']['writes'][0]
    assert formal_scope.is_dir()

    owner = load(root / HELPER, 'capacity_final_1751')
    bridge = load(STAGE / 'bridge' / HELPER, 'capacity_bridge_1751')
    installer = load(root / INSTALLER, 'capacity_install_1751')
    sys.path.insert(0, str((root / ADAPTER).parent))
    collab = __import__('collaboration_task')
    source = load(root / SOURCE_RECORDS, 'capacity_formal_source_records_1751')
    assert Path(collab.__file__) == root / ADAPTER
    assert source.ROOT == root and sha((root / SOURCE_RECORDS).read_bytes()) == ref(SOURCE_RECORDS)['sha256']
    assert installer.owner_profiles((root / ADAPTER).read_bytes()) == collab.OWNER_PROFILES
    provider, _ = collab.provider_profile(root)
    assert provider == 'current'
    app = json.loads((root / APP).read_bytes())['owners']['task']
    assert all(sha((root / name).read_bytes()) == digest for name, digest in app['files'].items()
               if name in (HELPER, POLICY, OTHER_POLICY, f'{SKILL}/scripts/orchestration_state.py', f'{SKILL}/scripts/native_observations.py'))
    assert app['files'][HELPER] == manifest['final_helper'] and app['files'][POLICY] == manifest['successor_policy']

    binding = {'task_path': TASK, 'assignment': target, 'actor': actor,
               'execution': 'EXEC-LEAN-TYPST-20261010', 'generation': 6}
    rows = []
    large, threads = make_larger(owner, state, task.parent, NEW_STATE)
    for label, material in [(current_label, raw), ('same_history_at_selected_ceiling', large)]:
        task.write_bytes(material)
        start = time.monotonic()
        actual, text = owner.read_task_json(task.parent)
        assert text.encode() == material and owner.validate_state_shape(actual, task.parent, text) == []
        assert owner.task_json_text(owner.canonical_state(actual), task.parent).encode() == material
        current_owner = collab.task_module(root)
        assert current_owner.state_capacity(actual, task.parent) == NEW_STATE
        assert current_owner.validate_state_shape(actual, task.parent, text) == []
        assert current_owner.validate_state_shape(actual, task.parent, text) == []
        assert current_owner.retained_task_verifications(actual, task.parent) is not None
        assert source.task_record(binding) == actual
        assert source.task_record(binding, fixture_retained) == state
        assert source.retained_scope(binding, fixture_retained) == formal_scope
        rows.append({'case': label, 'bytes': len(material), 'sha256': sha(material), 'seconds': round(time.monotonic() - start, 5),
                     'same_orchestration': actual['orchestration'] == state['orchestration'],
                     'added_test_thread_rows': threads if material is large else 0,
                     'actual_current_provider_and_formal_reads': True})

    task.write_bytes(large + b' ')
    assert refusal('JSON_TOO_LARGE', owner.TaskError, owner.read_task_json, task.parent) == 'JSON_TOO_LARGE'
    refusal('bounded_task_size', source.RecordError, source.task_record, binding)
    task.write_bytes(raw)
    assert bridge.state_capacity(state, task.parent) == prior_state
    bridge_path = Path(bridge.__file__).resolve()
    assert sha((bridge_path.parents[1] / 'assets' / Path(POLICY).name).read_bytes()) == OLD_POLICY_SHA
    transition = root / 'bridge-fixture' / SKILL
    (transition / 'scripts').mkdir(parents=True)
    bridge.__file__ = str(transition / 'scripts/task_state.py')
    bridge_asset = put(transition, 'assets/' + Path(POLICY).name, (root / POLICY).read_bytes())
    assert bridge.state_capacity(state, task.parent) == NEW_STATE
    bridge_asset.write_bytes(bridge_asset.read_bytes() + b' ')
    refusal('TASK_CAPACITY_POLICY', bridge.TaskError, bridge.capacity_policy, task.parent)
    good_policy = (root / POLICY).read_bytes()
    (root / POLICY).write_bytes((STAGE / 'bridge' / POLICY).read_bytes())
    refusal('TASK_CAPACITY_POLICY', owner.TaskError, owner.capacity_policy, task.parent)
    (root / POLICY).write_bytes(good_policy)
    altered = deepcopy(state)
    altered['orchestration']['events'][0]['event_id'] += '-fixture'
    refusal('TASK_CAPACITY_ANCESTRY', owner.TaskError, owner.state_capacity, altered, task.parent)
    assert json.loads(good_policy)['exceptions'][0]['intent_max_bytes'] == NEW_INTENT
    put(root, predecessor['path'], predecessor_raw + b' ')
    refusal('TASK_CAPACITY_PREIMAGE', current_owner.TaskError, current_owner.retained_task_verifications, state, task.parent)
    put(root, predecessor['path'], predecessor_raw)
    return {'verified': rows, 'above_limit_state_refused': True, 'bridge_old_new_only': True,
            'changed_ancestry_and_predecessor_refused': True, 'current_provider': provider,
            'app_owner_pins': {HELPER: app['files'][HELPER], POLICY: app['files'][POLICY]}}


def main():
    manifest = read_manifest()
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='owner-fixture-') as temporary:
        root = Path(temporary).resolve()
        existing = selected_tests(root)
        verified = isolated_owners(root / 'current', manifest)
    assert exact(manifest['task']) == exact(manifest['retained_task'])
    exact(manifest['plan'])
    result = save('owner-tests.json', encoded({
        'status': 'passed_isolated_existing_and_current_capacity_consumers',
        'manifest': ref(STAGE / 'candidate-manifest.json'), 'actual_selected_tests': existing, 'outcomes': verified,
        'max_process_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'installed_changes': 0, 'canonical_changes': 0,
    }))
    print(json.dumps({'result': result, 'outcomes': verified}), flush=True)


if __name__ == '__main__':
    main()
