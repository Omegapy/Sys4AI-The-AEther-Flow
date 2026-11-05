"""Conditional observed R6 evidence append for completed012 or013; no lifecycle replay."""
from team import *
from track_progress import CMD, PLAN, AUTH
import argparse
import time

parser = argparse.ArgumentParser()
parser.add_argument('--unit', choices=['TASK-012','TASK-013'], required=True)
parser.add_argument('--bindings-sha256', required=True)
args = parser.parse_args()
stage = args.unit[-3:]
bp = BASE/('pilot-stage'+stage+'-tracking-bindings-reader-round6.json')
assert ref(bp)['sha256'] == args.bindings_sha256
b = json.loads(bp.read_bytes())


def exact(r):
    assert ref(r['path']) == r, r
    return json.loads((ROOT/r['path']).read_bytes())


inspection = exact(b['inspection'])
handoff = exact(b['handoff'])
terminal = exact(b['integration_terminal'])
assessment = exact(b['assessment'])
s = state()
task_ref = ref(TASKDIR/'task.json')
o = s['orchestration']
a = o['assignments']['G5-PILOT-DELIVERY']
assert s['revision'] == b['expected_task_revision'] and s['status'] == 'open'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5 and o['stage'] == 'active'
assert a['round'] == 6 and a['baseline'] == b['baseline'] and a['native_id'] == '/root/migration_manager_g5/pilot_delivery'
assert terminal['actual_terminal']['exit_code'] == 0 and not terminal['actual_terminal'].get('session_id')
assert terminal['revision_after'] == s['revision']
assert assessment['eligible'] and not assessment['pending']
assert inspection['handoff'] == b['handoff']
criteria = o['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
assert len(criteria) == 6 and [x['criterion'] for x in handoff['criteria']] == criteria
if stage == '012':
    assert a['state'] == 'active'
    assert handoff['stage'] == '012' and not handoff['all_six_criteria_complete'] and not handoff['original013_released']
    assert inspection['round'] == 6 and inspection['original_unit'] == 'TASK-012'
    assert len(inspection['criteria']) == 3 and all(x['outcome'] == 'passed within original012' for x in inspection['criteria'])
    registered = artifact_ref('G5-PILOT-DELIVERY-STAGE012-R6')
    selected_criteria = criteria[:3]
else:
    assert a['state'] == 'completed' and handoff['all_six_criteria_supported']
    assert inspection['status'] == 'six_criterion_pilot_inspection_passed_pending_canonical_verification'
    sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
    import orchestration_state as owner
    verified = owner.verified_current(o,'PILOT-DELIVERY',s,ROOT,TASKDIR)
    assert verified['round'] == 6 and verified['result_id'] == 'G5-RESULT-PILOT-DELIVERY-R6'
    registered = artifact_ref('G5-PILOT-DELIVERY-R6-RESULT')
    selected_criteria = criteria[3:]
assert registered == b['registered_artifact'] and registered['sha256'] == b['handoff']['sha256']
assert (ROOT/registered['path']).read_bytes() == (ROOT/b['handoff']['path']).read_bytes()
assert len(b['criterion_observations']) == 3 and all(isinstance(x,str) and x.strip() for x in b['criterion_observations'])
counter = 0


def call(label, argv, payload=None):
    global counter
    counter += 1
    command = CMD + argv
    start = time.monotonic()
    run = subprocess.run(command,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
    p = BASE/('pilot-reader-r6-'+stage+'-plan-'+str(counter).zfill(2)+'-'+label+'.json')
    with p.open('x') as f:
        json.dump({'argv':command,'payload':payload,'returncode':run.returncode,'seconds':time.monotonic()-start,'stdout':run.stdout,'stderr':run.stderr},f,indent=2)
        f.write('\n')
    value = json.loads(run.stdout)
    assert run.returncode == 0 and value['status'] == 'ok', ref(p)
    return value


before = call('before',['show',PLAN])
plan = before['data']['canonical']
assert before['plan']['revision'] == b['expected_plan_revision'] and before['plan']['sha256'] == b['expected_plan_sha256']
assert plan['status'] == 'in_progress' and len(plan['requirements']) == 33 and len(plan['tasks']) == 34
units = {x['task_id']:x for x in plan['tasks']}
assert all(units[k]['status'] == 'completed' for k in ['TASK-009','TASK-012','TASK-013','TASK-014'])
assert [x['task_id'] for x in plan['tasks'] if x['status'] == 'in_progress'] == ['TASK-015']
unit = units[args.unit]
assert unit['acceptance_criteria'] == selected_criteria and len(unit['verification_steps']) == 3
refs = [b['inspection'],b['handoff'],b['integration_terminal'],b['assessment'],registered]
payload = {'evidence_type':'inspection','result_status':'passed',
           'description':'Exact criteria: '+' | '.join(selected_criteria)+' Planned verification: '+' | '.join(unit['verification_steps']),
           'locator_or_command':'; '.join(r['path']+' SHA256 '+r['sha256'] for r in refs),
           'observed_result':' | '.join(b['criterion_observations'])+' Current R6 renewal retains exact previous evidence where applicable. Completed012/013/014 and sole active015 remain; all33requirements/34units/ninepapers and separate later scientific duties are preserved.',
           'verification_level':'runtime_observed','observation_source':'agent',
           'summary':'Append actual current R6 stage'+stage+' observations to completed original unit; no lifecycle replay.',
           'authority_basis':AUTH}
call('apply',['record-evidence',PLAN,args.unit,'--expect-revision',str(before['plan']['revision']),'--expect-sha256',before['plan']['sha256'],'--input','-'],payload)
after = call('after',['show',PLAN])
call('validate',['validate',PLAN])
final = after['data']['canonical']
assert after['plan']['revision'] == before['plan']['revision'] + 1
assert [{k:v for k,v in x.items() if k != 'evidence'} for x in final['tasks']] == [{k:v for k,v in x.items() if k != 'evidence'} for x in plan['tasks']]
for key in ['requirements','objective','scope','sources','coverage']:
    assert final[key] == plan[key]
assert ref(TASKDIR/'task.json') == task_ref
out = {'status':'current_observed_evidence_appended','task_revision':s['revision'],'plan_revision':after['plan']['revision'],'plan_sha256':after['plan']['sha256'],'unit':args.unit,'unit_status':'completed','sole_active_unit':'TASK-015','requirements':33,'units':34,'definitions_scope_statuses_preserved':True,'evidence':refs}
p = BASE/('pilot-stage'+stage+'-plan-evidence-reader-round6.json')
with p.open('x') as f:
    json.dump(out,f,indent=2)
    f.write('\n')
print(json.dumps({'tracking':ref(p),'task_revision':s['revision'],'plan_revision':after['plan']['revision']}),flush=True)
