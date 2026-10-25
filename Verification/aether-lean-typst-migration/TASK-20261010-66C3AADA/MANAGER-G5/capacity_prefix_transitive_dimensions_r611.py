"""Non-executing serialization budget. No provider call, Task write or receipt."""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
PATH = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
RAW = PATH.read_bytes()
s = json.loads(RAW)
o = s['orchestration']
rows = []
definitions = {}

def enc(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()

def size():
    return len(enc(s)) + 1

def digest(value):
    return hashlib.sha256(enc(value)).hexdigest()

def future_ref(name):
    # Fixed-width sizing token only. Never submitted as evidence or authority.
    return dict(path=str(BASE.relative_to(ROOT) / name), sha256='0' * 64)

def event(kind, data):
    value = dict(event_id='G5-' + str(s['revision'] + 1), actor=o['writer'],
                 execution_id=o['execution_id'], generation=5, kind=kind, data=data)
    o['events'].append({**value, 'sha256': digest(value), 'revision': s['revision'] + 1})
    s['revision'] += 1
    s['response_count'] += 1

def checkpoint(sid, stage, before):
    rows.append(dict(subtask=sid, stage=stage, delta=size()-before, projected_bytes=size()))

for sid, aid, files in [
    ('FORMAT-POLICY','G5-FORMAT',[]),
    ('RUNTIME','G5-RUNTIME',[]),
    ('ROLE-CUTOVER-PREP','G5-ROLE',[]),
    ('NATIVE-TRUST','G5-NATIVE',['tools/physics/run_confined.py']),
    ('NATIVE-DELIVERY','G5-NATIVE-DELIVERY',['tools/physics/native_delivery.py','tools/physics/native_pdf.py']),
]:
    before = size()
    st = o['subtasks'][sid]
    a = o['assignments'][aid]
    b = copy.deepcopy(st['baseline'])
    contract = future_ref('contract-' + aid + '-capacity.json')
    b['inputs'] = [next(r for r in b['inputs'] if 'G5-POLICY-' in r['path']), contract]
    b.update(deliverable='Adopt exact reviewed capacity reader files; current criterion evidence; preserve previous results.',
             objective='Original ' + sid + ' criteria with exact capacity reader successor.',
             authority='Existing full-plan scoped repair; exact reviewed source adoption only.',
             rationale='Same owner adopts exact reviewed files and checks affected criteria.',
             stop='Exact adoption and affected verification, or preserve a concrete gate.')
    controls = ['control_records/physics/native-profiles'] if sid == 'NATIVE-TRUST' else (
        ['control_records/physics/native-delivery-profiles'] if sid == 'NATIVE-DELIVERY' else [])
    b['writes'] = [a['fit']['writes'][0], *files, *controls]
    b['protected'] = [x for x in b['protected'] if x not in files + controls]
    previous = {k: st[k] for k in ('baseline', 'digest', 'task_digest', 'round', 'dependency_versions', 'active_conflicts')}
    n = dict(baseline=b, digest=digest(b), task_digest=st['task_digest'], round=st['round']+1,
             versions=st['versions']+[previous], verified=[], dependency_versions={}, active_conflicts=st['active_conflicts'])
    o['subtasks'][sid] = n
    artifact_name = 'baseline_' + n['digest']
    o['artifacts'][artifact_name] = dict(path='artifacts/orchestration/'+artifact_name+'.json',
        sha256=digest(b), size=len(enc(b)), assignment_id='MANAGER-G5', generation=5)
    event('subtask.revise', dict(subtask_id=sid, baseline=b, reason='Reviewed selected Task reader successor.'))
    checkpoint(sid, 'definition', before)
    definitions[sid] = b

    before = size()
    fit = copy.deepcopy(a['fit'])
    fit.update(writes=b['writes'], deliverable=b['deliverable'], stop=b['stop'], rationale=b['rationale'])
    context = [dict(path=str(PATH.parent.relative_to(ROOT))+'/artifacts/orchestration/'+artifact_name+'.json', sha256=digest(b)), b['inputs'][0], contract]
    runtime = copy.deepcopy(a['runtime'])
    runtime['evidence'] = [future_ref('native-'+aid+'-capacity.json')]
    receipt = dict(tool='collaboration.send_message', native_id=a['native_id'],
                   artifact_sha256s=[r['sha256'] for r in context], evidence='Dimension placeholder, not an actual receipt.')
    data = dict(assignment_id=aid, role=a['role'], fit=fit, runtime=runtime, context=context,
                receipt=receipt, reason='Exact capacity successor inputs.')
    a.update(fit=fit, runtime=runtime, context=context, input_receipt=receipt,
             baseline=n['digest'], round=n['round'], state='active')
    n['dependency_versions'] = {dep:'0'*64 for dep in b['dependencies']}
    event('assignment.inputs', data)
    checkpoint(sid, 'inputs', before)

    before = size()
    reads = dict(agents_sha256=a['role']['agents_sha256'], role_sha256=a['role']['role_sha256'],
                 evidence='Exact role and current input references read.')
    a['role_reads'] = reads
    event('assignment.reads', dict(assignment_id=aid, role_reads=reads))
    checkpoint(sid, 'reads', before)
    if sid == 'NATIVE-DELIVERY':
        break  # Both remaining readers adopt before further canonical records.

    before = size()
    receipt = dict(tool='collaboration.list_agents', result=dict(agents=[dict(agent_name=a['native_id'], agent_status='completed')]),
                   evidence='Dimension placeholder, not an actual receipt.')
    changes = [dict(path=f, sha256='0'*64) for f in files] if files else copy.deepcopy(o['results'][next(reversed([key for key, result in o['results'].items() if result['assignment_id']==aid]))]['changes'])
    a['observations'].append(dict(receipt=receipt, changes=changes)); a['state']='completed'
    event('assignment.observe', dict(assignment_id=aid, receipt=receipt, changes=changes))
    checkpoint(sid, 'stop', before)
    before = size()
    artifact = aid+'-CAPACITY-RESULT'
    o['artifacts'][artifact] = dict(path='artifacts/orchestration/'+artifact+'.json', sha256='0'*64,
                                   size=2000, assignment_id=aid, generation=5)
    event('artifact.register', dict(assignment_id=aid, artifact_id=artifact,
          source_path=a['fit']['writes'][0]+'/capacity-result.json', sha256='0'*64))
    checkpoint(sid, 'artifact', before)
    before = size()
    rid = 'G5-RESULT-'+sid+'-CAPACITY'
    result = dict(result_id=rid, assignment_id=aid, baseline=n['digest'], round=n['round'],
        acceptance_id=None, artifact_ids=[artifact], changes=changes,
        checks=[future_ref(aid+'-current-checks.json')], limitations=['Original scientific gates remain pending.'])
    o['results'][rid]=result; event('result.record', result)
    checkpoint(sid, 'result', before)
    before = size()
    verification = dict(subtask_id=sid, baseline=n['digest'], round=n['round'], result_id=rid,
        acceptance_id=None, artifacts=[artifact], criteria=[dict(criterion=c,
        evidence='Exact current owner result and manager inspection; affected checks passed.') for c in b['criteria']],
        inspection=[future_ref(aid+'-capacity-inspection.json')])
    n['verified'].append(verification); event('subtask.verify', verification)
    checkpoint(sid, 'verify', before)

print(json.dumps(dict(
    kind='nonexecuting_serialization_dimension_model',
    source=dict(path=str(PATH.relative_to(ROOT)), sha256=hashlib.sha256(RAW).hexdigest()),
    initial_bytes=len(RAW), rows=rows, proposed_definitions=definitions,
    modeled_end=size(), additional_allowance=6000, conservative_end=size()+6000,
    headroom_after_allowance=2000000-size()-6000,
    limits=['Sizing tokens are not observed receipts and are never submitted.',
            'No canonical state, helper, artifact registration, native or publisher call occurs.',
            'All original criteria, prior versions and events remain in the dimension model.',
            '6000 allowance covers capacity stop, actual receipts/responses, extra qualification refs and thin artifact metadata differences.',
            'Full evidence remains in immutable referenced owner files; thin registration leaves are at most2000 bytes for this budget.',
            'Fresh exact real payloads and both state/intent sizes must be checked before every actual event.',
            'Records pure criteria precede native qualification; the temporary adjacent-runner pin gap is explicitly unqualified.',
            'Delivery admission follows genuine native result and six-criterion verification; no dependency exception.',
            'All five physics readers must be installed coherently before Task can cross the old2M threshold.']), indent=2))
