"""Stage and qualify the next selected migration capacity in an isolated store."""

from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
import importlib.util
import json
import subprocess
import sys
import tempfile
import time

import prepare_geometry_capacity as selected


MANAGER, ROOT = selected.MANAGER, selected.ROOT
STAGE = MANAGER / 'task-capacity-sustained'
CONFIG, ENGINE, HELPER, POLICY = selected.CONFIG, selected.ENGINE, selected.HELPER, selected.POLICY
PLAN, TASK, encoded, exact, ref, save, sha = (selected.PLAN, selected.TASK, selected.encoded, selected.exact,
                                            selected.ref, selected.save, selected.sha)
owners, guards, guard_bundle = selected.owners, selected.guards, selected.guard_bundle
OLD_STATE, OLD_INTENT, STATE, INTENT = 10_000_000, 11_000_000, 14_000_000, 15_000_000
FIXED = 1955
TARGET, ACTOR = 'G6-DYNAMICS-IMPL', '/root/migration_manager_g6/dynamics_impl'
REFINED = MANAGER.parent / 'bootstrap-g6/guard-task-shape-r1948-refined'
REFINED_SHA = '4938ee075a6e71927a4e649bb3895b00341866092f83b79af7373433c8581cce'
ENGINE_SHA = 'e5698c32b3d2a3ff88de6e9c6aed04074b9b62fec86862a2c7d097d97b54e3cd'
TIMING_SHA = '1da6c160abf2ac280f89a5c3fd121e07759c2313a3a55e7d450147e89128b324'

selected.STAGE = selected.prior.STAGE = owners.STAGE = guards.STAGE = guard_bundle.STAGE = STAGE
selected.OLD_STATE, selected.OLD_INTENT, selected.STATE, selected.INTENT = OLD_STATE, OLD_INTENT, STATE, INTENT
owners.NEW_STATE, owners.NEW_INTENT = STATE, INTENT


def manifest():
    return json.loads(exact(ref(STAGE / 'candidate-manifest.json')))


def stage():
    current = ref(TASK)
    raw = exact(current)
    task = json.loads(raw)
    assert task['revision'] == FIXED and task['orchestration']['assignments'][TARGET]['state'] == 'active'
    bundle_ref, sizing_test = (ref(REFINED / name) for name in ('candidate-bundle.json', 'synthetic-size-timing.json'))
    assert bundle_ref['sha256'] == REFINED_SHA and sizing_test['sha256'] == TIMING_SHA
    bundle = json.loads(exact(bundle_ref))
    assert bundle['preimage'] == ref(ENGINE)
    engine, = [row['candidate'] for row in bundle['changes'] if row['target'] == ENGINE]
    assert engine['sha256'] == ENGINE_SHA
    exact(engine)
    STAGE.mkdir(exist_ok=True)
    forecast = save('forecast-r1955.json', encoded({
        'task': current, 'plan': ref(PLAN), 'canonical_bytes': len(raw),
        'prior_state_bytes': OLD_STATE, 'prior_intent_bytes': OLD_INTENT,
        'remaining_before_Dynamics_closure': OLD_STATE - len(raw),
        'candidate_state_bytes': STATE, 'candidate_intent_bytes': INTENT,
        'observed_comparables': {
            'Geometry_canonical_event_bytes': 382159, 'Geometry_current_unit_record_bytes': 244248,
            'Dynamics_canonical_event_bytes_through_r1955': 246620,
            'Dynamics_current_unit_record_bytes_through_r1955': 177108,
            'Dynamics_rebind_event_bytes_through_r1955': 65453,
        },
        'source_readiness': ref(MANAGER / 'consistency-frozen-input-inspection-r1954.json'),
        'isolated_same_history_guard_size_evidence': sizing_test,
        'rationale': ('Completing even a clean next extra-complex paper under the retained distinct assignments, proof and reviews exceeds '
                      'the projected post-Dynamics 10M headroom. The measured 14M edition offers room for the queued paper sequence. '
                      'The existing 1M state-to-intent allowance, other Task defaults and all guard and proof bounds are preserved.'),
        'staged_only': True,
    }))
    selected.stage_sources(ROOT / forecast['path'], scope='Sustained', guard_candidate=bundle_ref)
    selected.bind()


def test_readers():
    observed = manifest()
    owners.OLD_POLICY_SHA = observed['old_policy']
    assignment = json.loads(exact(observed['retained_task']))['orchestration']['assignments'][TARGET]
    work = assignment['fit']['writes'][0]
    admission = json.loads(exact(ref(f'{work}/round1/checkpoints/dynamics-implementer-admission-r{FIXED}.json')))
    snapshot = admission['retained_admission']
    assert admission['task'] == observed['task'] and exact(snapshot) == exact(observed['retained_task'])
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='owner-fixture-') as temporary:
        fixture = Path(temporary).resolve()
        existing = owners.selected_tests(fixture)
        read = owners.isolated_owners(fixture / 'current', {**observed, 'retained_task': snapshot},
                                      target=TARGET, actor=ACTOR, prior_state=OLD_STATE,
                                      current_label=f'exact_current_r{FIXED}')
    result = save('owner-tests.json', encoded({'manifest': ref(STAGE / 'candidate-manifest.json'), 'existing_tests': existing,
                  'actual_reader_checks': read, 'exact_active_origin_admission': snapshot,
                  'installed_changes': 0, 'canonical_changes': 0}))
    print(json.dumps(result), flush=True)
    selected.stage_guard('SUSTAINED')


def measure(fixture, engine, owner, revision, label):
    prior_request = guards.owner_request

    def request(root, case):
        source = MANAGER / 'r1954-assignment.reads-attempt1.request.json'
        payload = json.loads(source.read_bytes())
        payload['event']['event_id'] = f'G6-CAPACITY-SUSTAINED-{case}'
        return {'command': 'orchestrate', 'project_root': root, 'tasks_root': root / 'Tasks', 'selector': guards.SELECTOR,
                'expected_revision': revision, 'raw_payload': payload}

    guards.owner_request = request
    try:
        return guards.measure(fixture, engine, owner, label)
    finally:
        guards.owner_request = prior_request


def preview_editions(fixture):
    assert fixture.is_relative_to(STAGE) and fixture.name.startswith('guard-fixture-')
    bundle = json.loads(exact(ref(STAGE / 'guard-bundle.json')))
    sys.path.insert(0, str((fixture / ENGINE).parent))
    import ontology_guards
    from ontology_guard_setup import preview_repair

    assert ontology_guards.ENGINE_SOURCE_SHA256 == manifest()['unchanged_guard']['sha256']
    policy, = [row for row in bundle['companions'] if row['target'] == POLICY]
    previews = []
    for name, edition in bundle['editions'].items():
        preview = preview_repair(fixture, operation_id=edition['operation_id'], changes=guard_bundle.changes(edition))
        guards.install_fixture_edition(fixture, preview)
        previews.append({'edition': name, 'preview_sha256': preview['preview_sha256'], 'files': len(edition['changes'])})
        if name == 'bridge':
            assert (fixture / POLICY).read_bytes() == exact(policy['preimage'])
            owners.put(fixture, POLICY, exact(policy['candidate']))
    for row in bundle['companions']:
        if row['target'] != POLICY:
            owners.put(fixture, row['target'], exact(row['candidate']))
    print(json.dumps(previews), flush=True)


def probe(fixture):
    assert fixture.is_relative_to(STAGE) and fixture.name.startswith('guard-fixture-')
    sys.path.insert(0, str((fixture / ENGINE).parent))
    import ontology_guards as engine
    from project_app_work import owner_read

    assert Path(engine.__file__) == fixture / ENGINE and engine.ENGINE_SOURCE_SHA256 == ENGINE_SHA
    owner = owners.load(fixture / HELPER, 'sustained_selected_guard_owner')
    current = fixture / TASK
    raw = current.read_bytes()
    record = json.loads(raw)
    large, padding = owners.make_larger(owner, record, current.parent, STATE)
    app = SimpleNamespace(root=fixture, package_root=fixture / guards.ONTOLOGY, project_id='sys4ai-the-aether-flow')
    outcomes = []
    for case, data in (('CURRENT', raw), ('CEILING-A', large), ('CEILING-B', large)):
        current.write_bytes(data)
        decision = measure(fixture, engine, owner, record['revision'], case)
        start = time.monotonic()
        actual = owner_read(app, 'task', 'continue', guards.SELECTOR)['continuation']
        assert (actual['revision'], actual['canonical_bytes'], actual['sha256']) == (record['revision'], len(data), sha(data))
        assert 'orchestration' not in actual and current.read_bytes() == data
        outcomes.append({'guard': decision, 'app_reader_seconds': round(time.monotonic() - start, 5)})
    print(json.dumps({'outcomes': outcomes, 'same_history_padding_rows': padding}), flush=True)


def test_guard():
    observed = manifest()
    bundle_ref = ref(STAGE / 'guard-bundle.json')
    bundle = json.loads(exact(bundle_ref))
    assert ref(TASK) == observed['task'] and ref(PLAN) == observed['plan']
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='guard-fixture-') as temporary:
        fixture = Path(temporary).resolve()
        inventory = guards.copy_fixture(fixture, observed, bundle)
        caches = []
        for name in (HELPER, str(Path(HELPER).with_name('orchestration_state.py')),
                     str(Path(HELPER).with_name('native_observations.py')), '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'):
            cached = Path(importlib.util.cache_from_source(str(ROOT / name)))
            if cached.is_file() and not cached.is_symlink():
                loc = ref(cached)
                owners.put(fixture, loc['path'], exact(loc))
                caches.append(loc)
        command = [sys.executable, '-B', '-u', str(Path(__file__).resolve())]
        previews = subprocess.run([*command, 'previews', str(fixture)], cwd=ROOT, capture_output=True, text=True,
                                  timeout=55, check=False)
        actual = None
        if not previews.returncode:
            actual = subprocess.run([*command, 'probe', str(fixture)], cwd=ROOT, capture_output=True, text=True,
                                    timeout=55, check=False)
    assert ref(TASK) == observed['task'] and ref(PLAN) == observed['plan']
    result = save('guard-and-app-tests.json', encoded({
        'at': datetime.now(timezone.utc).isoformat(), 'bundle': bundle_ref, 'actual_inventory': inventory,
        'fixture_cached_provider_files': caches,
        'previews': json.loads(previews.stdout) if previews.returncode == 0 else None, 'preview_stderr': previews.stderr,
        'observations': json.loads(actual.stdout) if actual is not None and actual.returncode == 0 else None,
        'actual_stderr': actual.stderr if actual is not None else None,
        'installed_changes': 0, 'canonical_changes': 0, 'fixture_removed': True,
    }))
    print(json.dumps({'receipt': result, 'previews_exit': previews.returncode,
                      'probe_exit': actual.returncode if actual else None}), flush=True)
    assert previews.returncode == 0, previews.stderr
    assert actual is not None and actual.returncode == 0, actual.stderr if actual else 'no probe'
    assert all(item['guard']['status'] == 'conformant' for item in json.loads(actual.stdout)['outcomes'])


if __name__ == '__main__':
    command = sys.argv[1]
    if command in ('previews', 'probe'):
        {'previews': preview_editions, 'probe': probe}[command](Path(sys.argv[2]))
    else:
        {'stage': stage, 'readers': test_readers, 'verify': test_guard}[command]()
