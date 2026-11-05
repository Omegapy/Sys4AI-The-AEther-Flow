"""Exact RB read-phase and disclosed administrative-memory disposition inspection."""
from pathlib import Path
import hashlib
import json

ROOT=Path.cwd();BASE=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
TASK=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
WORK=TASK.parent/'artifacts/orchestration/work/G5-FOUNDATIONS-RB/round3'
def ref(path):return {'path':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
ack_path=WORK/'read-acknowledgement.json';assert ref(ack_path)['sha256']=='0bb311b08ec7d3ccd73ef9c9d26f9ccc81a020f48435b04bab27973052e18817'
ack=json.loads(ack_path.read_bytes());contract=json.loads((ROOT/ack['contract']['path']).read_bytes())
state=json.loads(TASK.read_bytes());assert state['revision']==1390
a=state['orchestration']['assignments']['G5-FOUNDATIONS-RB'];assert a['state']=='active' and a['role_reads'] is None and a['native_id']==ack['native_id']
assert ack['round']==a['round']==3 and ack['generation']==5 and ack['function']=='reviewer' and ack['solver_slot']=='B'
assert all(ack['role_reads'][key]==a['role'][key] for key in ('agents_sha256','role_sha256'))
assert ack['role_reads']['full_agents_read'] and ack['role_reads']['full_role_read']
assert ack['criteria_retained_verbatim']==contract['criteria']==state['orchestration']['subtasks']['FOUNDATIONS']['baseline']['criteria']
full=ack['full_reads'];assert len(full)==29 and all(row['read_mode']=='fresh_full' and row['actual_read_chunks'] for row in full)
assert set(contract['required_reads']) <= {row['path'] for row in full}
common=json.loads((ROOT/ack['common_packet']['path']).read_bytes())
integrity=json.loads((ROOT/ack['input_integrity']['path']).read_bytes());selected=integrity['selected_common_inputs']
assert integrity['selected_count']==len(selected)==155 and integrity['selected_bytes']==sum(row['bytes'] for row in selected)==5878359 and integrity['mismatches']==[]
assert [{k:row[k] for k in ('path','sha256')} for row in selected]==common['selected_inputs']
health=json.loads((ROOT/ack['static_collaboration_health']['path']).read_bytes())
assert health['exit_code']==0 and health['stderr']=='' and health['stdout']['ready'] and health['stdout']['owner_profile']=='current'
assert health['stdout']['runtime']=='not-exercised'
disposition_path=BASE/'foundations-RB-round3-administrative-memory-disposition.json'
assert ref(disposition_path)['sha256']=='dda8a627185a347e28403148bbe18d99dffb8f15a6a6f8d571b409ab81efa276'
disposition=json.loads(disposition_path.read_bytes())
assert disposition['acknowledgment']==ref(ack_path) and disposition['disclosure']==ack['independence']['additional_memory_disclosure']
assert not ack['independence']['peer_current_candidate_read'] and not ack['independence']['peer_current_verdict_read'] and not ack['independence']['substantive_first_assessment_written']
assert ack['limits']['native_export_staging_bytes']==2000000000 and ack['limits']['native_sampled_rss_bytes']==4294967296 and ack['limits']['pdf_output_bytes']==134217728
assert len(ack['before_use_due_after_release'])==6
checked={}
for row in full+selected+[ack['contract'],ack['common_packet'],ack['assigned_candidate'],ack['input_integrity'],ack['static_collaboration_health'],ack['independence']['additional_memory_disclosure'],ack['writer_source'],ref(disposition_path)]:
 path=ROOT/row['path'];raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256'],row['path']
 if 'bytes' in row:assert len(raw)==row['bytes']
 checked[row['path']]={'path':row['path'],'sha256':row['sha256'],'bytes':len(raw)}
for row in a['context']:assert ref(ROOT/row['path'])==row
result={'status':'passed_required_read_phase_with_attributable_memory_limitation','assignment_id':'G5-FOUNDATIONS-RB','acknowledgment':ref(ack_path),
        'source':ref(Path(__file__)),'contract':ack['contract'],'task':ref(TASK),'task_revision':1390,
        'manual_read_scope':['8c718e full administrative disclosure','be818d full acknowledgment','bbffa2/7d8ec2 identity schema/count and complete static health'],
        'checked_reference_count':len(checked),'checked_bytes':sum(row['bytes'] for row in checked.values()),'checked_references':list(checked.values()),'mismatches':[],
        'actual_writer':{'terminal_chunk':'753475','exit_code':0,'pid':ack['writer_pid'],'provenance':'Originating reviewer actual tool report'},
        'disposition':ref(disposition_path),'actual_disposition_acknowledgment':{'source':'Actual reviewer message received by manager','complete_read_chunk':'73a45c','sha256':ref(disposition_path)['sha256'],'acknowledged':'No scientific credit, unknown omitted matches, current full contract duties and preserved original disclosure/ack/disposition.'},
        'read_scope':'29complete governing/contract/leaf reads, including only its assigned bounded candidate leaf. Linked substantive source/proof/export/page bodies remain before-use.155direct identities checked, not semantic proof.',
        'limitation':'Additional global administrative memory is explicitly outside the frozen empty project-memory packet; no pristine-context or unseen-output cleanliness claim. Exact current contract governs actual attempts and individual unresolved duties.',
        'health_scope':'Static package health is not public producer admission. Narrow Task1390 metadata is not a lease.',
        'next':'Commit exact role reads, require current public admission/start-interface checkpoints and NEW substantive release. No review verdict or acceptance.'}
out=BASE/'foundations-RB-round3-read-inspection.json'
with out.open('x') as stream:json.dump(result,stream,indent=2);stream.write('\n')
print(json.dumps({'inspection':ref(out),'references':len(checked),'bytes':result['checked_bytes'],'task':ref(TASK)}))
