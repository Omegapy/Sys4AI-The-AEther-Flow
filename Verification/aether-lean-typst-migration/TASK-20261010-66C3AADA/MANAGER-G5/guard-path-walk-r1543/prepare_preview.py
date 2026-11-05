"""Prepare the exact normal three-file guard repair; never apply it."""
from pathlib import Path
import copy
import difflib
import hashlib
import json
import os
import sys
import time
import traceback

STAGE = Path(__file__).resolve().parent
BASE = STAGE.parent
ROOT = STAGE.parents[4]
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
import ontology_guard_setup as setup


def ref(path):
    path = Path(path)
    return {'path': path.relative_to(ROOT).as_posix(),
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def exact(binding):
    assert ref(ROOT / binding['path']) == binding, binding['path']
    return ROOT / binding['path']


def save(name, value):
    p = STAGE / name
    with p.open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')
    return ref(p)


TASK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
PLAN = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
task_ref, plan_ref = ref(TASK), ref(PLAN)
assert task_ref['sha256'] == 'cc979890f5c24ec82592e6437d14e2f5d545ccc3ab2229325716f1f0dd6cec65'
assert plan_ref['sha256'] == '1455dbc539abd0dcd6aa3bb35817b15a044769d4deb090715789edd5814f1838'
state = json.loads(TASK.read_bytes())
manager = state['orchestration']['assignments']['MANAGER-G5']
assert state['revision'] == 1543 and state['status'] == 'open'
assert state['orchestration']['writer'] == '/root/migration_manager_g5'
assert state['orchestration']['stage'] == 'active'
assert manager['state'] == 'active' and manager['function'] == 'manager'
assert manager['native_id'] == '/root/migration_manager_g5'
assert not [k for k, a in state['orchestration']['assignments'].items()
            if k != 'MANAGER-G5' and a['state'] == 'active']
candidate = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
for key in ['installed_preimage', 'preserved_preimage', 'staged', 'diff', 'failure_evidence', 'profile', 'task']:
    exact(candidate[key])
assert candidate['task'] == task_ref
assert candidate['staged']['sha256'] == 'a89991cc355af60a8d87f4dcffff4ddb6de5123507416b0e7b7ada4c8e9f382e'
evaluation_ref = ref(STAGE / 'evaluation-result.json')
assert evaluation_ref['sha256'] == '4b169cd410ad3981f259b0ec91865bf98b3af9528c23715ee07b609c6abe0f6a'
evaluation = json.loads(exact(evaluation_ref).read_bytes())
assert evaluation['status'] == 'finite_evaluation_passed' and evaluation['task'] == task_ref
for key in ['candidate', 'driver', 'path_outcomes', 'snapshot_fixture_outcomes', 'full_snapshot_inventory']:
    exact(evaluation[key])
assert len(json.loads(exact(evaluation['path_outcomes']).read_bytes())) == 30
assert len(json.loads(exact(evaluation['snapshot_fixture_outcomes']).read_bytes())) == 7
assert len(evaluation['full_snapshot_measurements']) == 4
terminal = json.loads((STAGE / 'evaluation-terminal.json').read_bytes())
assert terminal['terminal']['exit_code'] == 0 and terminal['remaining_owned_handles'] == []
health = json.loads((STAGE / 'advanced-health.json').read_bytes())
assert health['assessment']['components']['guards']['ready'] is True
assert health['profiles']['guards']['integrity'] == 'current'
config_raw = (ROOT / 'ontology-advanced.yaml').read_text()
config = json.loads(config_raw)
selected = config['profiles']['guards']
old_bootstrap_ref = selected['bootstrap']
bootstrap = json.loads(exact(old_bootstrap_ref).read_bytes())
operation = 'ONTGUARD-AETHER-PATH-WALK-R1543-G5'
destination = setup.CONTROL + operation + '-bootstrap.json'
assert not (ROOT / destination).exists()
effective_paths = [candidate['installed_preimage']['path'], destination, 'ontology-advanced.yaml',
                   setup.CONTROL + operation + '-intent.json', setup.CONTROL + operation + '-receipt.json',
                   'control_records/ontology/publication.lock']
assert all(any(path == prefix or path.startswith(prefix.rstrip('/') + '/')
               for prefix in manager['fit']['writes']) for path in effective_paths)
common_ref = ref(BASE / 'corpus-reader-round5-common-reader/common-observation.json')
assert common_ref['sha256'] == '48de4fc3cdbf3f2d5644e7e8ae72e356a654735d6f5ed1a447fb8574f8fdff7c'
common = json.loads(exact(common_ref).read_bytes())
packet_ref = ref(BASE / 'inputs-G5-CORPUS-reader-round5.json')
assert packet_ref['sha256'] == '32dfdabdb279194778b48fea3f4185ea2c77fc68a79a03346c2efa724606be7c'
packet = json.loads(exact(packet_ref).read_bytes())
identities = []
for shard in common['full_identity_scope']['shards']:
    identities.extend(json.loads(exact(shard).read_bytes()))
assert len(identities) == len({r['path'] for r in identities}) == 1796
impact = save('impact.json', {
    'effective_paths': effective_paths, 'common_observation': common_ref, 'prepared_packet': packet_ref,
    'common_identity_shards': common['full_identity_scope']['shards'],
    'common_identity_count': len(identities), 'prepared_selected_input_count': len(packet['selected_inputs']),
    'common_identity_intersections': [r for r in identities if r['path'] in effective_paths],
    'selected_input_intersections': [r for r in packet['selected_inputs'] if r['path'] in effective_paths],
    'classification': 'Exact path comparison of all saved common identity metadata and all direct prepared inputs; no raw export reread or new scientific validator. Guard engine/configuration are operative for subsequent guarded mutations and receive exact current bootstrap bindings. Current role/owner/public input checks still apply; metadata intersections alone are not a blanket dependency exemption.',
    'preservation': 'No Task helper, capacity policy, collaboration provider/installation, physics implementation/schema, runtime/profile/qualification, scientific source, target, result, page or current Research record is changed. Previous actual native/public observations retain their original attribution. No existing active worker input is changed; all six Corpus owners remain completed.',
})
verification = save('verification.json', {
    'schema_version': 1, 'status': 'passed_staged_scope',
    'candidate': candidate['staged'], 'preimage': candidate['preserved_preimage'], 'diff': candidate['diff'],
    'finite_evaluation': evaluation_ref, 'actual_terminal': ref(STAGE / 'evaluation-terminal.json'),
    'driver': evaluation['driver'], 'impact': impact, 'static_health': ref(STAGE / 'advanced-health.json'),
    'retained_predecessor_bootstrap': old_bootstrap_ref, 'retained_predecessor_verification': bootstrap['verification'],
    'scope': 'Thirty exact path/error/ordered-observation cases, seven complete snapshot fixtures including controlled replacement failures, and four equal complete current 2729-entry Tasks snapshots. No full production guard invocation or scientific validation.',
    'timing': 'Old/new/new/old snapshot seconds 1.260359/0.912976/0.909795/0.960655 include ordinary import/cache effects. The warm control difference is about0.05s per snapshot; the larger median difference includes the first control import effect. Path-only medians 0.063481/0.044115s. This supports the narrow optimization but does not establish recovery of the shared five-second budget or a future guarantee.',
    'protection': 'Same ordered prefix checks and failures; no filesystem-result cache. All independent initial/recheck snapshots, absolute-ancestor, descriptor, inode, hash, membership, owner, lock and semantic checks remain. One shared five-second production budget,128MiB inventory bound,10000 files,8M/9M selected Task limits remain unchanged.',
    'health_limit': 'Actual static health reports guards/standards ready and unexercised; aggregate degraded with canonical not ready and stale semantic index. Broader unfinished project readiness is retained, not relabelled repaired.',
    'remaining': 'Actual normal preview/backend, independent exact review, fresh native grant, normal installation and missing-only ordinary Corpus definition are separate outcomes.',
})
bootstrap.update(operation_id=operation, engine={'path': candidate['installed_preimage']['path'],
                 'sha256': candidate['staged']['sha256']}, verification=verification)
bootstrap_ref = save('bootstrap.json', bootstrap)
config['profiles']['guards']['bootstrap'] = {'path': destination, 'sha256': bootstrap_ref['sha256']}
config_text = config_raw.replace(old_bootstrap_ref['path'], destination).replace(old_bootstrap_ref['sha256'], bootstrap_ref['sha256'])
assert json.loads(config_text) == config
with (STAGE / 'ontology-advanced.yaml').open('x') as stream:
    stream.write(config_text)
sources = [(candidate['installed_preimage']['path'], STAGE / 'ontology_guards.py'),
           (destination, STAGE / 'bootstrap.json'), ('ontology-advanced.yaml', STAGE / 'ontology-advanced.yaml')]
changes = [{'path': dest, 'expected_sha256': ref(ROOT / dest)['sha256'] if (ROOT / dest).exists() else None,
            'sha256': ref(source)['sha256'], 'content': source.read_text()} for dest, source in sources]
preserved = [old_bootstrap_ref, selected['contract'], selected['adapters'], bootstrap['repair'], bootstrap['setup'],
             ref(ROOT / 'ontology.yaml'), ref(ROOT / '.agents/skills/ontology/scripts/ontology_authority.py'),
             ref(ROOT / '.agents/skills/ontology/scripts/ontology_core.py'),
             ref(ROOT / '.agents/skills/agent-task/scripts/task_state.py'),
             ref(ROOT / 'control_records/collaboration-installation.json'),
             ref(ROOT / 'Roles/task-manager/AGENTS.md'), ref(ROOT / 'Roles/task-manager/ROLE.md')]
request_ref = save('preview-request.json', {'operation_id': operation, 'changes': changes})
started = time.monotonic()
try:
    preview = setup.preview_repair(ROOT, operation_id=operation, changes=changes)
    preview_ref = save('supported-preview.json', preview)
except BaseException as exc:
    save('preview-failure.json', {'type': type(exc).__name__, 'message': str(exc),
        'traceback': traceback.format_exc(), 'seconds': time.monotonic() - started,
        'request': request_ref, 'task_before': task_ref, 'task_after': ref(TASK),
        'plan_before': plan_ref, 'plan_after': ref(PLAN)})
    raise
assert ref(TASK) == task_ref and ref(PLAN) == plan_ref
for binding in preserved + [candidate['installed_preimage']]:
    exact(binding)
manifest_ref = save('publication-manifest.json', {
    'schema_version': 1, 'operation_id': operation, 'status': 'normal_preview_ready_not_applied',
    'task_boundary': task_ref, 'plan_boundary': plan_ref, 'verification': verification, 'impact': impact,
    'preview': preview_ref, 'preview_sha256': preview['preview_sha256'], 'request': request_ref,
    'preview_seconds': time.monotonic() - started, 'pid': os.getpid(),
    'changes': [{**{key: row[key] for key in ('path', 'expected_sha256', 'sha256')}, 'candidate': ref(source)}
                for row, (_, source) in zip(changes, sources, strict=True)],
    'preserved_bindings': preserved,
    'scope': 'Only engine and exact bootstrap/configuration companions plus normal owner intent/receipt/lock. Same active G5 manager/current fit; no exceptional recovery, Task/Plan event or worker wake.',
    'authority': 'Independent exact review and fresh actual running-manager receipt are still required before normal public authorize/apply. Failed authorizers or budgets are not bypassed.',
})
print(json.dumps({'status': 'normal_preview_ready_not_applied', 'manifest': manifest_ref,
                  'preview': preview_ref, 'preview_sha256': preview['preview_sha256'],
                  'seconds': time.monotonic() - started, 'canonical_mutations': 0}), flush=True)
