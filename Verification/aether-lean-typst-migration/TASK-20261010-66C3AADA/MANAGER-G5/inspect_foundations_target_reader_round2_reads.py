"""Exact required-reading gate; identities are not substantive target approval."""
from team import *
import collections,datetime
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-FOUNDATIONS-TARGETS';O=W/'round2'
def load(p):return json.loads((ROOT/p).read_bytes())
def two(r):return {k:r[k] for k in ('path','sha256')}
seen={};total=0
def exact(r):
    global total
    p=ROOT/r['path'];key=(r['path'],r['sha256'])
    if key not in seen:
        before=p.stat()
        with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
        after=p.stat();assert (before.st_dev,before.st_ino,before.st_size,before.st_mtime_ns)==(after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns)
        assert h==r['sha256'],r
        seen[key]=dict(two(r),bytes=before.st_size);total+=before.st_size
    if 'bytes' in r:assert seen[key]['bytes']==r['bytes']
def walk(v):
    if isinstance(v,dict):
        if {'path','sha256'}<=set(v):exact(v)
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();tr=ref(TASKDIR/'task.json');assert s['revision']==1588
a=s['orchestration']['assignments']['G5-FOUNDATIONS-TARGETS'];assert a['state']=='active' and a['round']==2
ar=ref(O/'read-acknowledgement.json');termref=ref(O/'read-acknowledgement-terminal.json')
assert ar['sha256']=='5215527743a8fbd3ceb03c71232c76392bad95c9bc4b7744d9dffad8a56c5efd'
assert termref['sha256']=='1ec26334c95af937be49ce4e30877cb6da3199d73f2d043d459b784a718abd3c'
ack=load(ar['path']);term=load(termref['path']);walk(ack);walk(term)
c=load(ack['contract']['path']);packet=load(ack['inputs']['path']);pre=load(ack['prior_own_inventory']['path']);pres=load(ack['preservation']['path'])
walk(pre);walk(pres)
assert ack['current_task']==pre['current_task']==pres['task']==tr and ack['task_revision']==pre['revision']==1588
assert ack['assignment']==a['assignment_id'] and ack['native_id']==a['native_id'] and ack['native_uuid']=='01a17a50-1065-7c03-89ac-3992c05ee49c'
assert ack['baseline']==a['baseline']==c['baseline']['sha256'] and ack['role']==c['role']==a['role']
assert c['criteria']==s['orchestration']['subtasks']['FOUNDATIONS-TARGETS']['baseline']['criteria']
assert {r['reference']['path'] for r in ack['required_reads']}==set(c['required_reads'])
old=load(W/'round1/read-acknowledgement.json');prior={(r['reference']['path'],r['reference']['sha256']):r for r in old['required_reads']}
for r in ack['required_reads']:
    original=prior[(r['reference']['path'],r['reference']['sha256'])]
    assert original['coverage']=='fresh_complete_text' and r['actual_prior_tool']==original['actual_tool']
for r in ack['additional_retained_guidance']:
    original=prior[(r['reference']['path'],r['reference']['sha256'])]
    assert original['coverage']=='fresh_complete_text' and r['personal_prior_tool']==original['actual_tool']
assert len(ack['additional_retained_guidance'])==19
assert [r['reference'] for r in ack['context_reading']]==a['context'] and len(a['context'])==16
for r in ack['context_reading']:
    if r['coverage']=='retained_personal_complete_text_exact_current_bytes':
        original=prior[(r['reference']['path'],r['reference']['sha256'])];assert original['actual_tool']==r['actual_read_provenance']
assert (ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/G5-FOUNDATIONS-TARGETS-R1-RESULT.json').read_bytes()==(W/'round1/final-handoff-v1/result.json').read_bytes()
assert c['instructions']==(BASE/'foundations-target-reader-round2-instructions.md').read_text()
coverage=[]
for r in ack['selected_leaf_coverage_shards']:
    exact(r);v=load(r['path']);coverage+=v['rows'];walk(v)
assert [r['reference'] for r in coverage]==packet['selected_inputs'] and len(coverage)==ack['selected_count']==255
assert dict(collections.Counter(r['mode'] for r in coverage))==ack['coverage_counts']
assert ack['coverage_counts']['opaque_exact_identity_with_explicit_before_use']==239
assert all(r['before_use'] for r in coverage)
for r in coverage:
    if r['mode']=='retained_personal_complete_text_exact_current_bytes':
        original=prior[(r['reference']['path'],r['reference']['sha256'])];assert original['actual_tool']==r['provenance']
identities=[]
for r in pre['input_shards']:
    exact(r);v=load(r['path']);identities+=v['references'];walk(v)
expected={(r['path'],r['sha256']) for r in packet['selected_inputs']+a['context']}
assert {(r['path'],r['sha256']) for r in identities}==expected
assert len(identities)==pre['unique_input_count']==pres['input_refs_checked_again']==264
assert sum(r['bytes'] for r in identities)==pre['input_bytes']==9488708
own=[]
for r in pre['prior_own_shards']:
    exact(r);v=load(r['path']);own+=v['files'];walk(v)
assert len(own)==len({r['path'] for r in own})==pre['prior_own_count']==pres['prior_own_files_checked_again']==319
assert sum(r['bytes'] for r in own)==pre['prior_own_bytes']==pres['prior_own_bytes']==1407070913
assert all(r['path'].startswith(str(W.relative_to(ROOT))+'/') and not r['path'].startswith(str(O.relative_to(ROOT))+'/') for r in own)
assert pre['mismatches']==pres['mismatches']==[]
disposition=load(ack['historical_dispositions']['path']);retained=load(packet['retained_specification']['path'])
assert disposition['count']==len(retained['direct_input_dispositions'])==212
assert disposition['changed_rows']==[r for r in retained['direct_input_dispositions'] if r['identity_changed']]
assert disposition['distinct_reasons']==list(dict.fromkeys(r['reason'] for r in retained['direct_input_dispositions']))
assert disposition['changed']==6 and disposition['unchanged']==206
settings=load(ack['actual_effective_settings']['path']);assert settings['model']=='gpt-6-astra' and settings['effort']=='xhigh' and not settings['overrides_passed']
assert term['actual_ack_writer']=={'tool':'exec_command','chunk':'565f65','exit_code':0,'writer_pid':15804,'session_id':None}
assert term['actual_preflight_writer']['exit_code']==0 and term['receipt_writer_pid']==15849
assert term['no_live_owned_helpers'] and term['no_admission_checkpoint_substantive_or_native_work']
assert all(ack[k]==0 for k in ['new_admission_calls','new_collaboration_checkpoint_calls','new_native_calls','new_strict_reader_calls','canonical_or_shared_writes'])
assert ack['target_authoring'] is False and ack['known_live_helpers']==ack['missing_input_or_material_mismatch']==[]
ps=subprocess.run(['ps','-p','15565,15804,15849','-o','pid=,ppid=,stat=,args='],capture_output=True,text=True);assert ps.returncode==1 and not ps.stdout.strip()
for r in [ar,termref,ref(BASE/'foundations-target-reader-round2-inputs-terminal.json')]:exact(r)
assert ref(TASKDIR/'task.json')==tr
rf=keep('foundations-target-reader-round2-read-reference-check.json',{'references':list(seen.values()),'count':len(seen),'bytes':total,'mismatches':[],'scope':'Current input/guidance/ACK and319prior own byte identities only; no semantic or current public validation claim.'})
inspection=keep('foundations-target-reader-round2-read-inspection.json',{'status':'passed_required_read_gate_only','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task':tr,'revision':1588,'assignment':'G5-FOUNDATIONS-TARGETS','acknowledgement':ar,'terminal':termref,'contract':ack['contract'],'required_reads':len(c['required_reads']),'context_count':16,'selected_count':255,'coverage_counts':ack['coverage_counts'],'prior_own_count':319,'prior_own_bytes':1407070913,'reference_check':rf,'source_read':'9421a2 complete actual ACK serializer, including per-file streaming before/after identity checks and no native/public invocation.','manager_reads':['5340fa full actual terminal and shapes','9589c0 complete operative ACK/limits/before-use/incident fields','7b6c3a complete required reads and all16 context coverage fields','68874c additional8guidance/current preservation/preflight controls','08db6f exact original ACK provenance schema and shard shapes'],'actual_terminal':{'ACK':{'chunk':'565f65','exit_code':0,'pid':15804},'receipt_writer':{'chunk':'2ab504','exit_code':0,'pid':15849,'attribution':'Actual same-owner terminal message'}},'process_check':{'argv':ps.args,'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},'before_use':ack['before_use'],'truncation_accounting':ack['truncation_accounting'],'scope':'Required administrative/current-contract reading only.239selected leaves retain explicit before-use semantic obligations. Current public admission/checkpoints and NEW substantive release precede target/strict/native work; historical R3 acceptance is not current lease/proof credit.'})
spec=keep('foundations-target-reader-round2-reads-spec.json',{'label':'foundations-target-reader-r2-reads','kind':'assignment.reads','data':{'assignment_id':'G5-FOUNDATIONS-TARGETS','role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],'evidence':'Same target R2 ACK5215527743a8fbd3ceb03c71232c76392bad95c9bc4b7744d9dffad8a56c5efd, manager inspection '+inspection['path']+' SHA256 '+inspection['sha256']+'. All11required/16context administrative reads;255selectedrefs with239explicit before-use leaves,319prior own files exact. Actual ACK565f65 and receipt2ab504 exit0, threePIDsabsent. Honest retained personal reads/omitted-content limits preserved.'}},'summary':'Record current same-target R2 required-reading acknowledgment and explicit before-use limits.','evidence':[ar['path']+' SHA256 '+ar['sha256'],inspection['path']+' SHA256 '+inspection['sha256']],'current_summary':'Current CorpusR5 verified; same original independent Foundations target R2 reads complete. Original015/all33requirements/34units/ninepapers remain active; historical acceptedR3 specification retained without current proof/lease credit.','next_step':'Same target current public admission/start/shared-interface/pending, manager inspection and NEW substantive release for affected target preparation; no unchanged native replay.'})
assert ref(TASKDIR/'task.json')==tr
print(json.dumps({'inspection':inspection,'spec':spec,'references':len(seen),'bytes':total}),flush=True)
