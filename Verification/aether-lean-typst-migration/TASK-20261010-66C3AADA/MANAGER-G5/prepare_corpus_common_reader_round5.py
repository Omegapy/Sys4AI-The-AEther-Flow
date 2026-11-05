"""Prepare exact, attributable common-reader inputs; never call a science validator."""
from team import *
import time

s = state()
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--bindings-sha256',required=True);args=ap.parse_args()
bp=BASE/'corpus-reader-round5-common-bindings.json'
assert ref(bp)['sha256']==args.bindings_sha256
b=json.loads(bp.read_bytes())
def exact(r):
    assert ref(r['path'])==r,r
    return json.loads((ROOT/r['path']).read_bytes())
assert ref(TASKDIR/'task.json')==b['task'] and s['status']=='open'
plan=exact(b['plan']);pt={x['task_id']:x for x in plan['tasks']}
assert plan['status']=='in_progress' and pt['TASK-014']['status']=='completed' and pt['TASK-015']['status']=='in_progress'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
o=s['orchestration']
for sid,round_number,artifact in [('PILOT-DELIVERY',6,'G5-PILOT-DELIVERY-R6-RESULT'),('PROJECTOR',9,'G5-PROJECTOR-IMPL-R9-RESULT')]:
    owner.verified_current(o,sid,s,ROOT,TASKDIR)
    assert o['subtasks'][sid]['round']==round_number
    assert artifact_ref(artifact)==b['verified_artifacts'][sid]
    exact(b['verified_artifacts'][sid])
assert o['assignments']['G5-PILOT-DELIVERY']['state']=='completed'
pilot=exact(b['pilot_inspection'])
assert pilot['status']=='six_criterion_pilot_inspection_passed_pending_canonical_verification'
pilot_inventory_ref=pilot['reference_check']['inventory']
pilot_inventory=exact(pilot_inventory_ref)
assert pilot_inventory['count']==pilot['reference_check']['unique_refs']==len(pilot_inventory['references'])
assert pilot_inventory['bytes']==pilot['reference_check']['bytes']
projector=exact(b['projector_core_inspection'])
assert projector['current_pure_acceptance_observed'] and projector['resource_limits_preserved']
projector_inventory=exact(projector['reference_inventory'])
assert b['projector_inventory']==projector['reference_inventory']
for r in b['completion_evidence']: exact(r)
assert ref('Research/Problems/observer-rest-projector/research-manifest.json')==b['research_root']
assert s['orchestration']['stage'] == 'active'
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
out = BASE / 'corpus-reader-round5-common-reader'
out.mkdir(exist_ok=False)

def keep(name, value):
    path = out / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)

policy = artifact_ref('G5-POLICY-CORPUS-INVENTORY')
sys.path.insert(0, str(ROOT / '.agents/skills/collaborate/scripts'))
from collaboration_task import Context
binding = {'task_path': str((TASKDIR / 'task.json').relative_to(ROOT)),
           'assignment': 'MANAGER-G5', 'actor': '/root/migration_manager_g5',
           'execution': 'EXEC-LEAN-TYPST-20261010', 'generation': 5}
context = Context(ROOT, binding['task_path'], binding['assignment'], binding['actor'],
                  binding['execution'], binding['generation'], policy)
context.writable(str(out.relative_to(ROOT)))
task_bytes = (TASKDIR / 'task.json').read_bytes()
assert hashlib.sha256(task_bytes).hexdigest() == context.task_sha256
with (out / 'manager-task-observation.json').open('xb') as stream:
    stream.write(task_bytes)
admission = keep('current-manager-admission.json', {
    'binding': binding, 'policy': policy, 'task_revision': s['revision'],
    'task_capture': ref(out / 'manager-task-observation.json'),
    'public_calls': ['collaboration_task.Context', 'Context.writable', 'Context.current'],
    'scope': 'Genuine current manager authority for this read and its own evidence writes. Raw Task capture is an integrity observation, not a native producer return.'})
base = [PYTHON, '-B', '.agents/skills/collaborate/scripts/collaborate.py',
        '--project-root', str(ROOT), '--task-path', binding['task_path'],
        '--assignment', binding['assignment'], '--actor', binding['actor'],
        '--execution', binding['execution'], '--generation', '5',
        '--policy-path', policy['path'], '--policy-sha256', policy['sha256']]
checks = []
for name, unread in [('current', False), ('unread', True)]:
    pages = []; items = []; offset = 0
    while True:
        argv = base + ['digest', '--items', '20', '--offset', str(offset)] + (['--unread'] if unread else [])
        start = time.monotonic(); p = subprocess.run(argv, capture_output=True, text=True)
        process = keep(name + '-process-' + str(offset) + '.json', {
            'argv': argv, 'returncode': p.returncode, 'stdout': p.stdout,
            'stderr': p.stderr, 'seconds': time.monotonic() - start})
        assert p.returncode == 0 and not p.stderr
        value = json.loads(p.stdout)
        page = keep(name + '-page-' + str(offset) + '.json', value)
        pages.append({'process': process, 'page': page}); items.extend(value['items'])
        if value['remaining'] == 0: break
        assert value['returned'] > 0; offset += value['returned']
    assert len(items) == value['total']
    checks.append(keep(name + '-aggregate.json', dict(value, items=items, pages=pages,
                                                    offset=0, returned=len(items), remaining=0)))
payload = keep('pending-input.json', {'recipient': 'MANAGER-G5'})
argv = base + ['pending', '--payload-file', payload['path']]
start = time.monotonic(); p = subprocess.run(argv, capture_output=True, text=True)
process = keep('pending-process.json', {'argv': argv, 'returncode': p.returncode,
    'stdout': p.stdout, 'stderr': p.stderr, 'seconds': time.monotonic() - start})
assert p.returncode == 0 and not p.stderr
pending = json.loads(p.stdout)
checks.append(keep('pending.json', pending))

# Preserve complete already-inspected reference identities, including their
# exact historical leaves. These are integrity inputs, not fresh proof credit.
rows = pilot_inventory['references'] + projector_inventory['references']
rows += [ref(p) for p in sorted((ROOT / 'tools/physics').glob('*.py'))]
rows += [ref(p) for p in sorted((ROOT / 'tools/physics/schema').glob('*.json'))]
rows += [b['pilot_inspection'],pilot_inventory_ref,b['projector_core_inspection'],b['projector_inventory'],b['research_root']] + b['completion_evidence']
unique = {}
for row in rows:
    assert set(row) == {'path', 'sha256'}
    assert row['path'] not in unique or unique[row['path']] == row
    unique[row['path']] = row
rows = [unique[p] for p in sorted(unique)]
shards = []
for index in range(0, len(rows), 150):
    shard = keep('identities-' + str(index // 150).zfill(2) + '.json', rows[index:index + 150])
    assert (ROOT / shard['path']).stat().st_size <= 250000
    shards.append(shard)
root = ref('Research/Problems/observer-rest-projector/research-manifest.json')
assert root == b['research_root']
manifest = keep('operation.json', {
    'kind': 'attributable_common_public_research_observation', 'round': 5,
    'binding': binding, 'policy': policy, 'current_manager_admission': admission,
    'observed_task_revision': s['revision'], 'root_manifests': [root],
    'operation': 'records_v2.validate', 'arguments': [root['path']],
    'immutable_identity_shards': shards, 'identity_count': len(rows),
    'checkpoint_outputs': checks, 'pending_process': process,
    'driver': ref(BASE / 'read_corpus_common_research_reader_round5.py'),
    'native_jobs_requested': 0,
    'coverage': 'One actual public v2 whole-record validation of the exact observer-rest-projector root, including both documents and the combined result/dependency graph. The actual returned result and terminal are required before any reuse.',
    'outside_coverage': ['Schema1 source-boundary-audit and legacy family validation',
        'New corpus inventory meaning, source/consumer/obligation relations and candidates',
        'Consumer current admission/checkpoints and own native draft/freshness',
        'Both already completed original Foundations COMPLETE exports are retained; all affected Foundations renewals, individual obligations and later mathematics/full-plan acceptance remain outside this observation'],
    'reuse': 'Attribute only to G5. Consumers may retain exact unchanged covered observations where their contract permits; changed dependencies, uncovered checks and an explicit new-invocation requirement remain due. Later Task revisions are historical-observation metadata, not a current lease.',
    'limits': 'Unmodified installed public APIs and all existing bounds. No receipt-cache parameter, monkeypatch, private science bypass, native execution or qualification substitute.'})
context.current()
assert ref(TASKDIR/'task.json')==b['task'] and ref(b['plan']['path'])==b['plan']
print(json.dumps({'prepared': manifest, 'admission': admission, 'checkpoint_outputs': checks,
                  'identity_count': len(rows), 'validator_calls': 0}), flush=True)
