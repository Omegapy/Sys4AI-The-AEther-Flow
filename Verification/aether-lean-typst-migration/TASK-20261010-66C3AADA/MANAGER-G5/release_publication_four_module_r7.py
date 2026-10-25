"""Inspect actual current admission/checkpoints and release only the exact source reference edit."""
from team import *
import datetime
w=BASE.parent/'work/G5-PUBLICATION-INPUTS/round7';s=state();assert s['revision']==1246
receipt=json.loads((w/'admission-checkpoint-receipt.json').read_bytes());obs=json.loads((w/'admission-checkpoint-observation.json').read_bytes());adm=json.loads((w/'current-admission.json').read_bytes())
last=receipt['actual_outer_returns'][-1];assert last['chunk_id']=='e0d986' and last['exit_code']==0 and 'session_id' not in last
assert receipt['actual_outer_returns'][0]['session_id']==66011 and receipt['actual_writer_pid']==99435
current=ref(TASKDIR/'task.json');assert current['sha256']==obs['task_before_sha256']==obs['task_after_sha256']==adm['snapshot']['sha256']
assert (ROOT/adm['snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
assert adm['task_record_revision']==1246 and adm['task_record_api']=='source_records.task_record' and adm['current_scope_api']=='source_records.admitted_scope'
assert adm['snapshot_api']=='native_delivery.snapshot' and adm['retained_scope_api']=='source_records.retained_scope'
assert adm['current_admitted_scope']==adm['retained_scope_return']==str(w.parent.relative_to(ROOT)) and not adm['raw_copy_is_admission'] and not adm['snapshot_is_current_lease']
refs={}
def check(value):
    entry={key:value[key] for key in ('path','sha256')};assert ref(entry['path'])==entry;refs[entry['path']]=entry
for name in ['admission-checkpoint-receipt.json','admission-checkpoint-observation.json','current-admission.json','read-acknowledgement.json']:check(ref(w/name))
check(adm['snapshot']);records=[];pids=[]
for row in obs['executions']:
    check(row);execution=json.loads((ROOT/row['path']).read_bytes())
    assert execution['exit_code']==0 and execution['joined'];pids.append(execution['pid'])
    for key in ['stdout','stderr']:check(execution[key])
    assert (ROOT/execution['stderr']['path']).read_bytes()==b''
    records.append(json.loads((ROOT/execution['stdout']['path']).read_bytes()))
assert len(records)==3 and records[0]==records[1] and records[0]['returned']==5 and records[0]['remaining']==0
assert len(records[2]['requests'])==5 and records[2]['remaining']==0 and records[2]['wake'] is False
for item in records[0]['items']:check(item['source'])
assert not obs['source_mutations'] and not obs['native_operations'] and obs['helpers_joined']
contract=json.loads((BASE/'contract-G5-PUBLICATION-INPUTS-four-module-r7.json').read_bytes())
assert ref(contract['installed_change']['path'])['sha256']==contract['installed_change']['preimage_sha256']
for row in contract['sources']:check(row)
dispositions=[
 dict(message_id='G5-PUBLICATION-INPUTS.native_publication_inputs_v1',disposition='Original source and 22 originals remain protected. Accepted R5 source-backed bibliography corrections and actual engineering page evidence are retained; original scientific/full-corpus gates remain separate.'),
 dict(message_id='G5-PUBLICATION-INPUTS.apa_probe_round3',disposition='Original partial surname/date result and failures remain. Attributable R4/R5 corrections resolved date punctuation without promoting R3 partial evidence.'),
 dict(message_id='G5-PUBLICATION-INPUTS.apa_probe_round4',disposition='Original case and same-person ordering findings remain exact history; source-backed R5 correction resolved them. R7 cannot modify citation fields or claim new visual acceptance.'),
 dict(message_id='G5-PUBLICATION-INPUTS.publication_inputs_round5',disposition='Accepted source/README/bibliography and real R5 page evidence remain exact. Only later explicitly authorized pins references change; old native/PDF records retain original profile attribution.'),
 dict(message_id='G5-PUBLICATION-INPUTS.runtime_selection_round6',disposition='Exact prior two-field pins adoption is the immutable R7 preimage. Current R7 may replace only its runtime reference, with complete selected Typst equality and current source preservation. R6 actual no-render outcome and manager reading remain attributed; later PDF/scientific qualification stays separate.')]
assert {x['message_id'] for x in dispositions}=={x['message']['message_id'] for x in records[0]['items']}
inspection=dict(status='passed',task_revision=1246,receipt=ref(w/'admission-checkpoint-receipt.json'),observation=ref(w/'admission-checkpoint-observation.json'),current_admission=ref(w/'current-admission.json'),actual_outer_terminal=last,receipt_digest_terminal=dict(actual_chunk='706569',exit_code=0,attribution='Original native reported actual read-only digest-check terminal'),helper_pids=pids,helpers_joined=True,references=list(refs.values()),reference_count=len(refs),mismatches=[],historical_dispositions=dispositions,manager_reads=['7ecd69 complete current admission/checkpoint/outer receipt','78a36f exact command/stdio/terminal shape','b1c836 all five full exact message bodies/targets/evidence'],limits='Five historical sender-uncertain requests remain wake:false. Source reading and current admission are distinct from transport. No duplicate replay or current native/scientific acceptance.')
p=BASE/'publication-four-module-r7-admission-inspection.json'
with p.open('x') as stream:json.dump(inspection,stream,indent=2);stream.write('\n')
release=dict(kind='new_substantive_release',at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=1246,baseline=s['orchestration']['subtasks']['PUBLICATION-INPUTS']['digest'],assignment='G5-PUBLICATION-INPUTS',native_id='/root/migration_manager_g5/publication_inputs',contract=ref(BASE/'contract-G5-PUBLICATION-INPUTS-four-module-r7.json'),read_acknowledgement=ref(w/'read-acknowledgement.json'),read_commit_execution=ref(BASE/'native-reader-stage-publication-four-module-r7-reads-execution.json'),admission_inspection=ref(p),provider_binding_inspection=ref(BASE/'publication-four-module-r7-provider-binding-inspection.json'),manager_unread_digest=ref(BASE/'publication-four-module-r7-manager-start-digest.json'),criteria=contract['criteria'],installed_change=contract['installed_change'],instructions='Execute the complete bounded R7 contract now: genuine current admission, exact source/Typst/pins applicability, only the declared pins runtime_selection path/hash successor, complete original three criteria, before-candidate/final checkpoints and immutable stopped handoff with actual writer exits. Reuse exact unchanged historical source and page evidence with explicit attribution; no native/render/qualification/proof/PDF operation or sealed Foundations access. Preserve all previous files/failures, decimal2000000000 and other protections. Actual wider source issue returns before expanding the delta; no extra Root approval gate.',scope='All33 requirements/34 units/nine papers/six Foundations functions remain. Later independent PDF/combined consumer, target/scientific/pilot/corpus gates and representative COMPLETE export remain pending.')
p=BASE/'publication-four-module-r7-NEW-release.json'
with p.open('x') as stream:json.dump(release,stream,indent=2);stream.write('\n')
assert state()['revision']==1246
print(json.dumps(dict(inspection=release['admission_inspection'],references=len(refs),release=ref(p))),flush=True)
