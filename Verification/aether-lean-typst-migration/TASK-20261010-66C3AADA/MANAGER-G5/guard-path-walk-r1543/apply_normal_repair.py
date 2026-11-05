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
parser.add_argument('--review-sha256', required=True)
args = parser.parse_args()
review_path = STAGE / 'exact-manager-review.json'
assert sha(review_path) == args.review_sha256
review = json.loads(review_path.read_bytes())
assert review['decision'] == 'selected_exact_normal_repair'
assert review['publisher']['sha256'] == sha(Path(__file__).resolve())
assert review['manifest']['sha256'] == sha(STAGE / 'publication-manifest.json')
assert review['preview']['sha256'] == sha(STAGE / 'supported-preview.json')
native_path = ROOT / args.native_observation
assert sha(native_path) == args.native_observation_sha256
native = json.loads(native_path.read_bytes())
assert native['receipt']['tool'] == 'collaboration.list_agents'
assert set(native['receipt']['result']) == {'agents'}
assert any(row == {'agent_name': '/root/migration_manager_g5', 'agent_status': 'running'}
           for row in native['receipt']['result']['agents'])
observed = datetime.fromisoformat(native['observed_at'].replace('Z', '+00:00'))
assert observed <= datetime.now(timezone.utc) < observed + timedelta(seconds=300)
assert sha(STAGE / 'publication-manifest.json') == 'ddd4327dd66fd3ee23c3acf08eb51933d0e4455880741a2e9dc4ef494d2e5e62'
assert sha(STAGE / 'supported-preview.json') == '0e17e945d708652389fdacb953dcad918f86ba7039694b9aed3207bb77970bbd'
manifest = json.loads((STAGE / 'publication-manifest.json').read_bytes())
preview = json.loads((STAGE / 'supported-preview.json').read_bytes())
assert preview['preview_sha256'] == '140456b5357cf6d41eb25fc83483d386813f4d1119aaf1a996ec5c00d1704002'
assert preview['payload']['operation'] == 'guard-repair'
assert preview['payload']['operation_id'] == 'ONTGUARD-AETHER-PATH-WALK-R1543-G5'
assert len(preview['payload']['changes']) == 3
for binding in manifest['preserved_bindings'] + [manifest['task_boundary'], manifest['plan_boundary'], manifest['verification'], manifest['impact']]:
    assert sha(ROOT / binding['path']) == binding['sha256'], binding['path']
for row in manifest['changes']:
    assert sha(ROOT / row['candidate']['path']) == row['sha256']
    target = ROOT / row['path']
    assert (sha(target) if target.exists() else None) == row['expected_sha256'], row['path']
task_path = ROOT / manifest['task_boundary']['path']
task = json.loads(task_path.read_bytes())
assert task['revision'] == 1543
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
    for binding in manifest['preserved_bindings']:
        assert sha(ROOT / binding['path']) == binding['sha256'], binding['path']
    for row in preview['payload']['changes']:
        assert sha(ROOT / row['path']) == row['sha256']
    assert sha(task_path) == manifest['task_boundary']['sha256']
    assert sha(ROOT / manifest['plan_boundary']['path']) == manifest['plan_boundary']['sha256']
    ref = save('apply-result.json', {'status': 'complete', 'result': result,
        'elapsed_seconds': time.monotonic() - started, 'pid': os.getpid(),
        'grant': grant_ref, 'exact_review': {'path': str(review_path.relative_to(ROOT)), 'sha256': args.review_sha256}, 'native_observation': {'path': args.native_observation,
                                               'sha256': args.native_observation_sha256},
        'task_unchanged': manifest['task_boundary'], 'plan_unchanged': manifest['plan_boundary'],
        'installation': 'Normal public guard repair owner, exact pre/post intent, actual retained rules and current manager grant. No exceptional recovery authority.',
        'remaining': 'Original uncommitted Corpus R5 definition and later integration; installation does not establish a whole-guard timing margin or scientific acceptance.'})
    print(json.dumps({'status': 'complete', 'record': ref}), flush=True)
except BaseException as exc:
    save('apply-failure.json', {'status': 'failed', 'type': type(exc).__name__,
        'message': str(exc), 'traceback': traceback.format_exc(),
        'elapsed_seconds': time.monotonic() - started, 'grant': grant_ref,
        'current_files': [{'path': row['path'], 'sha256': sha(ROOT / row['path']) if (ROOT / row['path']).exists() else None}
                          for row in preview['payload']['changes']],
        'task_sha256': sha(task_path), 'plan_sha256': sha(ROOT / manifest['plan_boundary']['path'])})
    raise
