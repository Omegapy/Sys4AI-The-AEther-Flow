"""Administrative read and opaque integrity gate; no candidate-body inspection."""
from team import *
W=TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-A/round3'
def load(p):return json.loads(p.read_bytes())
def two(r):return {k:r[k] for k in ('path','sha256')}
def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();assert s['revision']==1377
a=s['orchestration']['assignments']['G5-FOUNDATIONS-A'];assert a['state']=='active' and a['round']==3
ar=ref(W/'read-acknowledgement.json');assert ar['sha256']=='c676f44ecaacb6df9bd8ff65ef0f13e75441bfb554de7c2a674bed5efe617d9b'
v=load(ROOT/ar['path']);c=load(BASE/'contract-G5-FOUNDATIONS-A-round3.json')
assert v['assignment_id']==a['assignment_id'] and v['native_id']==a['native_id']
assert v['generation']==5 and v['round']==3 and v['execution_id']==s['orchestration']['execution_id']
assert v['role']==a['role']==c['role'] and v['criteria']==c['criteria']
assert v['contract']==ref(BASE/'contract-G5-FOUNDATIONS-A-round3.json')
assert v['baseline']==baseline_ref('FOUNDATIONS') and v['exact_context']==a['context']
assert v['current_task_observation']['revision']==1377 and v['current_task_observation']['sha256']==ref(TASKDIR/'task.json')['sha256']
for key in ('assignment_id','native_id','state','round','function','baseline','input_receipt'):
    assert v['current_task_observation']['own_assignment'][key]==a[key],key
assert v['current_task_observation']['own_context_matches_prepared']
assert [r['path'] for r in v['required_reads']]==c['required_reads']
assert sum(r['read_kind']=='fresh_full' for r in v['required_reads'])==3
assert sum(r['read_kind']=='retained_exact_full' for r in v['required_reads'])==8
assert v['settings']['model']=='gpt-6-astra' and v['settings']['reasoning_effort']=='xhigh'
assert v['settings']['same_original_native'] and not v['settings']['override_or_replacement']
assert v['workload']['selected_claims']==63 and v['workload']['home_owner_claims']==41 and v['workload']['open_owner_obligations']==21
assert (v['workload']['logical_functions'],v['workload']['full_requirements'],v['workload']['full_units'],v['workload']['papers'])==(6,33,34,9)
assert v['issues']==[] and v['coverage_summary']['mismatches']==[]
assert not v['independence']['peer_private_payload_read'] and not v['independence']['peer_foundations_namespace_read'] and not v['independence']['broad_memory_or_task_history_recovery'] and not v['independence']['pristine_context_claim']
integrity=load(ROOT/v['reference_coverage']['path']);assert ref(ROOT/v['reference_coverage']['path'])==v['reference_coverage']
packet=load(ROOT/v['common_packet']['path'])
assert [r['reference'] for r in integrity['selected_inputs']]==packet['selected_inputs']
assert len(integrity['selected_inputs'])==155 and all(r['hash_verified'] for r in integrity['selected_inputs'])
assert integrity['context']==a['context'] and integrity['required_reads']==v['required_reads'] and integrity['mismatches']==[]
assert len(integrity['own_stop_links_checked_opaque'])==29
assert v['before_use_deferred']['references']==v['reference_coverage']
read_paths={r['path'] for r in v['fresh_full_reads']+v['retained_exact_reads']}|{r['reference']['path'] for r in v['bounded_reads']}
assert {r['path'] for r in a['context']}<=read_paths
refs={}
def walk(x):
    if isinstance(x,dict):
        if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):
            r=two(x);assert r['path'] not in refs or refs[r['path']]==r
            refs[r['path']]=r
        for y in x.values():walk(y)
    elif isinstance(x,list):
        for y in x:walk(y)
walk(v);walk(integrity);refs[ar['path']]=ar
total=0
for r in refs.values():
    p=ROOT/r['path']
    with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
    assert actual==r['sha256'],r
    total+=p.stat().st_size
# Candidate/private sources were byte-hashed only; none were deserialized/displayed.
assert state()['revision']==1377
out=keep('foundations-A-round3-read-inspection.json',{
    'status':'passed_required_read_gate_only','task_revision':1377,'task':ref(TASKDIR/'task.json'),'assignment_id':a['assignment_id'],'native_id':a['native_id'],'acknowledgement':ar,'contract':v['contract'],'baseline':v['baseline'],'common_packet':v['common_packet'],'integrity':v['reference_coverage'],
    'required_reads':{'total':11,'fresh_full':3,'retained_exact_full':8},'current_context_count':9,'common_selected_references':155,'own_stop_links_opaque':29,'reference_count':len(refs),'reference_bytes':total,'mismatches':[],'references':list(refs.values()),
    'actual_writer_terminal':{'source':'Actual same-native owner message reporting its tool return','pid':77203,'chunk_id':'bd8faa','exit_code':0,'active_helpers_reported':[]},
    'manager_reads':['81cf61 administrative field-shape inventory only','5419be all administrative read/limit/order/required-field metadata; no linked private body read','b0f03b integrity schema and exact before-use reference shape'],
    'limits':'Required read/identity gate only. Current raw own Task observation is not public producer admission. A full SOUL display omission was boundedly recovered and attributed; original retained read scopes persist. The before_use_deferred.references field is one path/sha256 reference to full155-entry coverage, not a count of two deferred files. Candidate arguments/diagnostics/exports/pages remain sealed. Current public producer admission/checkpoints and NEW release remain mandatory before scientific/native work.',
    'before_use':v['before_use_deferred'],'independence':v['independence']})
print(json.dumps({'inspection':out,'refs':len(refs),'bytes':total}),flush=True)
