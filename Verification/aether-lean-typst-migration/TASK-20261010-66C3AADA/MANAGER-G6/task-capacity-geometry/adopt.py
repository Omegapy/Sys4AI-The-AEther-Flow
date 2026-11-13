"""Apply the reviewed Geometry capacity through the ordinary selected owners."""

from datetime import datetime, timedelta
from pathlib import Path
import hashlib
import json
import os
import stat
import sys
import time
import traceback


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
from ontology_authority import active_managers, read_task, validate_native_observation, within
from ontology_core import atomic_write, load_project, operation_lock, safe_path
from ontology_guard_setup import CONTROL, apply, authorize_setup, preview_repair


ACTOR, ASSIGNMENT = '/root/migration_manager_g6', 'MANAGER-G6'
TASK_ID, EXECUTION = 'TASK-20261010-66C3AADA', 'EXEC-LEAN-TYPST-20261010'
POLICY = f'.agents/skills/agent-task/assets/task-capacity-{TASK_ID}.json'
INSTALLATION = 'control_records/collaboration-installation.json'
REVIEW = STAGE.parents[1] / 'bootstrap-g6/task-capacity-geometry-r1833-director-review.json'
REVIEW_SHA = '12669b0a9714b0985fd6b2e2f46eae4c7d111dbc2d7fdb49349de3ba6ada2f37'
REVIEW_REVISION = 1833
REVIEW_DECISION = 'reviewed_for_ordinary_selected_capacity_adoption_at_compatible_stopped_boundary'
LIMITS = [10_000_000, 11_000_000]
COMPLETED = {'G6-GEOMETRY-A', 'G6-GEOMETRY-B'}


def ref(path):
    path = ROOT / path
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def bound(reference):
    path = safe_path(ROOT, reference['path'])
    assert ref(path) == reference, reference['path']
    return path


def current_digest(path):
    selected = safe_path(ROOT, path, must_exist=False)
    return ref(selected)['sha256'] if selected.exists() else None


def save(name, value):
    path = STAGE / name
    raw = value if isinstance(value, bytes) else (json.dumps(value, indent=2) + '\n').encode()
    with path.open('xb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    return ref(path)


def publish_companion(row):
    target = safe_path(ROOT, row['target'])
    old = bound(row['preimage'])
    new = bound(row['candidate'])
    mode = stat.S_IMODE(target.stat().st_mode)
    atomic_write(ROOT, row['target'], new.read_bytes(), ref(old)['sha256'])
    os.chmod(target, mode)
    installed = ref(target)
    assert installed['sha256'] == row['candidate']['sha256']
    return installed


def main(boundary, native, *, verified_closure=('TASK-017', 17), documentation=None):
    review_ref = ref(REVIEW)
    assert review_ref['sha256'] == REVIEW_SHA
    review = json.loads(bound(review_ref).read_bytes())
    manifest_ref, bundle_ref = (ref(STAGE / name) for name in ('candidate-manifest.json', 'guard-bundle.json'))
    if documentation is None:
        assert review['actor'] == '/root' and review['generation'] == 6 and review['task_revision'] == REVIEW_REVISION
        assert review['decision'] == REVIEW_DECISION
        for name, checksum in review['source_refs'].items():
            bound({'path': name, 'sha256': checksum})
        assert all(review['source_refs'][item['path']] == item['sha256'] for item in (manifest_ref, bundle_ref))
    else:
        assert review['status'] == 'exact_staged_successor_review_passed_at_current_preimages'
        assert review['live_authority_writes'] == 0 and review['capacity'] == dict(zip(('state', 'intent'), LIMITS, strict=True))
        for item in review['reviewed_files'].values():
            bound(item)
        assert all(review['reviewed_files'][Path(item['path']).name] == item for item in (manifest_ref, bundle_ref, documentation))
    manifest, bundle = (json.loads(bound(item).read_bytes()) for item in (manifest_ref, bundle_ref))
    assert bundle['manifest'] == manifest_ref and manifest['revision'] == REVIEW_REVISION
    assert manifest['limits'] == LIMITS
    current = json.loads(bound(boundary).read_bytes())
    task_ref, plan_ref = current['task'], current['plan']
    assert current['revision'] >= manifest['revision']
    if plan_ref != bundle['plan_boundary']:
        completion = json.loads(bound(current['verified_plan_closure']).read_bytes())
        assert completion['plan'] == plan_ref and completion['task'] == task_ref
        assert completion['task_revision'] == current['revision'] and completion['unit'] == verified_closure[0]
        assert completion['units_complete'] == verified_closure[1] and completion['units_total'] == 34
    assert current['compatible_stopped'] is True
    assert set(current['completed']) == COMPLETED
    for reference in current['completed'].values():
        bound(reference)
    assert native['actor_id'] == ACTOR and native['actor_kind'] == 'manager'
    for row in native['native_receipt']['result']['agents']:
        if row['agent_name'] in {'/root', ACTOR}:
            assert row['agent_status'] == 'running'
        else:
            assert isinstance(row['agent_status'], dict) and set(row['agent_status']) == {'completed'}

    bridge, final = (bundle['editions'][name] for name in ('bridge', 'final'))
    companions = bundle['companions']
    if documentation is not None:
        edition = json.loads(bound(documentation).read_bytes())
        assert edition['tested_manifest'] == manifest_ref and edition['historical_14M_15M_section_retained']
        prior, replacement = edition['base_companion'], edition['replacement']
        assert edition['all_non_documentation_companions_unchanged'] and review['documentation_override'] == replacement
        assert prior in companions and all(prior[key] == replacement[key] for key in ('target', 'preimage', 'edition'))
        assert prior['target'] == '.agents/skills/agent-task/references/task-system-contract.md'
        bound(prior['candidate'])
        bound(prior['diff'])
        companions = [replacement if row == prior else row for row in companions]
        assert next(row['sha256'] for row in bridge['changes'] if row['path'].endswith('/ontology_guards.py')) == review['guard_engine_sha256']
    selected = next(row for row in companions if row['target'] == POLICY)
    guard_rows = bridge['changes'] + final['changes']
    derived = [f'{CONTROL}{edition["operation_id"]}-{label}.json' for edition in (bridge, final) for label in ('intent', 'receipt')]
    postimages = {row['path']: row['sha256'] for row in guard_rows}
    postimages.update({row['target']: row['candidate']['sha256'] for row in companions})
    destinations = sorted(set(postimages) | set(derived))
    prior_installation = manifest['current_collaboration_installation']

    def current_authority():
        validate_native_observation(native)
        bound(task_ref)
        bound(plan_ref)
        state, owner = read_task(ROOT, task_ref['path'], expected_sha256=task_ref['sha256'])
        o = state['orchestration']
        manager = o['assignments'][ASSIGNMENT]
        assert (state['revision'], state['status'], o['stage'], o['writer'], o['manager_id'], o['execution_id'], o['generation']) == (
            current['revision'], 'open', 'active', ACTOR, ASSIGNMENT, EXECUTION, 6)
        assert manager['native_id'] == ACTOR and manager['function'] == 'manager' and manager['state'] == 'active' and manager['role_reads']
        assert not owner.orch.unresolved(o, manager=False)
        assert all(o['assignments'][aid]['state'] == 'completed' for aid in current['completed'])
        assert owner.orch.receipt(manager['native_receipt'], launch=True, version=o['version']) == ACTOR
        owner.orch.role(manager['role'], ROOT)
        assert all(any(within(path, scope) for scope in manager['fit']['writes']) for path in destinations)
        for path, _, peer in active_managers(ROOT):
            if path != task_ref['path']:
                assert not any(within(name, scope) or within(scope, name) for name in destinations for scope in peer['fit']['writes'])
        return owner

    def install_guard(edition, name):
        changes = []
        for row in edition['changes']:
            assert current_digest(row['path']) == row['expected_sha256'], row['path']
            changes.append({k: row[k] for k in ('path', 'expected_sha256', 'sha256')} |
                           {'content': bound(row['candidate']).read_text()})
        preview = preview_repair(ROOT, operation_id=edition['operation_id'], changes=changes)
        assert preview['payload']['changes'] == changes
        preview_ref = save(f'{name}-live-preview.json', preview)
        grant = {**native, 'schema_version': 1, 'operation': 'guard-repair', 'preview_sha256': preview['preview_sha256'],
                 'scope': [row['path'] for row in changes], 'reviewed_records': [{k: r[k] for k in ('path', 'expected_sha256', 'sha256')} for r in changes],
                 'task': {**task_ref, 'task_id': TASK_ID, 'execution_id': EXECUTION, 'generation': 6, 'assignment_id': ASSIGNMENT},
                 'project_id': load_project(ROOT, validate=False).project_id, 'config_sha256': current_digest('ontology.yaml')}
        authorize_setup(ROOT, grant, preview)
        grant_ref = save(f'{name}-live-grant.json', grant)
        result = apply(ROOT, preview, grant)
        assert result['status'] == 'complete'
        return {'receipt': ref(f'{CONTROL}{edition["operation_id"]}-receipt.json'), 'preview': preview_ref, 'grant': grant_ref}

    phase = 'preflight'
    start = time.monotonic()
    completed = {}
    try:
        current_authority()
        for item in (manifest['unchanged_guard'], manifest['formal_consumer'], manifest['current_guard_configuration'], prior_installation, bundle['companions_patch']):
            bound(item)
        assert all(current_digest(name) is None for name in derived)
        for row in guard_rows:
            assert ref(bound(row['candidate']))['sha256'] == row['sha256']
            if row['preimage'] is not None:
                assert ref(bound(row['preimage']))['sha256'] == row['expected_sha256']
        for row in companions:
            bound(row['candidate'])
            bound(row['diff'])
            assert current_digest(row['target']) == ref(bound(row['preimage']))['sha256']
        completed['retained_installation'] = save('adoption-installation-preimage.json', bound(prior_installation).read_bytes())
        completed['native_observation'] = save('adoption-native-observation.json', native)

        phase = 'guarded_bridge'
        completed['bridge'] = install_guard(bridge, 'bridge')
        phase = 'selected_policy'
        with operation_lock(ROOT, 'control_records/ontology/publication.lock'):
            current_authority()
            completed['selected_policy'] = publish_companion(selected)

        phase = 'guarded_final'
        current_authority()
        completed['final'] = install_guard(final, 'final')
        phase = 'remaining_exact_companions'
        with operation_lock(ROOT, 'control_records/ontology/publication.lock'):
            owner = current_authority()
            policy = owner.capacity_policy((ROOT / task_ref['path']).parent)
            assert [policy['state_max_bytes'], policy['intent_max_bytes']] == manifest['limits']
            completed['companions'] = [publish_companion(row) for row in companions if row is not selected]

        phase = 'exact_reopen'
        current_authority()
        for name, checksum in postimages.items():
            assert current_digest(name) == checksum, name
        engine_preimage = manifest['unchanged_guard']
        if engine_preimage['path'] in postimages:
            archived, = [row['preimage'] for row in guard_rows if row['path'] == engine_preimage['path']]
            assert archived['sha256'] == engine_preimage['sha256']
            engine_preimage = archived
        for item in (engine_preimage, manifest['formal_consumer'], prior_installation):
            bound(item)
        result = {'status': 'manager_adoption_complete_director_renewal_pending', 'task': task_ref, 'plan': plan_ref,
                  'stopped_boundary': boundary, 'manifest': manifest_ref, 'review': review_ref, 'bundle': bundle_ref,
                  'installed': completed, 'guard_records': [ref(name) for name in derived],
                  'postimages': [ref(name) for name in sorted(postimages)], 'collaboration_installation_pre_renewal': prior_installation,
                  'selected_limits': {'state_bytes': policy['state_max_bytes'], 'intent_bytes': policy['intent_max_bytes']},
                  'seconds': time.monotonic() - start}
        if documentation is not None:
            result['documentation_edition'] = documentation
        print(json.dumps(save('manager-adoption-result.json', result)), flush=True)
    except BaseException as exc:
        error = {'status': 'ordinary_adoption_refused', 'phase': phase, 'error': str(exc), 'type': type(exc).__name__,
                 'traceback': traceback.format_exc(), 'installed': completed, 'actual': [{'path': name, 'sha256': current_digest(name)} for name in destinations],
                 'task': ref(task_ref['path']), 'plan': ref(plan_ref['path']), 'installation': ref(INSTALLATION), 'seconds': time.monotonic() - start}
        print(json.dumps(save('manager-adoption-failure.json', error)), flush=True)
        raise


if __name__ == '__main__':
    selected_boundary = ref(Path(sys.argv[1]).absolute())
    observed = datetime.fromisoformat(sys.argv[2])
    roster = json.load(sys.stdin)
    observation = {'actor_id': ACTOR, 'actor_kind': 'manager', 'observed_at': observed.isoformat(),
                   'expires_at': (observed + timedelta(seconds=300)).isoformat(),
                   'native_receipt': {'tool': 'collaboration.list_agents', 'result': roster}}
    main(selected_boundary, observation)
