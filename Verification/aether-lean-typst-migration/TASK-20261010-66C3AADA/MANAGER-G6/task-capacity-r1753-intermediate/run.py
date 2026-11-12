"""Stage and test the finite intermediate migration Task capacity edition."""

from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
import json
import subprocess
import sys
import tempfile
import time


STAGE = Path(__file__).resolve().parent
PREVIOUS = STAGE.parent / 'task-capacity-r1751'
sys.path.insert(0, str(PREVIOUS))
import guard_bundle as guard_stage
import prepare as source_stage
import verify_guards as guards
import verify_owners as owners
from prepare import ADAPTER, APP, CONTRACT, HELPER, INSTALLER, MANAGER, PLAN, POLICY, ROOT, TASK, TEST, encoded, exact, ref, sha


STATE_MAX = 9_500_000
INTENT_MAX = 10_500_000
REVISION = 1753
TASK_SHA = '18a8ad739b7eb22275c922f867b09c7e2b478b57c4faf43e3aeb1c7d2a2b13b2'
CONFIG = guard_stage.CONFIG
ENGINE = guard_stage.ENGINE
SELECTOR = guards.SELECTOR

source_stage.STAGE = guard_stage.STAGE = guards.STAGE = owners.STAGE = STAGE
owners.NEW_STATE, owners.NEW_INTENT = STATE_MAX, INTENT_MAX
save = source_stage.save


def stage_owner():
    past = json.loads((PREVIOUS / 'candidate-manifest.json').read_bytes())
    timing = ref(PREVIOUS / 'guard-size-timing-diagnostic.json')
    refusal = ref(PREVIOUS / 'staged-guard-and-app-decisions.json')
    assert timing['sha256'] == '25a1443951bc0d439d531f3e2349ecfd49f9e6439deae2c760385368b29e9ca3'
    assert refusal['sha256'] == 'c4d4f95fe1c6b62cca4e6193a27eb182801cd360ba7eb7e3fac4e5a3d406b125'
    current = ref(TASK)
    assert current['sha256'] == TASK_SHA
    raw = exact(current)
    state = json.loads(raw)
    assert state['revision'] == REVISION
    assert state['orchestration']['assignments'][owners.TARGET]['state'] == 'completed'
    snapshot = save('task-r1753.json', raw)
    forecast = ref(MANAGER / 'native-proof-memory-r1697/foundations-task-capacity-forecast-r1751.json')
    high_foundations = json.loads(exact(forecast))['projected_foundations_completion_bytes'][1]
    high_geometry = 900_000
    assert high_foundations + high_geometry == 9_046_439 < STATE_MAX
    sizing = save('sizing.json', encoded({
        'at': datetime.now(timezone.utc).isoformat(), 'task': current, 'snapshot': snapshot,
        'foundations_forecast': forecast, 'geometry_high_observed_comparable_bytes': high_geometry,
        'combined_high_bytes': high_foundations + high_geometry, 'state_max_bytes': STATE_MAX, 'intent_max_bytes': INTENT_MAX,
        'full_guard_timing': timing, 'retained_14m_guard_refusal': refusal,
        'scope': 'The finite intermediate edition covers the projected remaining Foundations work and the next original Geometry unit. Keep the complete original plan, canonical history and subsequent scope.',
    }))
    previous = {(row['target'], row['edition']): row for row in past['changes']}
    policy = json.loads(exact(previous[POLICY, 'final']['preimage']))
    policy['exceptions'][0].update(state_max_bytes=STATE_MAX, intent_max_bytes=INTENT_MAX)
    policy_bytes = encoded(policy)
    policy_sha = sha(policy_bytes)
    replace = source_stage.replace_once
    old_helper = exact(previous[HELPER, 'final']['candidate']).decode()
    helper = replace(old_helper, past['successor_policy'], policy_sha).encode()
    helper_sha = sha(helper)
    old_adapter = exact(previous[ADAPTER, 'final']['candidate']).decode()
    adapter = replace(replace(old_adapter, past['successor_policy'], policy_sha), past['final_helper'], helper_sha)
    digest = lambda text: source_stage.profiles_digest(source_stage.profiles(text))
    editions = {
        (POLICY, 'final'): policy_bytes,
        (HELPER, 'bridge'): replace(exact(previous[HELPER, 'bridge']['candidate']).decode(), past['successor_policy'], policy_sha).encode(),
        (HELPER, 'final'): helper,
        (ADAPTER, 'final'): adapter.encode(),
        (INSTALLER, 'final'): replace(exact(previous[INSTALLER, 'final']['candidate']).decode(), digest(old_adapter), digest(adapter)).encode(),
    }
    app = exact(previous[APP, 'final']['candidate']).decode()
    editions[APP, 'final'] = replace(replace(app, past['successor_policy'], policy_sha), past['final_helper'], helper_sha).encode()
    doc = exact(previous[CONTRACT, 'final']['candidate']).decode()
    doc = replace(doc, 'after the revision 1751 estimate', 'for the measured intermediate workload')
    editions[CONTRACT, 'final'] = replace(replace(doc, '14,000,000 canonical', '9,500,000 canonical'),
                                          '15,000,000 intent', '10,500,000 intent').encode()
    tests = exact(previous[TEST, 'final']['candidate']).decode()
    assert tests.count('14000000') == tests.count('15000000') == 2
    editions[TEST, 'final'] = tests.replace('14000000', str(STATE_MAX)).replace('15000000', str(INTENT_MAX)).encode()
    assert set(editions) == set(previous)
    changes = []
    for (path, edition), candidate in editions.items():
        preimage = previous[path, edition]['preimage']
        old = exact(preimage)
        assert (ROOT / path).read_bytes() == old
        if path.endswith('.py'):
            compile(candidate, path, 'exec')
        changed = save(f'{edition}/{path}', candidate)
        diff = guard_stage.render_diff(path, old, candidate)
        changes.append({'target': path, 'edition': edition, 'candidate': changed, 'preimage': preimage,
                        'diff': save(f'diffs/{len(changes):02}.diff', diff.encode())})
    for edition in ('bridge', 'final'):
        support = [source_stage.OTHER_POLICY, f'{source_stage.SKILL}/scripts/orchestration_state.py',
                   f'{source_stage.SKILL}/scripts/native_observations.py', f'{source_stage.SKILL}/tests/test_task_capacity_exception.py']
        for path in support:
            save(f'{edition}/{path}', (ROOT / path).read_bytes())
    save('bridge/' + POLICY, (ROOT / POLICY).read_bytes())
    for item in past['installed_preimages']:
        exact(item)
    out = save('candidate-manifest.json', encoded({
        **past, 'status': 'intermediate_selected_capacity_staged', 'task': current, 'current_snapshot': snapshot,
        'sizing': sizing, 'preparer': ref(Path(__file__)), 'changes': changes, 'successor_policy': policy_sha,
        'final_helper': helper_sha, 'new_limits': [STATE_MAX, INTENT_MAX],
        'prior_larger_candidate': ref(PREVIOUS / 'candidate-manifest.json'),
    }))
    print(json.dumps(out), flush=True)


def test_owner():
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    assert exact(manifest['task']) == exact(manifest['current_snapshot'])
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='owner-fixture-') as scratch:
        root = Path(scratch).resolve()
        selected = owners.selected_tests(root)
        fixture = root / 'current'
        result = owners.isolated_owners(fixture, manifest)
        target = fixture / TASK
        target.write_bytes(exact(manifest['current_snapshot']))
        owner = owners.load(fixture / HELPER, 'selected_intermediate_current_owner')
        actual, text = owner.read_task_json(target.parent)
        assert owner.validate_state_shape(actual, target.parent, text) == [] and actual['revision'] == REVISION
        assert text.encode() == exact(manifest['current_snapshot']) and owner.state_capacity(actual, target.parent) == STATE_MAX
        source = owners.load(fixture / owners.SOURCE_RECORDS, 'selected_intermediate_current_source')
        binding = {'task_path': TASK, 'assignment': owners.TARGET, 'actor': '/root/migration_manager_g6/foundations_integration_targets',
                   'execution': 'EXEC-LEAN-TYPST-20261010', 'generation': 6}
        assert source.task_record(binding) == actual
        assert source.task_record(binding, manifest['retained_task'])['revision'] == 1751
    out = save('owner-tests.json', encoded({
        'status': 'passed_isolated_existing_and_current_capacity_consumers', 'manifest': ref(STAGE / 'candidate-manifest.json'),
        'actual_selected_tests': selected, 'outcomes': result, 'exact_r1753_direct_owner_and_formal_reads': manifest['current_snapshot'],
        'retained_r1751_proof_owner_preserved': manifest['retained_task'], 'installed_changes': 0, 'canonical_changes': 0,
    }))
    print(json.dumps(out), flush=True)


def stage_guard():
    manifest, tests = guard_stage.inputs()
    original = (ROOT / CONFIG).read_bytes()
    cfg = json.loads(original)
    selected = cfg['profiles']['guards']
    assert selected['enabled'] is True
    old_adapters = json.loads(exact(selected['adapters']))
    old_bootstrap = json.loads(exact(selected['bootstrap']))
    assert old_bootstrap['engine'] == ref(ENGINE)
    pre_helper = (ROOT / HELPER).read_bytes()
    previous_helper, previous_config = pre_helper, original
    verification = save('guard-verification-input.json', encoded({
        'status': 'verified_exact_selected_owner_inputs', 'actual_owner_tests': tests,
        'manifest': ref(STAGE / 'candidate-manifest.json'), 'unchanged_guard': ref(ENGINE),
    }))
    editions = {}
    for edition in ('bridge', 'final'):
        operation = f'ONTGUARD-AETHER-CAPACITY-R1753-INTERMEDIATE-{edition.upper()}-G6'
        rows = []

        def change(path, raw, prior):
            candidate = save(f'guard-editions/{edition}/{path}', raw)
            before = save(f'guard-preimages/{edition}/{path}', prior) if prior is not None else None
            rows.append({'path': path, 'expected_sha256': sha(prior) if prior is not None else None,
                         'sha256': candidate['sha256'], 'candidate': candidate, 'preimage': before})
            return {'path': path, 'sha256': candidate['sha256']}

        helper = exact(next(row['candidate'] for row in manifest['changes']
                            if row['target'] == HELPER and row['edition'] == edition))
        change(HELPER, helper, previous_helper)
        adapters = json.loads(encoded(old_adapters))
        rows_to_update = [row for family in adapters['families'].values() for row in family if row['path'] == HELPER]
        assert len(rows_to_update) == 1 and rows_to_update[0]['sha256'] == sha(pre_helper)
        rows_to_update[0]['sha256'] = sha(helper)
        adapter = change(f'{guard_stage.CONTROL}/{operation}-adapters.json', guard_stage.config_bytes(adapters), None)
        bootstrap = {**old_bootstrap, 'operation_id': operation, 'adapters': adapter, 'verification': verification}
        boot = change(f'{guard_stage.CONTROL}/{operation}-bootstrap.json', guard_stage.config_bytes(bootstrap), None)
        updated = json.loads(original)
        updated['profiles']['guards'].update(adapters=adapter, bootstrap=boot)
        config = guard_stage.config_bytes(updated)
        change(CONFIG, config, previous_config)
        patch = ''.join(guard_stage.render_diff(row['path'], exact(row['preimage']) if row['preimage'] else None,
                                               exact(row['candidate'])) for row in rows)
        editions[edition] = {'operation_id': operation, 'changes': rows,
                             'patch': save(f'guard-editions/{edition}.diff', patch.encode())}
        previous_helper, previous_config = helper, config
    companions = [row for row in manifest['changes'] if row['target'] != HELPER]
    companion_patch = save('companions.diff', ''.join(guard_stage.render_diff(row['target'], exact(row['preimage']),
                                                                           exact(row['candidate'])) for row in companions).encode())
    out = save('guard-bundle.json', encoded({
        'status': 'exact_ordinary_guard_and_companion_editions_staged', 'manifest': ref(STAGE / 'candidate-manifest.json'),
        'task_boundary': manifest['task'], 'plan_boundary': manifest['plan'], 'guard_verification_input': verification,
        'editions': editions, 'companions': companions, 'companions_patch': companion_patch, 'order': manifest['order'],
    }))
    print(json.dumps(out), flush=True)


def request(root, label):
    value = original_request(root, label)
    value['expected_revision'] = REVISION
    return value


original_request = guards.owner_request
guards.owner_request = request


def fixture_worker(root):
    assert root.is_relative_to(STAGE) and root.name.startswith('guard-fixture-')
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    bundle = json.loads((STAGE / 'guard-bundle.json').read_bytes())
    sys.path.insert(0, str((root / ENGINE).parent))
    import ontology_guards as guard
    from ontology_guard_setup import preview_repair
    from project_app_work import owner_read

    assert Path(guard.__file__) == root / ENGINE and guard.ENGINE_SOURCE_SHA256 == ref(ENGINE)['sha256']
    policy_row = next(row for row in bundle['companions'] if row['target'] == POLICY)
    previews = []
    for name in ('bridge', 'final'):
        edition = bundle['editions'][name]
        preview = preview_repair(root, operation_id=edition['operation_id'], changes=guard_stage.changes(edition))
        guards.install_fixture_edition(root, preview)
        previews.append({'edition': name, 'preview_sha256': preview['preview_sha256']})
        if name == 'bridge':
            assert (root / POLICY).read_bytes() == exact(policy_row['preimage'])
            owners.put(root, POLICY, exact(policy_row['candidate']))
    for row in bundle['companions']:
        if row['target'] != POLICY:
            owners.put(root, row['target'], exact(row['candidate']))
    assert sha((root / HELPER).read_bytes()) == manifest['final_helper']
    owner = owners.load(root / HELPER, 'selected_intermediate_fixture_guard_owner')
    path = root / TASK
    initial = path.read_bytes()
    large, _ = owners.make_larger(owner, json.loads(initial), path.parent, STATE_MAX)
    reader = SimpleNamespace(root=root, package_root=root / guards.ONTOLOGY, project_id='sys4ai-the-aether-flow')
    rows = []
    for label, raw in [('CURRENT1753', initial), ('CEILING9500000A', large), ('CEILING9500000B', large)]:
        path.write_bytes(raw)
        measured = guards.measure(root, guard, owner, label)
        start = time.monotonic()
        value = owner_read(reader, 'task', 'continue', SELECTOR)['continuation']
        assert value['canonical_bytes'] == len(raw) and value['sha256'] == sha(raw) and value['revision'] == REVISION
        assert 'orchestration' not in value and path.read_bytes() == raw
        rows.append({'guard': measured, 'app': {'status': 'current', 'canonical_sha256': value['sha256'],
                                                'canonical_bytes': value['canonical_bytes'], 'seconds': round(time.monotonic() - start, 5)}})
    path.write_bytes(initial)
    print(json.dumps({'actual_fixture_previews': previews, 'observations': rows}), flush=True)


def test_guard():
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    bundle = json.loads((STAGE / 'guard-bundle.json').read_bytes())
    guards.live_measure()
    guard_stage.live_preview()
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='guard-fixture-') as scratch:
        root = Path(scratch).resolve()
        inventory = guards.copy_fixture(root, {**manifest, 'retained_task': manifest['current_snapshot']}, bundle)
        command = [sys.executable, '-B', '-u', str(Path(__file__).resolve()), 'fixture-worker', str(root)]
        actual = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=65, check=False)
        data = json.loads(actual.stdout) if actual.returncode == 0 else None
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    observed = save('guard-and-app-tests.json', encoded({
        'at': datetime.now(timezone.utc).isoformat(), 'guard_bundle': ref(STAGE / 'guard-bundle.json'),
        'installed_guard_observation': ref(STAGE / 'live-full-guard-decision.json'), 'actual_fixture_inventory': inventory,
        'actual_fixture_worker_exit': actual.returncode, 'actual_fixture_worker_stderr': actual.stderr,
        'result': data, 'owner_dispatches': 0, 'installed_changes': 0, 'fixture_removed': True,
    }))
    print(json.dumps({'evidence': observed, 'outcomes': data, 'stderr': actual.stderr[-1800:]}), flush=True)
    assert actual.returncode == 0 and all(row['guard']['status'] == 'conformant' for row in data['observations'])


if __name__ == '__main__':
    phase = sys.argv[1]
    if phase == 'stage':
        stage_owner()
        test_owner()
        stage_guard()
    elif phase == 'test-guard':
        test_guard()
    elif phase == 'fixture-worker':
        fixture_worker(Path(sys.argv[2]))
    else:
        raise ValueError(phase)
