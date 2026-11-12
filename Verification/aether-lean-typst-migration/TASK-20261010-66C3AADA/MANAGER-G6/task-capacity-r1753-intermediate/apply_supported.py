"""Apply the exact reviewed selected Task capacity through the normal owners."""

from datetime import datetime, timedelta, timezone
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

ACTOR = '/root/migration_manager_g6'
ASSIGNMENT = 'MANAGER-G6'
TASK_ID = 'TASK-20261010-66C3AADA'
EXECUTION = 'EXEC-LEAN-TYPST-20261010'
INSTALLATION = 'control_records/collaboration-installation.json'
POLICY = f'.agents/skills/agent-task/assets/task-capacity-{TASK_ID}.json'
REVIEW_PATH = STAGE.parents[1] / 'bootstrap-g6/task-capacity-r1753-intermediate-director-review.json'


def ref(path):
    path = ROOT / path
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def bound(binding):
    path = safe_path(ROOT, binding['path'])
    assert ref(path) == binding, binding['path']
    return path


def load(path, sha):
    binding = {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha}
    return binding, json.loads(bound(binding).read_bytes())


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


def ordered_changes(edition):
    return [
        {
            'path': row['path'],
            'expected_sha256': row['expected_sha256'],
            'sha256': row['sha256'],
            'content': bound(row['candidate']).read_bytes().decode('utf-8'),
        }
        for row in edition['changes']
    ]


def current_authority():
    validate_native_observation(native)
    bound(task_ref)
    bound(plan_ref)
    state, helper = read_task(ROOT, task_ref['path'], expected_sha256=task_ref['sha256'])
    owner = state['orchestration']
    assignment = owner['assignments'][ASSIGNMENT]
    assert state['revision'] == 1753 and state['status'] == 'open'
    assert owner['stage'] == 'active' and owner['writer'] == ACTOR
    assert owner['manager_id'] == ASSIGNMENT and owner['generation'] == 6
    assert owner['execution_id'] == EXECUTION and assignment['generation'] == 6
    assert assignment['native_id'] == ACTOR and assignment['function'] == 'manager'
    assert assignment['state'] == 'active' and assignment['role_reads']
    assert all(record['state'] in {'completed', 'revoked'} for name, record in owner['assignments'].items()
               if name != ASSIGNMENT)
    assert helper.orch.receipt(assignment['native_receipt'], launch=True, version=owner['version']) == ACTOR
    helper.orch.role(assignment['role'], ROOT)
    assert all(any(within(path, scope) for scope in assignment['fit']['writes']) for path in destinations)
    for path, _, peer in active_managers(ROOT):
        if path == task_ref['path']:
            continue
        assert not any(within(target, scope) or within(scope, target)
                       for target in destinations for scope in peer['fit']['writes'])
    return helper


def setup_grant(preview):
    return {
        **native,
        'schema_version': 1,
        'operation': 'guard-repair',
        'preview_sha256': preview['preview_sha256'],
        'scope': [row['path'] for row in preview['payload']['changes']],
        'reviewed_records': [
            {key: row[key] for key in ('path', 'expected_sha256', 'sha256')}
            for row in preview['payload']['changes']
        ],
        'task': {**task_ref, 'task_id': TASK_ID, 'execution_id': EXECUTION, 'generation': 6, 'assignment_id': ASSIGNMENT},
        'project_id': load_project(ROOT, validate=False).project_id,
        'config_sha256': current_digest('ontology.yaml'),
    }


def publish_companion(row):
    target = safe_path(ROOT, row['target'])
    old = bound(row['preimage'])
    new = bound(row['candidate'])
    mode = stat.S_IMODE(target.stat().st_mode)
    atomic_write(ROOT, row['target'], new.read_bytes(), row['preimage']['sha256'])
    os.chmod(target, mode)
    assert ref(target)['sha256'] == row['candidate']['sha256'], old
    return ref(target)


if len(sys.argv) != 2:
    raise SystemExit('Pass the UTC timestamp of the actual native list_agents observation.')
observed = datetime.fromisoformat(sys.argv[1])
assert observed.tzinfo == timezone.utc
roster = json.load(sys.stdin)
assert {'agent_name': ACTOR, 'agent_status': 'running'} in roster['agents']
assert all(row['agent_name'] in {'/root', ACTOR} or (
    row['agent_status'] == 'pending_init' or
    isinstance(row['agent_status'], dict) and set(row['agent_status']) == {'completed'}
)
           for row in roster['agents'])
native = {
    'actor_id': ACTOR, 'actor_kind': 'manager', 'observed_at': observed.isoformat(),
    'expires_at': (observed + timedelta(seconds=300)).isoformat(),
    'native_receipt': {'tool': 'collaboration.list_agents', 'result': roster},
}
manifest_ref, manifest = load(STAGE / 'candidate-manifest.json', '1ae8fd6077ebb12b1d0f4aab68117dfdcdcfc624bd4d40d0c1365819343c8983')
bundle_ref, bundle = load(STAGE / 'guard-bundle.json', 'c7715b4ba52b717066c85cff65540ebb0587388659e5691f1e208a90bff1649e')
review_ref, review = load(REVIEW_PATH, '7e41736b813c2f7dfe5c44ec63b1c72829ad48f8411f4a975341b43ce12d551b')
assert review['actor'] == '/root' and review['generation'] == 6 and review['task_revision'] == 1753
assert review['decision'] == 'reviewed_for_ordinary_selected_capacity_adoption'
assert review['source_refs'][manifest_ref['path']] == manifest_ref['sha256'] and bundle['manifest'] == manifest_ref
assert review['source_refs'][bundle_ref['path']] == bundle_ref['sha256']
for path, sha in review['source_refs'].items():
    bound({'path': path, 'sha256': sha})
assert manifest['new_limits'] == [9_500_000, 10_500_000]
assert bundle['task_boundary'] == manifest['task'] and bundle['plan_boundary'] == manifest['plan']
task_ref, plan_ref = manifest['task'], manifest['plan']
bridge, final = (bundle['editions'][edition] for edition in ('bridge', 'final'))
companions = bundle['companions']
selected_policy = next(row for row in companions if row['target'] == POLICY)
guard_rows = bridge['changes'] + final['changes']
derived = [f'{CONTROL}{edition["operation_id"]}-{label}.json'
           for edition in (bridge, final) for label in ('intent', 'receipt')]
destinations = sorted({row['path'] for row in guard_rows} | {row['target'] for row in companions} | set(derived))
postimages = {row['path']: row['sha256'] for row in guard_rows}
postimages.update({row['target']: row['candidate']['sha256'] for row in companions})
installation_ref = next(item for item in manifest['installed_preimages'] if item['path'] == INSTALLATION)

phase = 'preflight'
start = time.monotonic()
completed = {}
try:
    current_authority()
    for item in manifest['installed_preimages']:
        bound(item)
    for row in guard_rows:
        assert bound(row['candidate']).is_file() and row['candidate']['sha256'] == row['sha256']
        if row['preimage'] is not None:
            assert bound(row['preimage']).is_file() and row['preimage']['sha256'] == row['expected_sha256']
    for row in bridge['changes']:
        assert current_digest(row['path']) == row['expected_sha256'], row['path']
    for row in final['changes']:
        if row['expected_sha256'] is None:
            assert current_digest(row['path']) is None, row['path']
    for row in companions:
        bound(row['candidate'])
        bound(row['diff'])
        assert current_digest(row['target']) == ref(bound(row['preimage']))['sha256'], row['target']
    assert all(current_digest(path) is None for path in derived)
    bound(bundle['companions_patch'])
    preview_ref, preview = load(STAGE / 'live-bridge-preview.json', '84fba2064f2adf18bf7b0866c3013305051c8a82094d5668ac03aac427cbca41')
    assert preview['payload']['operation_id'] == bridge['operation_id']
    assert preview['payload']['changes'] == ordered_changes(bridge)
    completed['native_observation'] = save('adoption-native-observation.json', native)
    completed['retained_installation'] = save('adoption-installation-preimage.json', bound(installation_ref).read_bytes())

    phase = 'ordinary_bridge'
    bridge_grant = setup_grant(preview)
    authorize_setup(ROOT, bridge_grant, preview)
    save('bridge-current-setup-grant.json', bridge_grant)
    print(json.dumps({'phase': phase, 'pid': os.getpid()}), flush=True)
    bridge_result = apply(ROOT, preview, bridge_grant)
    assert bridge_result['status'] == 'complete'
    completed['bridge'] = ref(f'{CONTROL}{bridge["operation_id"]}-receipt.json')

    phase = 'selected_policy'
    with operation_lock(ROOT, 'control_records/ontology/publication.lock'):
        current_authority()
        completed['selected_policy'] = publish_companion(selected_policy)

    phase = 'ordinary_final_preview'
    current_authority()
    for row in final['changes']:
        assert current_digest(row['path']) == row['expected_sha256'], row['path']
    final_preview = preview_repair(ROOT, operation_id=final['operation_id'], changes=ordered_changes(final))
    assert final_preview['payload']['changes'] == ordered_changes(final)
    completed['final_preview'] = save('final-supported-preview.json', final_preview)
    final_grant = setup_grant(final_preview)
    authorize_setup(ROOT, final_grant, final_preview)
    save('final-current-setup-grant.json', final_grant)

    phase = 'ordinary_final'
    print(json.dumps({'phase': phase, 'pid': os.getpid()}), flush=True)
    final_result = apply(ROOT, final_preview, final_grant)
    assert final_result['status'] == 'complete'
    completed['final'] = ref(f'{CONTROL}{final["operation_id"]}-receipt.json')

    phase = 'exact_remaining_companions'
    with operation_lock(ROOT, 'control_records/ontology/publication.lock'):
        helper = current_authority()
        policy = helper.capacity_policy((ROOT / task_ref['path']).parent)
        assert [policy['state_max_bytes'], policy['intent_max_bytes']] == manifest['new_limits']
        completed['companions'] = []
        for row in companions:
            if row is not selected_policy:
                completed['companions'].append(publish_companion(row))

    phase = 'manager_exact_reopen'
    helper = current_authority()
    for path, sha in postimages.items():
        assert current_digest(path) == sha, path
    bound(installation_ref)
    for item in manifest['installed_preimages']:
        if item['path'] not in postimages:
            bound(item)
    result = {
        'status': 'manager_adoption_complete_director_renewal_pending',
        'task': task_ref, 'plan': plan_ref, 'manifest': manifest_ref, 'review': review_ref,
        'guard_bundle': bundle_ref, 'bridge_preview': preview_ref, 'installed': completed,
        'guard_records': [ref(path) for path in derived],
        'postimages': [ref(path) for path in sorted(postimages)],
        'collaboration_installation_pre_renewal': installation_ref,
        'selected_limits': {'state_bytes': policy['state_max_bytes'], 'intent_bytes': policy['intent_max_bytes']},
        'seconds': time.monotonic() - start,
        'pid': os.getpid(),
    }
    print(json.dumps({'result': save('manager-adoption-result.json', result), 'installed': completed}), flush=True)
except BaseException as exc:
    failure = {
        'status': 'ordinary_adoption_failed_actual_boundary_preserved', 'phase': phase, 'error': str(exc),
        'type': type(exc).__name__, 'traceback': traceback.format_exc(), 'installed': completed,
        'actual': [{'path': path, 'sha256': current_digest(path)} for path in destinations],
        'task': ref(task_ref['path']), 'plan': ref(plan_ref['path']), 'installation': ref(INSTALLATION),
        'seconds': time.monotonic() - start,
    }
    print(json.dumps({'failure': save('manager-adoption-failure.json', failure), 'phase': phase}), flush=True)
    raise
