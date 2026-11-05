"""Conditional observed R5 corpus evidence append for completed014; no lifecycle replay."""
from team import *
from track_progress import CMD, PLAN, AUTH
import argparse
import time

parser = argparse.ArgumentParser()
parser.add_argument('--bindings-sha256', required=True)
args = parser.parse_args()
bp = BASE/'corpus-reader-round5-plan-bindings.json'
assert ref(bp)['sha256'] == args.bindings_sha256
b = json.loads(bp.read_bytes())


def exact(r):
    assert ref(r['path']) == r, r
    return json.loads((ROOT/r['path']).read_bytes())


inspection = exact(b['inspection'])
handoff = exact(b['handoff'])
terminal = exact(b['integration_terminal'])
assessment = exact(b['assessment'])
s = state(); o = s['orchestration']; task_ref = ref(TASKDIR/'task.json')
a = o['assignments']['G5-CORPUS-IMPL']
assert s['revision'] == b['expected_task_revision'] and s['status'] == 'open'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5 and o['stage'] == 'active'
assert a['state'] == 'completed' and a['round'] == 5 and a['baseline'] == b['baseline']
assert a['native_id'] == '/root/migration_manager_g5/corpus_impl' and a['acceptance_id'] == 'G5-ACCEPTANCE-CORPUS-R5'
assert terminal['actual_terminal']['exit_code'] == 0 and not terminal['actual_terminal'].get('session_id')
assert terminal['revision_after'] == s['revision']
if 'stdout' in assessment:
    assert assessment['returncode'] == 0 and not assessment['stderr']
    value=json.loads(assessment['stdout']);assert value['eligible'] and not value['pending']
else:
    assert assessment['current_messages'] == [] and assessment['disposition']
assert inspection['status'] == 'passed' and inspection['owned_processes_stopped'] is True
assert inspection['handoff'] == b['handoff']
assert inspection['installed_map'] == b['installed_map'] and ref(b['installed_map']['path']) == b['installed_map']
criteria = o['subtasks']['CORPUS-INVENTORY']['baseline']['criteria']
assert len(criteria) == 3 and [row['criterion'] for row in inspection['criteria']] == criteria
assert all(isinstance(row['evidence'],str) and row['evidence'].strip() for row in inspection['criteria'])
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
verified = owner.verified_current(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR)
assert verified['round'] == 5 and verified['result_id'] == 'G5-RESULT-CORPUS-R5'
registered = artifact_ref('G5-CORPUS-IMPL-R5-RESULT')
assert registered == b['registered_artifact'] and registered['sha256'] == b['handoff']['sha256']
assert (ROOT/registered['path']).read_bytes() == (ROOT/b['handoff']['path']).read_bytes()
selected_criteria = criteria
assert b['criterion_observations'] == [row['evidence'] for row in inspection['criteria']]
counter = 0


def call(label, argv, payload=None):
    global counter
    counter += 1
    command = CMD + argv
    start = time.monotonic()
    run = subprocess.run(command,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
    p = BASE/('corpus-reader-r5-plan-'+str(counter).zfill(2)+'-'+label+'.json')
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
unit = units['TASK-014']
assert unit['acceptance_criteria'] == selected_criteria and len(unit['verification_steps']) == 3
refs = [b['inspection'],b['handoff'],b['integration_terminal'],b['assessment'],b['installed_map'],registered]
payload = {'evidence_type':'inspection','result_status':'passed',
           'description':'Exact criteria: '+' | '.join(selected_criteria)+' Planned verification: '+' | '.join(unit['verification_steps']),
           'locator_or_command':'; '.join(r['path']+' SHA256 '+r['sha256'] for r in refs),
           'observed_result':' | '.join(b['criterion_observations'])+' Current R5 corpus renewal retains exact previous evidence where applicable. Completed012/013/014 and sole active015 remain; all33requirements/34units/ninepapers and separate later scientific duties are preserved.',
           'verification_level':'runtime_observed','observation_source':'agent',
           'summary':'Append actual current R5 corpus observations to completed original014; no lifecycle replay.',
           'authority_basis':AUTH}
call('apply',['record-evidence',PLAN,'TASK-014','--expect-revision',str(before['plan']['revision']),'--expect-sha256',before['plan']['sha256'],'--input','-'],payload)
after = call('after',['show',PLAN])
call('validate',['validate',PLAN])
final = after['data']['canonical']
assert after['plan']['revision'] == before['plan']['revision'] + 1
assert [{k:v for k,v in x.items() if k != 'evidence'} for x in final['tasks']] == [{k:v for k,v in x.items() if k != 'evidence'} for x in plan['tasks']]
for key in ['requirements','objective','scope','sources','coverage']:
    assert final[key] == plan[key]
assert ref(TASKDIR/'task.json') == task_ref
out = {'status':'current_observed_evidence_appended','task_revision':s['revision'],'plan_revision':after['plan']['revision'],'plan_sha256':after['plan']['sha256'],'unit':'TASK-014','unit_status':'completed','sole_active_unit':'TASK-015','requirements':33,'units':34,'definitions_scope_statuses_preserved':True,'evidence':refs}
p = BASE/'corpus-reader-round5-plan-evidence.json'
with p.open('x') as f:
    json.dump(out,f,indent=2)
    f.write('\n')
print(json.dumps({'tracking':ref(p),'task_revision':s['revision'],'plan_revision':after['plan']['revision']}),flush=True)
