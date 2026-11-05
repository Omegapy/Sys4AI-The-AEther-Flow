"""Inspect exact current ACK and retained reading attribution; no public replay."""
from team import *

raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1524
a=s['orchestration']['assignments']['G5-PROJECTOR-RB'];assert a['state']=='active' and a['round']==9
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RB/round9-integrated'
ar=ref(w/'read-acknowledgement.json');assert ar['sha256']=='768f13aa0f4579b7ae338530b286add209104eaa75a95b8230546c0c21afd374'
ack=json.loads((ROOT/ar['path']).read_bytes());seen={}
def check(r):
    p=ROOT/r['path'];data=p.read_bytes();assert hashlib.sha256(data).hexdigest()==r['sha256'],r
    seen[(r['path'],r['sha256'])]=len(data);return data
def read(r):return json.loads(check(r))
assert ack['task_revision_observed']==1524 and ack['task_hash_at_read']==hashlib.sha256(raw).hexdigest()
assert ack['assignment_id']==a['assignment_id'] and ack['native_id']==a['native_id'] and ack['role']==a['role']
assert all(a[k]==v for k,v in ack['own_assignment_read_scope']['observed'].items())
assert ack['own_assignment_read_scope']['writes']==a['fit']['writes'] and ack['own_assignment_read_scope']['context_exact_to_sent_packet']
assert [x['reference'] for x in ack['direct_context']]==a['context'] and len(a['context'])==25
contract=read(ack['contract']);common=read(a['context'][2]);prior=read(ack['prior_read_provenance'])
assert [x['reference'] for x in ack['common_selected_inputs']]==common['selected_inputs'] and len(common['selected_inputs'])==52
assert ack['changed_selected_indices']==[] and ack['common_packet_provenance']['retained_exact']
old={x['index']:x for x in prior['common_selected_inputs']}
for row in ack['common_selected_inputs']:
    assert row['prior_entry']==old[row['index']]
    assert row['reference']==old[row['index']]['reference'] and row['prior_read_scope']==old[row['index']]['read_scope']
    assert row['prior_acknowledgement']==ack['prior_read_provenance']
    assert row['read_scope']=='retained_exact_prior_scope_fresh_whole_file_hash'
guidance={x['reference']['path']:x for x in ack['guidance']};assert len(guidance)==12 and set(contract['required_reads'])<=set(guidance)
oldg={x['reference']['path']:x for x in prior['guidance']}
for path,row in guidance.items():
    assert row['prior_read_scope']==oldg[path]['read_scope'] and row['whole_file_current_hash_verified']
    assert row['read_scope'] in ['fresh_complete_content','retained_exact_prior_complete_content_fresh_hash']
assert ack['writing_order']==['.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md']
assert ack['model_effort']['model']=='gpt-6-astra' and ack['model_effort']['effort']=='xhigh'
settings=read(ack['model_effort']['metadata']);assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in settings['rows']) and not settings['overrides']
for group in ['direct_context','guidance','common_selected_inputs','fresh_nested_evidence']:
    for row in ack[group]:check(row['reference'])
for key in ['material_handoff','own_prior_mapped_review','historical_integrated_review','accepted_current_synthesis']:check(ack[key])
sy=read(ack['accepted_current_synthesis'])
assert sy['current_prerequisites']['selected_inputs']==common['selected_inputs']
assert sy['current_prerequisites']['owner_verifications']==common['current_prerequisite_verifications']
for r in ack['canonical_acceptance_observed']['inspection']:check(r)
assert ack['canonical_acceptance_observed']['acceptance_id']=='G5-ACCEPTANCE-PROJECTOR-R9'
assert ack['historical_and_current_owner_distinction']['read_time_task']==ref(TASKDIR/'task.json')
check(ack['historical_and_current_owner_distinction']['positive_owner_admission'])
assert not ack['readiness_issues'] and not ack['substantive_audit_started'] and not ack['scientific_review_leaves_authored'] and not ack['canonical_writes'] and not ack['nested_agents']
assert ack['public_admission_or_checkpoint_calls']==ack['native_calls']==ack['draft_builds']==0
tr=ref(w/'read-acknowledgement-writer-terminal.json');assert tr['sha256']=='828cd6d1712761aa60305c1aa9b9447812b490170af29abc6c41f96d55c1fff4'
t=read(tr)['return'];assert t['chunk_id']=='9632fa' and t['exit_code']==0 and 'session_id' not in t and json.loads(t['output'])['acknowledgement']==ar
check(ar);assert (TASKDIR/'task.json').read_bytes()==raw
snap=BASE/'projector-final-RB-reader-round9-read-task1524-preimage.json'
with snap.open('xb') as f:f.write(raw)
result={'status':'passed_required_reading_only','task_revision':1524,'task_sha256':hashlib.sha256(raw).hexdigest(),'raw_current_read_preimage':ref(snap),'acknowledgement':ar,'writer_terminal':tr,'role':a['role'],'baseline':a['baseline'],'context_count':25,'guidance_count':12,'selected_count':52,'reference_count':len(seen),'reference_bytes':sum(seen.values()),'mismatches':[], 'prior_reading':ack['prior_read_provenance'],'before_use_limits':ack['before_use_limits'],'exposure_disclosure':ack['exposure_disclosure'],'read_command_failures':ack['read_command_failures'],'truncation_history':ack['truncation_history'],'manager_read_scope':'Full current ACK administrative/semantic and25context/12guidance fields inspected. All52 selected reading modes projected fully; their complete nested prior_entry values exactly equal original prior ACK. Initial oversized prior-entry display was truncated and replaced by full bounded52-row projection plus exact comparison; no fresh manual whole history claim. New actual source/synthesis/positive/typed/resource reads and precise remaining released audit duties are attributable. Hash verification is not semantic validation.','disposition':'New accepted synthesis exposure is authorized after the preserved mapped first assessment. No new initial independence claim. Prior bounded exposure remains historical; no new global/private peer lookup reported. Closed own mapping lookup error is administrative only. No unresolved required input gap.','next':'Commit actual assignment.reads; current public admission/start/interface checkpoints and NEW release remain.'}
p=BASE/'projector-final-RB-reader-round9-read-inspection.json'
with p.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'references':len(seen),'bytes':sum(seen.values())}),flush=True)
