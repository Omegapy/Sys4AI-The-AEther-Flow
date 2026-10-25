"""Apply only this exact reviewed normal repair with a fresh actual native grant."""
from pathlib import Path
from datetime import datetime, timedelta, timezone
import argparse
import hashlib
import json
import os
import sys
import time
import traceback

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
import ontology_guard_setup as setup
from ontology_core import load_project

def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(name, value):
    path = STAGE / name
    with path.open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2); stream.write('\n')
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha(path)}

parser = argparse.ArgumentParser()
parser.add_argument('--native-observation', required=True)
parser.add_argument('--native-observation-sha256', required=True)
args = parser.parse_args()
native_path = ROOT / args.native_observation
assert sha(native_path) == args.native_observation_sha256
native = json.loads(native_path.read_bytes())
assert native['receipt']['tool'] == 'collaboration.list_agents'
assert set(native['receipt']['result']) == {'agents'}
assert any(row == {'agent_name': '/root/migration_manager_g5', 'agent_status': 'running'}
           for row in native['receipt']['result']['agents'])
observed = datetime.fromisoformat(native['observed_at'].replace('Z', '+00:00'))
assert observed <= datetime.now(timezone.utc) < observed + timedelta(seconds=300)
assert sha(STAGE / 'manifest.json') == '3583eaa010a8ab77b987cf364350608ddfd375c961dade9d8576b621897b5a1c'
assert sha(STAGE / 'supported-preview.json') == 'e6211f6611bd8cca780d7210d7630bafe9e472ea6d90e706c06bc371d244e44c'
manifest = json.loads((STAGE / 'manifest.json').read_bytes())
preview = json.loads((STAGE / 'supported-preview.json').read_bytes())
assert preview['preview_sha256'] == '343e4c43aec93c0bd0fdd043e07bb84dffdc3f448f174d54f6583a9e7c53528b'
assert preview['payload']['operation'] == 'guard-repair'
assert preview['payload']['operation_id'] == 'ONTGUARD-AETHER-SNAPSHOT-PARENT-R1231-G5'
assert len(preview['payload']['changes']) == 3
for binding in manifest['preserved_bindings'] + [manifest['task_boundary'], manifest['plan_boundary'], manifest['verification']]:
    assert sha(ROOT / binding['path']) == binding['sha256'], binding['path']
for row in manifest['changes']:
    assert sha(ROOT / row['candidate']['path']) == row['sha256']
    target = ROOT / row['path']
    assert (sha(target) if target.exists() else None) == row['expected_sha256'], row['path']
task_path = ROOT / manifest['task_boundary']['path']
task = json.loads(task_path.read_bytes())
assert task['revision'] == 1231
assert task['orchestration']['writer'] == '/root/migration_manager_g5'
assert task['orchestration']['assignments']['MANAGER-G5']['state'] == 'active'
grant = {
    'schema_version': 1, 'operation': 'guard-repair',
    'preview_sha256': preview['preview_sha256'],
    'actor_id': '/root/migration_manager_g5', 'actor_kind': 'manager',
    'observed_at': native['observed_at'],
    'expires_at': (observed + timedelta(seconds=300)).isoformat(),
    'native_receipt': native['receipt'],
    'scope': [row['path'] for row in preview['payload']['changes']],
    'reviewed_records': [{key: row[key] for key in ('path', 'expected_sha256', 'sha256')}
                         for row in preview['payload']['changes']],
    'task': {**manifest['task_boundary'], 'task_id': task['task_id'],
             'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5,
             'assignment_id': 'MANAGER-G5'},
    'project_id': load_project(ROOT, validate=False).project_id,
    'config_sha256': sha(ROOT / 'ontology.yaml'),
}
grant_ref = save('current-setup-grant.json', grant)
started = time.monotonic()
print(json.dumps({'stage': 'normal_guard_apply', 'pid': os.getpid(), 'grant': grant_ref}), flush=True)
try:
    result = setup.apply(ROOT, preview, grant)
    assert result['status'] == 'complete'
    for row in preview['payload']['changes']:
        assert sha(ROOT / row['path']) == row['sha256']
    assert sha(task_path) == manifest['task_boundary']['sha256']
    assert sha(ROOT / manifest['plan_boundary']['path']) == manifest['plan_boundary']['sha256']
    ref = save('apply-result.json', {'status': 'complete', 'result': result,
        'elapsed_seconds': time.monotonic() - started, 'pid': os.getpid(),
        'grant': grant_ref, 'native_observation': {'path': args.native_observation,
                                               'sha256': args.native_observation_sha256},
        'task_unchanged': manifest['task_boundary'], 'plan_unchanged': manifest['plan_boundary'],
        'installation': 'Normal public guard repair owner, exact pre/post intent, actual retained rules and current manager grant. No exceptional recovery authority.',
        'remaining': 'Original uncommitted Task artifact event and subsequent canonical integration; no whole-plan or scientific acceptance claimed.'})
    print(json.dumps({'status': 'complete', 'record': ref}), flush=True)
except BaseException as exc:
    save('apply-failure.json', {'status': 'failed', 'type': type(exc).__name__,
        'message': str(exc), 'traceback': traceback.format_exc(),
        'elapsed_seconds': time.monotonic() - started, 'grant': grant_ref,
        'current_files': [{'path': row['path'], 'sha256': sha(ROOT / row['path']) if (ROOT / row['path']).exists() else None}
                          for row in preview['payload']['changes']],
        'task_sha256': sha(task_path), 'plan_sha256': sha(ROOT / manifest['plan_boundary']['path'])})
    raise
