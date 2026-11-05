"""Exact final implementer ACK inspection; no semantic/native invocation."""
from team import *
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1528
a=s['orchestration']['assignments']['G5-PROJECTOR-IMPL'];assert a['state']=='active' and a['round']==9
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL/round9-final'
ar=ref(w/'read-acknowledgement.json');assert ar['sha256']=='fde2527342d401faed59864c13931bb9e5324a7655b84dae8b15bb1608403053'
ack=json.loads((ROOT/ar['path']).read_bytes());seen={}
def check(r):
    data=(ROOT/r['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==r['sha256'],r
    seen[(r['path'],r['sha256'])]=len(data);return data
def read(r):return json.loads(check(r))
def walk(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):check({'path':v['path'],'sha256':v['sha256']})
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
assert ack['task_at_read']==ref(TASKDIR/'task.json') and ack['task_revision']==1528
assert ack['role']==a['role'] and ack['native_id']==a['native_id'] and ack['assignment_id']==a['assignment_id']
assert ack['ordered_context']==a['context'] and len(a['context'])==35 and ack['context_matches_committed_assignment']
contract=read(ack['contract']);prepared=read(ack['handoff']);assert prepared['context']==a['context'] and prepared['fit']==a['fit']
assert ack['baseline']==baseline_ref('PROJECTOR') and ack['acceptance_id']==a['acceptance_id']=='G5-ACCEPTANCE-PROJECTOR-R9'
assert [x['path'] for x in ack['required_reads']]==contract['required_reads'] and len(ack['required_reads'])==9
assert len(ack['additional_guidance'])==3 and ack['scope_acknowledgement']['criteria']==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
common=read(a['context'][2]);old=read(ack['retained_exact_readings']['positive_stage_acknowledgement'])
assert ack['selected_inputs']==common['selected_inputs']==old['selected_inputs'] and len(ack['selected_inputs'])==52
assert ack['required_reads']==old['required_reads'] and ack['additional_guidance']==old['additional_guidance']
settings=read(ack['effective_settings']['evidence']);assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in settings['rows']) and not settings['overrides']
rb=ack['review_binding_comparisons'];sc=read(rb['scientific']);nv=read(rb['nonvacuity']);positive=read(rb['positive'])
assert set(sc)==set(nv) and {k for k in sc if sc[k]!=nv[k]}=={'kind','scope'}
assert sorted(k for k in sc if sc[k]==nv[k])==rb['shared_fields_exact']
assert {k:nv[k] for k in ['kind','scope']}==rb['delta_fields']
assert sc['scope']==['assumptions','definitions','instances','coercions','origin','domain','noncircularity'] and sc['decision']=='approved' and not sc['recovery_claim']
assert sc['owner']==rb['approved_distinct_owner'] and sc['owner']['binding']['assignment']=='G5-PROJECTOR-RB' and sc['owner']['binding']['actor']!=a['native_id']
assert all(sc[k]==positive[k] for k in ['exports','target','source_model'])
route=contract['temporary_candidate_route'];assert ack['temporary_candidate_route']==route and ack['route_observation']['direct_context_selects_mutable_path'] is False
assert all(r['path']!=route['path'] for r in a['context']) and sum(r==route['immutable_positive_preimage'] for r in a['context'])==1
assert (ROOT/route['path']).read_bytes()==check(route['immutable_positive_preimage'])==check(ack['route_observation']['canonical_positive'])
assert ref(route['path'])['sha256']==route['expected_initial_sha256']==route['expected_final_sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
assert ack['context_hash_mismatches']==ack['selected_hash_mismatches']==ack['actual_input_issues']==ack['live_helpers']==[]
ops=ack['operations_before_ack'];assert ops['read_and_hash_only'] and ops['only_ack_and_actual_terminal_writes']
assert all(not ops[k] for k in ['public_admission','collaboration_checkpoint','semantic_consumer','native_operation','temporary_mutation','nested_agents','duplicate_curator_collection'])
tr=ref(w/'read-acknowledgement-terminal.json');assert tr['sha256']=='0f8a27865e77a2e3ba9c8c2e7f4fbd816dc3ccc8b91cedb40fe23b48c84b5e20'
t=read(tr);assert t['chunk_id']=='a70374' and t['exit_code']==0 and 'session_id' not in t and json.loads(t['output'])['acknowledgement']==ar
walk(ack);check(ar);assert (TASKDIR/'task.json').read_bytes()==raw
snap=BASE/'projector-IMPL-final-reader-round9-read-task1528-preimage.json'
with snap.open('xb') as f:f.write(raw)
x={'status':'passed_required_reading_only','task_revision':1528,'task_sha256':hashlib.sha256(raw).hexdigest(),'raw_current_read_preimage':ref(snap),'acknowledgement':ar,'writer_terminal':tr,'context_count':35,'required_guidance_count':9,'additional_guidance_count':3,'selected_count':52,'reference_count':len(seen),'reference_bytes':sum(seen.values()),'mismatches':[],'contract':ack['contract'],'role':a['role'],'retained_positive_reading':ack['retained_exact_readings']['positive_stage_acknowledgement'],'before_use_duties':ack['before_use_duties'],'history_disclosures':ack['history_disclosures'],'temporary_route':route,'review_binding_comparisons':rb,'read_scope':'Full current ACK semantic/new-read/bounded/operations/disclosure fields inspected. Initial combined manager display clipped518tokens of retained-context references; complete retained list and35context inventory recovered separately. All52 selected refs exactly equal common and inspected positive ACK; original detailed reading modes remain retained, not a fresh whole-body claim. Genuine current RB owner/leaves and exact route preimages compared. No public/native validation or temporary mutation.','disposition':'No unresolved input issue. Authorized later integrated-review exposure and retained historical context remain attributable; closed186-token worker instruction display gap supported by exact full standalone/embedded equality. Current Task1528 raw read is preserved as immutable historical preimage, not the next public lease.','next':'Commit actual reads, then current public admission/start/interface checkpoints and NEW final-stage release.'}
p=BASE/'projector-IMPL-final-reader-round9-read-inspection.json'
with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'references':len(seen),'bytes':sum(seen.values())}),flush=True)
