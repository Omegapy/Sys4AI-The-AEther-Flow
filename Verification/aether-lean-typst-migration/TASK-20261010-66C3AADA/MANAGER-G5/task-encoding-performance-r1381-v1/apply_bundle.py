"""Exact reviewed normal repair, then separately scoped companion publication.

No canonical Task event is submitted. Any partial publication is retained;
unknown bytes fail, and this one-use wrapper does not auto-retry or roll back.
"""
from pathlib import Path
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import argparse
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
from ontology_core import atomic_write, load_project
from ontology_authority import read_task, validate_native_observation, within
from ontology_guard_setup import apply as apply_repair

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def ref(path): return {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha(path)}
def save(name, value):
    path = STAGE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2); stream.write('\n'); stream.flush(); os.fsync(stream.fileno())
    return ref(path)
def bound(binding):
    assert ref(ROOT / binding['path']) == {k: binding[k] for k in ('path', 'sha256')}, binding['path']
    return ROOT / binding['path']

parser = argparse.ArgumentParser()
parser.add_argument('--native-observation', required=True)
parser.add_argument('--native-observation-sha256', required=True)
args = parser.parse_args()
native_ref = {'path': args.native_observation, 'sha256': args.native_observation_sha256}
native = json.loads(bound(native_ref).read_bytes())
assert native['receipt']['tool'] == 'collaboration.list_agents'
assert native['receipt']['result']['agents'] == [{'agent_name': '/root/migration_manager_g5', 'agent_status': 'running'}]
observed = datetime.fromisoformat(native['observed_at'].replace('Z', '+00:00'))
assert observed <= datetime.now(timezone.utc) < observed + timedelta(seconds=300)
manifest_path = STAGE / 'bundle-manifest-v2.json'
assert sha(manifest_path) == '50597186a91ac7ffaa4a16fffcf2b7027339100f5a9b979fd65e79fc78d22ccb'
manifest = json.loads(manifest_path.read_bytes())
review_path = STAGE / 'manager-exact-review.json'
review = json.loads(review_path.read_bytes())
assert review['reviewer'] == '/root/migration_manager_g5' and review['decision'] == 'accepted_exact_local_maintenance'
assert ref(Path(__file__)) in review['references'] and ref(manifest_path) in review['references']
for binding in review['references']: bound(binding)
preview = json.loads(bound(manifest['retained_exact_normal_preview']).read_bytes())
for binding in [manifest['task_boundary'], manifest['plan_boundary'], manifest['pre_renewal_installation'],
                manifest['installation_preimage_copy'], *manifest['preserved']]: bound(binding)
for row in manifest['changes']:
    bound(row['candidate'])
    target = ROOT / row['path']
    assert (sha(target) if target.exists() else None) == row['expected_sha256'], row['path']
    if row['preimage']: bound(row['preimage'])
for output in manifest['derived_outputs']:
    path = ROOT / output['path']
    assert (ref(path) if path.exists() else None) == output['observed_preimage'], output['path']
repair_rows = [row for row in manifest['changes'] if row['phase'] == 'normal_guard_repair']
assert preview['payload']['changes'] == [
    {**{k: row[k] for k in ('path', 'expected_sha256', 'sha256')},
     'content': bound(row['candidate']).read_text()} for row in repair_rows]

grant = {'schema_version': 1, 'operation': 'guard-repair', 'preview_sha256': preview['preview_sha256'],
         'actor_id': '/root/migration_manager_g5', 'actor_kind': 'manager', 'observed_at': native['observed_at'],
         'expires_at': (observed + timedelta(seconds=300)).isoformat(), 'native_receipt': native['receipt'],
         'scope': [row['path'] for row in repair_rows],
         'reviewed_records': [{k: row[k] for k in ('path', 'expected_sha256', 'sha256')} for row in repair_rows],
         'task': {**manifest['task_boundary'], 'task_id': 'TASK-20261010-66C3AADA',
                  'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'assignment_id': 'MANAGER-G5'},
         'project_id': load_project(ROOT, validate=False).project_id, 'config_sha256': sha(ROOT / 'ontology.yaml')}
companion_rows = [row for row in manifest['changes'] if row['phase'] != 'normal_guard_repair']

def current_companion_authority():
    # This invokes the existing native and Task read checks. It is not a Task
    # producer return or an extension of the normal repair's allowed prefixes.
    validate_native_observation(grant)
    bound(manifest['task_boundary']); bound(manifest['plan_boundary'])
    state, helper = read_task(ROOT, manifest['task_boundary']['path'], expected_sha256=manifest['task_boundary']['sha256'])
    orch = state['orchestration']; assignment = orch['assignments']['MANAGER-G5']
    assert state['revision'] == 1381 and state['status'] == 'open'
    assert orch['stage'] == 'active' and orch['writer'] == '/root/migration_manager_g5'
    assert orch['execution_id'] == 'EXEC-LEAN-TYPST-20261010' and orch['generation'] == 5
    assert assignment['native_id'] == '/root/migration_manager_g5' and assignment['state'] == 'active'
    assert assignment['function'] == 'manager' and assignment['role_reads']
    assert helper.orch.receipt(assignment['native_receipt'], launch=True) == '/root/migration_manager_g5'
    helper.orch.role(assignment['role'], ROOT)
    destinations = [row['path'] for row in companion_rows] + [row['path'] for row in manifest['derived_outputs']]
    assert all(any(within(path, prefix) for prefix in assignment['fit']['writes']) for path in destinations)
    assert {'G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B'} <= set(orch['assignments'])
    assert all(orch['assignments'][key]['state'] == 'completed' for key in ('G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B'))
    return {'task': manifest['task_boundary'], 'revision': 1381, 'actor': assignment['native_id'],
            'scope': destinations, 'native_observation': native_ref,
            'authority': 'Existing confirmed manager exact REQ029 maintenance scope; separately owned companion publication and supported renewal. No repair-scope extension.'}

def publish(row):
    current_companion_authority()
    target = ROOT / row['path']
    assert sha(target) == row['expected_sha256']
    raw = bound(row['candidate']).read_bytes()
    mode = stat.S_IMODE(target.stat().st_mode)
    atomic_write(ROOT, row['path'], raw, row['expected_sha256'])
    os.chmod(target, mode)
    assert sha(target) == row['sha256']
    return ref(target)

started = time.monotonic()
phase = 'preflight'
completed = []
current_companion_authority()
grant_ref = save('current-setup-grant.json', grant)
save('current-companion-authority.json', current_companion_authority())
print(json.dumps({'stage': 'normal_guard_apply', 'pid': os.getpid(), 'grant': grant_ref}), flush=True)
try:
    phase = 'normal_guard_apply'
    guard_result = apply_repair(ROOT, preview, grant)
    assert guard_result['status'] == 'complete'
    guard_ref = save('normal-guard-apply-result.json', guard_result)
    completed.append({'phase': phase, 'result': guard_ref})
    print(json.dumps(completed[-1]), flush=True)
    phase = 'companion_publication'
    for row in companion_rows:
        if row['phase'] == phase:
            completed.append({'phase': phase, 'file': publish(row)})
    phase = 'collaboration_installation_renewal'
    current_companion_authority()
    sys.path.insert(0, str(ROOT / '.agents/skills/collaborate/scripts'))
    from collaboration_install import renew_installation, reviewed_inventory, PACKAGE
    previous = json.loads(bound(manifest['installation_preimage_copy']).read_bytes())
    assert reviewed_inventory(ROOT) == previous['package_inventory']
    inventory = {}
    for path in sorted((ROOT / PACKAGE).rglob('*')):
        assert not path.is_symlink()
        if path.is_file() and '__pycache__' not in path.parts:
            inventory[path.relative_to(ROOT).as_posix()] = sha(path)
    expected_inventory = dict(previous['package_inventory'])
    for row in companion_rows:
        if row['phase'] == 'companion_publication': expected_inventory[row['path']] = row['sha256']
    assert inventory == expected_inventory
    preserved = [manifest['installation_preimage_copy'], *manifest['preserved']]
    request = {'schema_version': 1, 'project_root': str(ROOT), 'actor': '/root/migration_manager_g5',
               'authority': 'Confirmed manager exact reviewed REQ029 encoding-only maintenance and separate compatibility renewal; unchanged provider semantics and all limits.',
               'previous_inventory': previous['package_inventory'], 'package_inventory': inventory,
               'source_refs': {r['path']: r['sha256'] for r in (ref(manifest_path), ref(review_path), guard_ref, manifest['retained_provider_test'])},
               'preserved_inventory': {r['path']: r['sha256'] for r in preserved}}
    save('collaboration-renewal-request.json', request)
    renewal = renew_installation(ROOT, request, expected_record_sha256=manifest['pre_renewal_installation']['sha256'])
    assert renewal['ready'] is True
    completed.append({'phase': phase, 'result': save('collaboration-renewal-result.json', renewal)})
    phase = 'app_input_publication'
    for row in companion_rows:
        if row['phase'] == phase: completed.append({'phase': phase, 'file': publish(row)})
    phase = 'coherent_current_pure_checks'
    from collaboration_task import provider_profile, task_module
    assert provider_profile(ROOT)[0] == 'current'
    owner = task_module(ROOT)
    folder = (ROOT / manifest['task_boundary']['path']).parent
    state, raw = owner.read_task_json(folder)
    assert owner.validate_state_shape(state, folder, raw) == []
    assert hashlib.sha256(raw.encode()).hexdigest() == manifest['task_boundary']['sha256']
    from project_app_work import compatibility
    app_row, app_bodies = compatibility(SimpleNamespace(package_root=ROOT / '.agents/skills/ontology', root=ROOT), 'task')
    task_change = next(row for row in manifest['changes'] if row['path'] == '.agents/skills/agent-task/scripts/task_state.py')
    assert app_row['entry'] == task_change['path']
    assert hashlib.sha256(app_bodies[app_row['entry']]).hexdigest() == task_change['sha256']
    for row in manifest['changes']:
        assert sha(ROOT / row['path']) == row['sha256']
    for binding in [manifest['task_boundary'], manifest['plan_boundary'], *manifest['preserved']]: bound(binding)
    history = ROOT / ('control_records/collaboration-installation-history/' + manifest['pre_renewal_installation']['sha256'] + '.json')
    assert history.read_bytes() == bound(manifest['installation_preimage_copy']).read_bytes()
    result = {'status': 'complete_local_encoding_and_compatibility_adoption', 'manifest': ref(manifest_path),
              'review': ref(review_path), 'native_observation': native_ref, 'completed': completed,
              'seconds': time.monotonic() - started, 'pid': os.getpid(),
              'postimages': [ref(ROOT / row['path']) for row in manifest['changes']],
              'installation': ref(ROOT / manifest['pre_renewal_installation']['path']), 'installation_history': ref(history),
              'task_unchanged': manifest['task_boundary'], 'plan_unchanged': manifest['plan_boundary'],
              'pure_provider_and_app_compatibility': 'passed',
              'remaining': 'One ordinary uncommitted artifact event must establish actual whole-guard behavior. No native/scientific qualification or full-plan completion claimed.'}
    print(json.dumps({'status': result['status'], 'result': save('adoption-result.json', result)}), flush=True)
except BaseException as exc:
    failure = {'status': 'failed', 'phase': phase, 'type': type(exc).__name__, 'message': str(exc),
               'traceback': traceback.format_exc(), 'completed': completed, 'seconds': time.monotonic() - started,
               'current_files': [{'path': row['path'], 'sha256': sha(ROOT / row['path']) if (ROOT / row['path']).exists() else None} for row in manifest['changes']],
               'task': ref(ROOT / manifest['task_boundary']['path']), 'plan': ref(ROOT / manifest['plan_boundary']['path']),
               'rule': 'Preserve partial state. No automatic replay, rollback, new authority or consumed recovery.'}
    print(json.dumps({'status': 'failed', 'failure': save('adoption-failure.json', failure)}), flush=True)
    raise
