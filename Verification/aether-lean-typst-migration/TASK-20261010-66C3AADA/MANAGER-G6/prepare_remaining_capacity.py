"""Stage the selected remaining migration capacity and test ordinary owner paths."""

from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace

import prepare_geometry_capacity as selected
import prepare_sustained_capacity as shared


MANAGER, ROOT = selected.MANAGER, selected.ROOT
STAGE = MANAGER / 'task-capacity-remaining'
BOOTSTRAP = MANAGER.parent / 'bootstrap-g6/guard-capacity-fresh-snapshots-v2'
ENGINE, HELPER, POLICY, TASK, PLAN = selected.ENGINE, selected.HELPER, selected.POLICY, selected.TASK, selected.PLAN
OLD_STATE, OLD_INTENT, STATE, INTENT = 14_000_000, 15_000_000, 24_000_000, 25_000_000
FIXED, TARGET, ACTOR = 2048, 'G6-RELATIVISTIC-A', '/root/migration_manager_g6/relativistic_a'
ENGINE_SHA = 'd077c018396813c20cf3ec798a8efd18644283a94a0c5cef0692c2397d33d9b2'
EXPECTED = {
    'candidate-manifest.json': '45cbf457a70a0bd870d9ede1d066165b59e22e2f1ba1887a9d7adffcdda349d7',
    'guard-comparison.json': 'b8a88a0068bcc600bc039386c5ad7ed3707f3fb902c65ed35819982761be3c20',
    'guard-unit-regression.json': '54962eae37f2085820f5b5702f1794f91cd8ed8d9fa8e113122afc7fa38b69e2',
}

owners, guards = selected.owners, selected.guards
encoded, exact, ref, save, sha = selected.encoded, selected.exact, selected.ref, selected.save, selected.sha
shared.STAGE = selected.STAGE = selected.prior.STAGE = owners.STAGE = guards.STAGE = selected.guard_bundle.STAGE = STAGE
selected.OLD_STATE, selected.OLD_INTENT, selected.STATE, selected.INTENT = OLD_STATE, OLD_INTENT, STATE, INTENT
owners.NEW_STATE, owners.NEW_INTENT = STATE, INTENT
shared.ENGINE_SHA = ENGINE_SHA


def load(path):
    return json.loads(exact(ref(path)))


def stage():
    task_ref, plan_ref = ref(TASK), ref(PLAN)
    raw = exact(task_ref)
    task = json.loads(raw)
    assert task['revision'] == FIXED and task['orchestration']['assignments'][TARGET]['state'] == 'active'
    evidence = {name: ref(BOOTSTRAP / name) for name in EXPECTED}
    assert {name: row['sha256'] for name, row in evidence.items()} == EXPECTED
    source = json.loads(exact(evidence['candidate-manifest.json']))
    assert source['installed_preimage'] == ref(ENGINE) and source['candidate']['sha256'] == ENGINE_SHA
    exact(source['candidate'])
    STAGE.mkdir(exist_ok=True)
    bridge_input = save('reviewed-engine-binding.json', encoded({
        'preimage': source['installed_preimage'], 'changes': [{'target': ENGINE, 'expected_sha256': source['installed_preimage']['sha256'],
                          'candidate': source['candidate']}], 'director_isolated_evidence': evidence}))
    forecast = save('forecast-r2048.json', encoded({
        'task': task_ref, 'plan': plan_ref, 'canonical_bytes': len(raw),
        'prior_state_bytes': OLD_STATE, 'prior_intent_bytes': OLD_INTENT,
        'current_headroom': OLD_STATE - len(raw), 'candidate_state_bytes': STATE, 'candidate_intent_bytes': INTENT,
        'observed_comparables': {'Dynamics_end_to_end_canonical_growth_estimate': 900_000,
                                 'Consistency_end_to_end_canonical_growth_estimate': 1_100_000,
                                 'largest_observed_G6_compact_event': 76_693,
                                 'remaining_paper_lanes_including_current': 5,
                                 'remaining_non_paper_units': 11, 'non_paper_planning_event_range': [66, 300]},
        'isolated_growth_evidence': evidence['guard-comparison.json'],
        'rationale': ('Selected-only allowance for remaining approved work and accumulated history. Exact five-second guard decision, '
                      '10,000 files and 128 MiB inventory, other Task defaults and all proof and delivery bounds stay in force.'),
        'staged_only': True,
    }))
    selected.stage_sources(ROOT / forecast['path'], scope='Remaining', guard_candidate=bridge_input)
    selected.bind()
    assert ref(TASK) == task_ref and ref(PLAN) == plan_ref


def test_readers():
    manifest = shared.manifest()
    owners.OLD_POLICY_SHA = manifest['old_policy']
    assignment = json.loads(exact(manifest['retained_task']))['orchestration']['assignments'][TARGET]
    work = assignment['fit']['writes'][0]
    admission = load(f'{work}/round1/checkpoints/relativistic-admission-r{FIXED}.json')
    snapshot = admission['retained_admission']
    assert admission['task'] == manifest['task'] and exact(snapshot) == exact(manifest['retained_task'])
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='owner-fixture-') as temporary:
        fixture = Path(temporary).resolve()
        existing = owners.selected_tests(fixture)
        checks = owners.isolated_owners(fixture / 'current', {**manifest, 'retained_task': snapshot},
                                        target=TARGET, actor=ACTOR, prior_state=OLD_STATE, current_label=f'exact_current_r{FIXED}')
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    result = save('owner-tests.json', encoded({'manifest': ref(STAGE / 'candidate-manifest.json'),
                  'existing_tests': existing, 'actual_reader_checks': checks, 'exact_active_origin_admission': snapshot,
                  'installed_changes': 0, 'canonical_changes': 0}))
    print(json.dumps(result), flush=True)
    selected.stage_guard('REMAINING')


def request(root, revision, label, *, assignment=TARGET, actor=ACTOR, status='running'):
    template = load(MANAGER / 'r2047-assignment.inputs-attempt1.request.json')
    event = template['event']
    event.update(event_id=f'G6-CAPACITY-REMAINING-{label}', kind='assignment.observe', data={
        'assignment_id': assignment, 'receipt': {'tool': 'collaboration.list_agents', 'result': {'agents': [
            {'agent_name': actor, 'agent_status': status}]}}, 'changes': []})
    template['response'].update(work_completed=['Observed the selected fixture solver running.'],
                                verification_evidence=['Disposable fixture input only.'],
                                user_response_summary='Record the scoped fixture owner observation.')
    return {'command': 'orchestrate', 'project_root': root, 'tasks_root': root / 'Tasks',
            'selector': guards.SELECTOR, 'expected_revision': revision, 'raw_payload': template}


def measure(root, engine, owner, revision, label, **observed):
    previous = guards.owner_request
    guards.owner_request = lambda selected_root, case: request(selected_root, revision, case, **observed)
    try:
        return guards.measure(root, engine, owner, label)
    finally:
        guards.owner_request = previous


def observed_transaction(fixture, owner, before):
    command = [sys.executable, '-B', str(fixture / HELPER), '--project-root', str(fixture), '--format', 'json',
               'orchestrate', guards.SELECTOR, '--expected-revision', str(before['revision']), '--payload-file', '-']
    payload = request(fixture, before['revision'], 'DISPATCH')['raw_payload']
    started = time.monotonic()
    result = subprocess.run(command, cwd=fixture, input=encoded(payload), capture_output=True, timeout=60, check=False)
    assert result.returncode == 0 and not result.stderr, (result.stdout[-3000:], result.stderr[-3000:])
    observed = json.loads(result.stdout)
    guard = observed['ontology_guard']
    assert observed['status'] == 'recorded' and guard['semantic_status'] == 'conformant' and guard['lock_rechecked']
    assert guard['evaluation_budget_seconds'] == 5 and guard['evaluation_seconds'] < 5
    current, text = owner.read_task_json((fixture / TASK).parent)
    assert current['revision'] == before['revision'] + 1 and current['orchestration']['events'][:-1] == before['orchestration']['events']
    event = current['orchestration']['events'][-1]
    assert all(event[k] == v for k, v in payload['event'].items())
    assert not owner.validate_state_shape(current, (fixture / TASK).parent, text)
    assert list((fixture / 'Tasks/.tmp').glob('*.json')) == []
    return {'actual_guard': guard, 'revision': current['revision'], 'canonical_bytes': len(text.encode()),
            'canonical_sha256': sha(text.encode()), 'seconds': round(time.monotonic() - started, 5), 'owner_dispatches': 1}


def test_intent(fixture, owner, before, current):
    folder = (fixture / TASK).parent
    path = fixture / 'Tasks/.tmp' / (owner.new_operation_id() + '.json')
    post = owner.task_json_text(current, folder).encode()
    event = current['orchestration']['events'][-1]
    intent = {'schema_version': 2, 'kind': 'response_transaction', 'command': 'orchestrate',
              'task_id': before['task_id'], 'actor': event['actor'], 'execution_id': event['execution_id'],
              'generation': event['generation'], 'event_id': event['event_id'], 'event_sha256': event['sha256'],
              'expected_revision': before['revision'], 'planned_state': current, 'post_state_sha256': sha(post),
              'response_content': ''}
    assert owner.intent_capacity(intent, folder) == INTENT
    empty = owner.transaction_intent_text(intent, folder)
    intent['response_content'] = 'x' * (INTENT - len(empty.encode()))
    exact_intent = owner.transaction_intent_text(intent, folder).encode()
    assert len(exact_intent) == INTENT
    path.write_bytes(exact_intent)
    reopened, text = owner.read_transaction_intent(path, fixture / 'Tasks')
    assert reopened == intent and text.encode() == exact_intent
    path.write_bytes(exact_intent + b' ')
    owners.refusal('JSON_TOO_LARGE', owner.TaskError, owner.read_transaction_intent, path, fixture / 'Tasks')
    intent['response_content'] += 'x'
    owners.refusal('ORCH_INTENT_LIMIT', owner.TaskError, owner.transaction_intent_text, intent, folder)
    path.unlink()
    return {'selected_intent_max_bytes': INTENT, 'exact_ceiling_reopened': True, 'one_over_read_and_write_refused': True}


def probe(fixture):
    assert fixture.is_relative_to(STAGE) and fixture.name.startswith('guard-fixture-')
    sys.path.insert(0, str((fixture / ENGINE).parent))
    import ontology_guards as engine
    from project_app_work import owner_read

    assert engine.ENGINE_SOURCE_SHA256 == ENGINE_SHA
    owner = owners.load(fixture / HELPER, 'remaining_selected_guard_owner')
    path = fixture / TASK
    raw = path.read_bytes()
    initial = json.loads(raw)
    large, padded = owners.make_larger(owner, initial, path.parent, STATE)
    app = SimpleNamespace(root=fixture, package_root=fixture / guards.ONTOLOGY, project_id='sys4ai-the-aether-flow')
    observations = []
    for label, data in (('CURRENT', raw), ('CEILING-A', large), ('CEILING-B', large)):
        path.write_bytes(data)
        decision = measure(fixture, engine, owner, initial['revision'], label)
        assert decision['status'] == 'conformant', decision
        started = time.monotonic()
        actual = owner_read(app, 'task', 'continue', guards.SELECTOR)['continuation']
        assert (actual['revision'], actual['canonical_bytes'], actual['sha256']) == (initial['revision'], len(data), sha(data))
        assert 'orchestration' not in actual and path.read_bytes() == data
        observations.append({'guard': decision, 'app_reader_seconds': round(time.monotonic() - started, 5)})
    path.write_bytes(raw)
    transaction = observed_transaction(fixture, owner, initial)
    final, _ = owner.read_task_json(path.parent)
    intent = test_intent(fixture, owner, initial, final)
    print(json.dumps({'outcomes': observations, 'same_history_padding_rows': padded,
                      'actual_ordinary_owner_transaction': transaction, 'intent_bounds': intent}), flush=True)


def test_guard():
    manifest = shared.manifest()
    bundle_ref = ref(STAGE / 'guard-bundle.json')
    bundle = json.loads(exact(bundle_ref))
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='guard-fixture-') as temporary:
        fixture = Path(temporary).resolve()
        inventory = guards.copy_fixture(fixture, manifest, bundle)
        caches = []
        for name in (HELPER, str(Path(HELPER).with_name('orchestration_state.py')),
                     str(Path(HELPER).with_name('native_observations.py')), '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'):
            cached = Path(importlib.util.cache_from_source(str(ROOT / name)))
            if cached.is_file() and not cached.is_symlink():
                loc = ref(cached)
                owners.put(fixture, loc['path'], exact(loc))
                caches.append(loc)
        command = [sys.executable, '-B', '-u', str(Path(__file__).resolve())]
        preview = subprocess.run([*command, 'previews', str(fixture)], cwd=ROOT, capture_output=True, text=True, timeout=60, check=False)
        actual = None if preview.returncode else subprocess.run([*command, 'probe', str(fixture)], cwd=ROOT,
                          capture_output=True, text=True, timeout=120, check=False)
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    success = actual is not None and not actual.returncode
    name = 'guard-and-app-tests.json' if success else f'guard-and-app-test-refusal-{time.time_ns()}.json'
    saved = save(name, encoded({'bundle': bundle_ref, 'actual_inventory': inventory, 'fixture_cached_provider_files': caches,
                  'previews': json.loads(preview.stdout) if not preview.returncode else None, 'preview_stderr': preview.stderr,
                  'observations': json.loads(actual.stdout) if success else None, 'actual_stderr': actual.stderr if actual else None,
                  'installed_changes': 0, 'canonical_changes': 0, 'fixture_removed': True,
                  'independent_growth_measurement': ref(BOOTSTRAP / 'guard-comparison.json')}))
    print(json.dumps({'receipt': saved, 'previews_exit': preview.returncode, 'probe_exit': actual.returncode if actual else None}), flush=True)
    assert not preview.returncode, preview.stderr
    assert success, actual.stderr if actual else 'No probe'


if __name__ == '__main__':
    operation, *args = sys.argv[1:]
    if operation in ('previews', 'probe'):
        {'previews': shared.preview_editions, 'probe': probe}[operation](Path(args[0]))
    else:
        {'stage': stage, 'readers': test_readers, 'verify': test_guard}[operation]()
