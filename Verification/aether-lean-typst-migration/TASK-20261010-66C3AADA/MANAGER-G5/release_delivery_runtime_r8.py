"""Inspect the completed read/admission boundary and release only the fixed renewal."""
from operate import *
import datetime
w=BASE.parent/'work/G5-NATIVE-DELIVERY/round8';s=state();assert s['revision']==1087
obs=json.loads((w/'read-stage-observation.json').read_bytes());adm=json.loads((w/'current-admission.json').read_bytes());coverage=json.loads((w/'read-coverage-complete.json').read_bytes());ack=json.loads((w/'read-acknowledgement.json').read_bytes());contract=json.loads((BASE/'contract-G5-NATIVE-DELIVERY-runtime-r8.json').read_bytes())
assert obs['status']=='completed_after_bounded_caller_argument_correction' and obs['task_before']==obs['task_after']==ref(TASKDIR/'task.json')
assert adm['status']=='passed' and adm['snapshot']['sha256']==obs['task_after']['sha256'];assert (ROOT/adm['snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
assert not coverage['deferred_remaining'] and not coverage['context_hash_mismatches']
expected=[x['reference'] for x in ack['context_reads'] if x['read_scope']=='fresh_complete_byte_hash_only_deferred_before_use'];assert [x['reference'] for x in coverage['completed_deferred_reads']]==expected and len(expected)==24
refs={}
def check(rr):
 assert ref(rr['path'])=={k:rr[k] for k in ['path','sha256']};refs[rr['path']]={k:rr[k] for k in ['path','sha256']}
for p in [w/'read-stage-observation.json',w/'current-admission.json',w/'read-coverage-complete.json',w/'read-acknowledgement.json',ROOT/adm['snapshot']['path'],w/'read-stage-first-terminal.json']:check(ref(p))
outputs=[]
for rr in obs['checkpoint_executions']:
 check(rr);v=json.loads((ROOT/rr['path']).read_bytes());assert v['exit_code']==0
 for key in ['stdout','stderr']:check(v[key])
 assert (ROOT/v['stderr']['path']).read_bytes()==b'';outputs.append(json.loads((ROOT/v['stdout']['path']).read_bytes()))
assert outputs[0]==outputs[1] and outputs[0]['returned']==6 and outputs[0]['remaining']==0
assert outputs[2]['requests']==[] and outputs[2]['remaining']==0 and outputs[2]['wake'] is False
old=json.loads((w/'pending-execution.json').read_bytes());retry=json.loads((w/'pending-retry-execution.json').read_bytes());assert old['exit_code']==2
x=old['argv'][:];position=x.index('--payload-file')+1;x[position]=str(pathlib.Path(x[position]).relative_to(ROOT));assert x==retry['argv'];check(retry['original_failed_execution']);check(old['stdout']);check(old['stderr'])
assert json.loads((ROOT/old['stdout']['path']).read_bytes())['error']=='COLLAB_PATH'
for rr in contract['sources']:check(rr)
profiles=json.loads((BASE/'delivery-runtime-successor-r8-preserved-profiles.json').read_bytes())['files'];assert len(profiles)==62
for rr in profiles:check(rr)
for x in outputs[0]['items']:check(x['source']);assert json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
assert ref(contract['installed_change']['path'])['sha256']==contract['installed_change']['preimage_sha256']
interpretation='The six own historical notices and manager R3 timing notice retain their exact historical versions and prior acknowledged dispositions. Original supervisor/owner traversal proposals were adopted through their proper owners, later implementation/consumer evidence established the original pipeline, and R5/R6 qualifications/application readings remain historical. Current R8 renews only the now-affected adapter/profile/runtime bindings and preserves later independent production consumption. No old notice grants a new source change or permits self-consumption.'
inspection={'status':'passed','task_revision':1087,'observation':ref(w/'read-stage-observation.json'),'read_coverage':ref(w/'read-coverage-complete.json'),'admission':ref(w/'current-admission.json'),'reference_count':len(refs),'references':list(refs.values()),'mismatches':[],'actual_stage_terminal':{'session_id':45312,'chunk_id':'82cc32','exit_code':0,'pid':16329,'attribution':'Actual same-native completion reported after its returned command, with no open handles.'},'preserved_first_terminal':ref(w/'read-stage-first-terminal.json'),'correction':'Only failed pending argv absolute payload replaced by equivalent project-relative path; no successful admission/read/digest replay.','historical_disposition':interpretation,'limits':'Read coverage and current lease are separate from native qualification. No adapter/profile/native operation has run.'}
p=BASE/'delivery-runtime-r8-admission-inspection.json'
with p.open('x') as f:json.dump(inspection,f,indent=2);f.write('\n')
release={'kind':'new_substantive_release','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task_revision':1087,'baseline':s['orchestration']['subtasks']['NATIVE-DELIVERY']['digest'],'assignment':'G5-NATIVE-DELIVERY','native_id':'/root/migration_manager_g5/native_delivery','contract':ref(BASE/'contract-G5-NATIVE-DELIVERY-runtime-r8.json'),'read_acknowledgement':ref(w/'read-acknowledgement.json'),'read_commit':ref(BASE/'native-reader-stage-delivery-runtime-r8-reads-execution.json'),'completed_read_coverage':ref(w/'read-coverage-complete.json'),'admission_inspection':ref(p),'provider_binding_inspection':ref(BASE/'delivery-runtime-r8-provider-binding-inspection.json'),'manager_unread_digest':ref(BASE/'delivery-runtime-r8-manager-start-digest.json'),'criteria':contract['criteria'],'installed_change':contract['installed_change'],'instructions':'Execute the complete exact R8 contract now. Preserve the old adapter and all 62 profiles; adopt only the three contracted reference strings with live pre/postimage and genuine admission checks. Through the real public APIs, prepare the new PDF profile, perform exactly the four genuinely affected qualification cases with real terminal evidence/all-page review, create the new combined runtime using actual Native R10, and make required pure current/refusal checks. Preserve every numerical limit, original four criteria, historical attribution and distinct independent consumer. Do not rerun unchanged Native R10 boundary/import campaigns or unaffected 19 lifecycle tests. Report actual script/artifact/process milestones; preserve any failure and correct only affected owned work. Finish remaining participant checkpoints and exact immutable stopped handoff. No additional root/user approval gate.','scope':'Full 33 requirements, 34 units and nine papers retained. No sealed Foundations, new scientific claims, original source edits, other tool/profile changes, canonical Task/Plan/role/knowledge writes, Git mutation or external distribution.'}
p=BASE/'delivery-runtime-r8-NEW-release.json'
with p.open('x') as f:json.dump(release,f,indent=2);f.write('\n')
print(json.dumps({'inspection':release['admission_inspection'],'references':len(refs),'release':ref(p)}),flush=True)
