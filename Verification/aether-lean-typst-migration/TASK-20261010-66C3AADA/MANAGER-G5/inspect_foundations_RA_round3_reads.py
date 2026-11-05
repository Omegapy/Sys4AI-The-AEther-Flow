"""Exact required-read phase inspection; no candidate-body or public-owner call."""
from pathlib import Path
import hashlib
import json

ROOT=Path.cwd()
BASE=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
ACK=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-FOUNDATIONS-RA/round3/read-acknowledgement.json'
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
assert ref(ACK)['sha256']=='cde550554819eaad67898d660850c3d40dcad3bb5a9d48d52ff9b90ac24b6766'
ack=json.loads(ACK.read_bytes());contract=json.loads((ROOT/ack['contract']['path']).read_bytes());packet=json.loads((ROOT/ack['common_packet']['path']).read_bytes())
task=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json';state=json.loads(task.read_bytes());assignment=state['orchestration']['assignments']['G5-FOUNDATIONS-RA']
assert state['revision']==1389 and assignment['state']=='active' and assignment['native_id']==ack['native_id']
assert ack['task_id']==state['task_id'] and ack['execution_id']==state['orchestration']['execution_id'] and ack['generation']==5 and ack['round']==3
assert all(ack['role_reads'][key]==assignment['role'][key] for key in ('agents_sha256','role_sha256'))
assert ack['required_guidance_reads_complete'] and ack['role_reads']['full_agents_read'] and ack['role_reads']['full_role_read']
rows=ack['reads'];assert len(rows)==28 and all(row['coverage']=='fresh_full' for row in rows[:-1])
assert rows[-1]['coverage']=='bounded_metadata_and_complete_operative_instructions'
full={row['path']:row for row in rows[:-1]}
assert set(contract['required_reads']) <= set(full)
selected=ack['selected_input_identity_checks']
assert [{k:row[k] for k in ('path','sha256')} for row in selected]==packet['selected_inputs']
assert len(selected)==155==ack['selected_input_count'] and sum(row['bytes'] for row in selected)==ack['selected_input_bytes']==5878359
assert all(row['semantic_credit'] is False for row in selected)
overlap={row['path'] for row in selected if row['coverage']=='fresh_full'}
expected_overlap={'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md',
                  '.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md'}
assert overlap==expected_overlap and overlap<=set(full)
assert all(row['sha256']==full[row['path']]['sha256'] and row['bytes']==full[row['path']]['bytes'] if row['path'] in overlap
           else row['coverage']=='identity_verified_body_before_use' for row in selected)
checked={}
for row in rows+selected+[ack['contract'],ack['baseline'],ack['assigned_candidate'],ack['common_packet']]:
 path=ROOT/row['path'];raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256'],row['path']
 if 'bytes' in row:assert len(raw)==row['bytes']
 checked[row['path']]={'path':row['path'],'sha256':row['sha256'],'bytes':len(raw)}
assert ack['blockers']==ack['selected_input_mismatches']==[]
assert ack['operations']=={'public_validator_calls':0,'collaboration_checkpoint_calls':0,'native_calls':0,'review_verdicts':0,'live_exec_handles':[]}
assert ack['assigned_candidate']['body_deserialized'] is False and not ack['independence']['new_child_private_peer_reads']
assert ack['raw_task_metadata_observation']['public_admission'] is False and ack['raw_task_metadata_observation']['revision']==1388
assert len(ack['before_use_duties'])==5
result={'status':'passed_required_read_phase_only','acknowledgment':ref(ACK),'source':ref(Path(__file__)),
        'actual_owner_writer':{'terminal_chunk':'afeff5','exit_code':0,'provenance':'Actual originating reviewer report'},
        'task_observed':ref(task),'task_revision':1389,'assignment_id':'G5-FOUNDATIONS-RA','contract':{key:ack['contract'][key] for key in ('path','sha256')},
        'manual_scope':'All non-identity fields and28read rows fully read at e444a1;155 direct identity rows compared against complete canonical packet and live bytes, not source-body review.',
        'checked_reference_count':len(checked),'checked_bytes':sum(row['bytes'] for row in checked.values()),'checked_references':list(checked.values()),'mismatches':[],
        'read_disposition':'27full guidance/contract/context reads plus bounded common metadata and complete operative instructions. Five selected inputs overlap those full guidance reads;150selected bodies remain before-use. All155 carry no semantic proof credit.',
        'raw_Task1388':'Historical raw metadata only, not current public admission or an assertion of equality to mutable Task1389.',
        'maintenance_applicability':'All actual acknowledged file bindings remain exact after scoped control-helper changes. Current provider/admission and before-use operative chains remain mandatory.',
        'caller_correction':{'original_inline_tool':'fb7ebd','actual_exit_code':1,'reason':'An inline manager assertion incorrectly required all155identity rows to have before-use labels; five legitimately duplicate already full-read guidance.',
                             'bounded_recovery':'e87ca4 confirmed150before-use/5full guidance, all155semantic_creditfalse; successor checks the exact five-path overlap. No standalone original script existed, no worker evidence changed, and no Task/native operation ran.'},
        'next':'Commit role reads, require current public admission/start-interface checkpoints, then NEW substantive release. No audit/acceptance.'}
out=BASE/'foundations-RA-round3-read-inspection.json'
with out.open('x') as stream:json.dump(result,stream,indent=2);stream.write('\n')
print(json.dumps({'inspection':ref(out),'reference_count':len(checked),'bytes':result['checked_bytes'],'task':ref(task)}))
