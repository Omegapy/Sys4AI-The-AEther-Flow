"""Administrative B read gate; private partial bodies remain opaque."""
from team import *
W=TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-B/round3'
def load(p):return json.loads(p.read_bytes())
def two(r):return {k:r[k] for k in ('path','sha256')}
def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();assert s['revision']==1377
a=s['orchestration']['assignments']['G5-FOUNDATIONS-B'];assert a['state']=='active' and a['round']==3
ar=ref(W/'read-acknowledgement.json');assert ar['sha256']=='f0d9d696445622349646e5ab4d5d74e9aeecc9a93b488882fbee5140b85d7688'
v=load(ROOT/ar['path']);c=load(BASE/'contract-G5-FOUNDATIONS-B-round3.json')
assert v['assignment_id']==a['assignment_id'] and v['native_id']==a['native_id'] and v['generation']==5 and v['round']==3
assert v['role']==a['role']==c['role'] and v['scope_retained']['original_criteria']==c['criteria']
assert v['contract']==ref(BASE/'contract-G5-FOUNDATIONS-B-round3.json') and v['baseline']==baseline_ref('FOUNDATIONS')
for key,value in v['current_own_assignment'].items():assert a[key]==value,key
assert v['current_own_grant']['reads']==a['fit']['reads']==c['reads']
assert v['current_own_grant']['writes']==a['fit']['writes']==c['writes']
assert v['current_task_observation']['revision']==1377 and v['current_task_observation']['sha256']==ref(TASKDIR/'task.json')['sha256']
assert v['serialization_observation']['task_revision']==1377 and v['serialization_observation']['own_selected_fields_unchanged'] and v['serialization_observation']['not_a_public_admission']
assert v['required_read_paths']==c['required_reads']
retained=v['retained_exact_full_reads']['references'];assert len(retained)==19 and all(r['matches'] for r in retained)
assert set(c['required_reads'])<={r['path'] for r in retained}
pf=v['retained_exact_plan_fields'];before=load(ROOT/pf['previous_context']['path']);after=load(ROOT/pf['current_context']['path'])
assert all(before[k]==after[k] for k in pf['fields']) and after['revision']==457
checks=v['reference_integrity_checks'];assert len(checks)==205 and all(r['matches'] for r in checks)
index={r['path']:two(r) for r in checks};packet=load(ROOT/v['common_packet']['path'])
assert len(packet['selected_inputs'])==155 and all(index.get(r['path'])==r for r in packet['selected_inputs'])
assert all(index.get(r['path'])==r for r in a['context'])
assert v['common_selected_integrity']['all_exact'] and v['common_selected_integrity']['mismatches']==[]
assert v['unresolved_input_issues']==[] and v['own_preservation']['mismatches']==[]
assert v['own_preservation']['verified_reference_count']==449 and v['own_preservation']['original_existing_file_count']==442
assert v['workload']=={'selected_claims':63,'home_owner_claims':41,'open_owner_obligations':21}
scope=v['scope_retained'];assert (scope['logical_functions'],scope['full_requirements'],scope['plan_units'],scope['manuscripts'])==(6,33,34,9) and not scope['scope_reduced']
assert v['native_settings']['current_model']=='gpt-6-astra' and v['native_settings']['current_effort']=='xhigh' and not v['native_settings']['overrides']
assert not v['independence']['peer_private_content_read']
assert v['actual_new_read_helpers']['all_exit_codes']==0 and v['actual_new_read_helpers']['yielded_sessions']==[]
covered={r['reference']['path'] for r in v['fresh_full_reads']+v['fresh_bounded_reads']}|{r['path'] for r in retained}
assert {r['path'] for r in a['context']}<=covered
refs={}
def walk(x):
    if isinstance(x,dict):
        if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):
            r=two(x);assert r['path'] not in refs or refs[r['path']]==r
            refs[r['path']]=r
        for y in x.values():walk(y)
    elif isinstance(x,list):
        for y in x:walk(y)
walk(v);refs[ar['path']]=ar
total=0
for r in refs.values():
    p=ROOT/r['path']
    with p.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
    assert digest==r['sha256'],r;total+=p.stat().st_size
assert state()['revision']==1377
out=keep('foundations-B-round3-read-inspection.json',{
    'status':'passed_required_read_gate_only','task_revision':1377,'task':ref(TASKDIR/'task.json'),'assignment_id':a['assignment_id'],'native_id':a['native_id'],'acknowledgement':ar,'contract':v['contract'],'baseline':v['baseline'],'common_packet':v['common_packet'],
    'required_read_count':11,'retained_exact_full_guidance_count':19,'fresh_full_read_records':3,'fresh_bounded_read_records':6,'current_context_count':9,'common_selected_references':155,'own_preservation_reported_count':449,
    'reference_count':len(refs),'reference_bytes':total,'mismatches':[],'references':list(refs.values()),'actual_writer_terminal':{'source':'Actual same-native owner message reporting originating tool return','pid':77275,'chunk_id':'09ccc2','exit_code':0,'post_return_chunk':'6c76b6','post_return_ps_exit':1,'active_helpers_reported':[]},
    'manager_reads':['81c5e8 administrative field-shape inventory','3c2176 complete administrative read/retained-order/limit/coverage/own-grant metadata, without expanding private sources/diagnostics/exports/pages'],
    'before_use':v['before_use_duties'],'independence':v['independence'],
    'limits':'Current read/identity gate only. Manager byte-hashed bound acknowledgement/current references and private inventory leaves, without parsing private partial/source/diagnostic/export/page bodies or repeating owner449-file preservation. Historical Plan semantic fields were independently compared exactly. Genuine current producer admission/checkpoints and NEW release precede all scientific/native work; retained source scopes and before-use duties stay explicit.'})
print(json.dumps({'inspection':out,'refs':len(refs),'bytes':total}),flush=True)
