"""Append current engineering evidence without reopening completed plan units."""
from team import *
from track_progress import CMD,PLAN,AUTH
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();assert s['revision']==1451
v=owner.verified_current(s['orchestration'],'NATIVE-TRUST',s,ROOT,TASKDIR);assert v['round']==13 and v['result_id']=='G5-RESULT-NATIVE-R13'
ir=ref(BASE/'native-paired-reader-install-r13-final-manager-inspection.json')
integration=ref(BASE/'native-paired-reader-install-r13-integration.json');terminal=ref(BASE/'native-paired-reader-install-r13-integration-terminal.json')
assert json.loads((ROOT/terminal['path']).read_bytes())['exit_code']==0
seq=0
def call(label,args,payload=None):
    global seq
    seq+=1;argv=CMD+args;started=time.monotonic()
    run=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
    p=BASE/('native-r13-plan-'+str(seq).zfill(2)+'-'+label+'.json')
    with p.open('x') as f:json.dump({'argv':argv,'payload':payload,'returncode':run.returncode,'seconds':time.monotonic()-started,'stdout':run.stdout,'stderr':run.stderr},f,indent=2);f.write('\n')
    result=json.loads(run.stdout)
    assert run.returncode==0 and result['status']=='ok',ref(p)
    return result
initial=call('initial',['show',PLAN]);plan=initial['data']['canonical']
assert plan['revision']==461 and plan['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34
units={t['task_id']:t for t in plan['tasks']};assert units['TASK-007']['status']==units['TASK-008']['status']=='completed' and units['TASK-015']['status']=='in_progress'
for index,(target,rows,level) in enumerate([('TASK-007',v['criteria'][:3],'inspected_only'),('TASK-008',v['criteria'][3:],'targeted_tests_passed')]):
    before=initial if index==0 else call(target+'-before',['show',PLAN]);meta=before['plan'];current=before['data']['canonical'];unit=next(t for t in current['tasks'] if t['task_id']==target)
    assert unit['acceptance_criteria']==[r['criterion'] for r in rows]
    description='Exact criteria: '+' | '.join(unit['acceptance_criteria'])+' Planned verification steps: '+' | '.join(unit['verification_steps'])
    observation=('R13 source/byte applicability inspection preserves the actual R12 eight-boundary/four-import observations under unchanged runner/exporter/runtime/profile and exact unchanged qualification functions. No new native qualification is claimed. Current trusted installer/test children actually exited and reaped. All23 native profiles and every original limit including decimal2000000000 remain unchanged; old whole R12 handoff pins are historical where they name the former adapter.' if target=='TASK-007' else 'Exact installed formal_check.py ce97f4c8 passed14 retained tests with12 equal semantic outcomes; malformed data, unsafe/partial/unapproved axioms, incomplete helpers and protected changes reject. Same-byte staged COMPLETE Logic/Decomposition pairs remain attributable; Decomposition13973rows passed at1028472832B/180.0744s. Actual old environment rejects changed_reference. Independent current target/trust/review and public formal/definition acceptance, including observed full-public runtime, remain pending with their original owners.')
    payload={'evidence_type':'inspection' if target=='TASK-007' else 'test','result_status':'passed','description':description,'locator_or_command':integration['path']+' SHA256 '+integration['sha256']+'; '+ir['path']+' SHA256 '+ir['sha256'],'observed_result':observation+' Canonical G5-RESULT-NATIVE-R13 was verified at Task1451 and all45 material target dispositions passed. This supports only the original engineering mechanism; actual downstream scientific/Research/shared-edition renewal and full33/34/ninepaper completion remain open.','verification_level':level,'observation_source':'agent','summary':'Append exact current R13 engineering evidence with retained R12 applicability; preserve completed unit status and original015 activity.','authority_basis':AUTH}
    call(target+'-apply',['record-evidence',PLAN,target,'--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--input','-'],payload)
    after=call(target+'-after',['show',PLAN]);call(target+'-validate',['validate',PLAN]);assert after['plan']['revision']==meta['revision']+1
    ap=after['data']['canonical'];assert {t['task_id']:t['status'] for t in ap['tasks']}=={t['task_id']:t['status'] for t in plan['tasks']}
    print(json.dumps({'target':target,'revision':after['plan']['revision'],'sha256':after['plan']['sha256'],'status_preserved':'completed','active_original':'TASK-015'}),flush=True)
final=after['data']['canonical']
keys=('task_id','title','action','acceptance_criteria','dependencies','design_basis','parallel_group','phase_id','requirement_ids','risks','target_artifacts','verification_steps')
assert [{k:t[k] for k in keys} for t in final['tasks']]==[{k:t[k] for k in keys} for t in plan['tasks']]
for k in ['requirements','objective','scope','sources','coverage']:assert final[k]==plan[k]
assert state()['revision']==1451
p=BASE/'native-paired-reader-r13-plan-evidence.json'
with p.open('x') as f:json.dump({'status':'two_current_evidence_records_appended','task_revision':1451,'plan_revision':after['plan']['revision'],'plan_sha256':after['plan']['sha256'],'units':['TASK-007','TASK-008'],'unit_statuses_preserved':True,'sole_active_unit':'TASK-015','requirements':33,'units_total':34,'definitions_and_scope_preserved':True,'integration':integration},f,indent=2);f.write('\n')
print(json.dumps({'tracking':ref(p),'plan_revision':after['plan']['revision']}),flush=True)
