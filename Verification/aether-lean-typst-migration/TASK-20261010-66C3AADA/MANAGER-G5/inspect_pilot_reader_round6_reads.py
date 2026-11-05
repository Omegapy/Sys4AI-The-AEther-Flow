"""Actual R6 ACK inspection and missing read-event preparation; no admission/release."""
from team import *


def keep(name,value):
    p=BASE/name
    with p.open('x') as f:
        json.dump(value,f,indent=2)
        f.write('\n')
    return ref(p)


def read(r):
    assert ref(r['path'])==r,r
    return json.loads((ROOT/r['path']).read_bytes())


d=BASE.parent/'work/G5-PILOT-DELIVERY/round6'
ar=ref(d/'read-acknowledgement.json')
assert ar['sha256']=='5576ca39a2ae64a4e82b21b2409b227f0d51061b885a7f41419518bab3333433'
ack=read(ar)
tr=ref(d/'read-acknowledgement-terminal-observations.json')
assert tr['sha256']=='674405b15da230a5cec3604a3e6dbabd99eaa4c9e1323d2b6bda4c8cfc6424a8'
terminal=read(tr)
s=state()
initial=ref(TASKDIR/'task.json')
assert s['revision']==1535 and s['status']=='open'
o=s['orchestration']
assert o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
a=o['assignments']['G5-PILOT-DELIVERY']
assert a['state']=='active' and a['round']==6 and a['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert ack['task_revision']==1535 and ack['round']==6 and ack['task_before']==ack['task_after']==initial
assert ack['assignment_id']==a['assignment_id'] and ack['native_id']==a['native_id']
assert ack['native_thread_id']=='01a1430c-9c2b-7731-b0db-1fc44618f1c6'
assert ack['own_assignment_identity']['baseline']==ack['baseline']['sha256']==a['baseline']
assert ack['baseline']==baseline_ref('PILOT-DELIVERY')
assert ack['role']==a['role'] and ack['contexts_in_canonical_order']==a['context']
contract=read(ack['contract'])
assert ack['contract']==ref(BASE/'contract-G5-PILOT-DELIVERY-reader-round6.json')
assert ack['criteria']==contract['criteria']==o['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
assert ack['write_grants']==contract['writes']==a['fit']['writes'] and ack['protected']==contract['protected']
packet=read(ack['input_packet'])
assert packet['context']==a['context'] and len(a['context'])==6
assert [x['index'] for x in ack['context_read_provenance']]==list(range(6))
assert [x['reference'] for x in ack['context_read_provenance']]==a['context']
assert ack['selected_source_count']==69 and ack['selected_source_mismatches']==[]
assert [x['source_index'] for x in ack['source_reads']]==list(range(69))
assert [x['reference'] for x in ack['source_reads']]==contract['sources']
assert set(contract['required_reads']) <= {x['reference']['path'] for x in ack['required_guidance']}
assert ack['settings']['model']=='gpt-6-astra' and ack['settings']['reasoning_effort']=='xhigh' and ack['settings']['override'] is False
settings=read(ack['current_native_settings']['reference'])
post=read(ref(BASE/'pilot-delivery-reader-round6-post-followup.json'))
assert post['settings_equal'] and post['model_override'] is False
assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in post['native_registry_rows'])
assert post['native_registry_rows']==settings['rows']
assert ack['ordered_writing_reads']['sequence']==['communication65d2f1','physics8488dc plus missing spans227332/ba3d21','complete adapter reread469ddd','complete current contract/all69refs4d3552']
physics=next(x for x in ack['required_guidance'] if x['reference']['path']=='.agents/skills/communication-physics-writing/SKILL.md')
assert physics['reference']['sha256']=='867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87'
prior_refs=ack['retained_read_provenance']
assert len(prior_refs)==1
prior=read(prior_refs[0])
for row in ack['source_reads']:
    if 'prior_source_index' in row:
        assert row['retained_provenance']==prior_refs[0]
        assert prior['source_reads'][row['prior_source_index']]['reference']==row['reference']
assert ack['source_reads'][60]['reference']==ref('tools/physics/formal_check.py')
assert ack['source_reads'][60]['mode']=='fresh_integrity_only_affected_before_use_read_pending'
assert ack['before_use_duties'] and len(ack['four_checkpoint_plan'])==4
assert ack['research_preimages']['matched_count']==10
preimages=read(ack['research_preimages']['reference'])
assert ack['research_preimages']['files']==preimages['files'] and len(preimages['files'])==10
assert ack['concrete_read_issues']==[] and ack['live_shell_handles']==[]
exposure=ack['exposure_and_display_limits']
assert exposure['current_new_unrelated_exposure_observed'] is False and exposure['pristine_context_claim'] is False
historical=read(exposure['historical_r5_disposition'])
assert historical['status']=='bounded_continuation_supported_before_read_commit'
returns=terminal['returns']
assert returns['failed_ack_writer']['chunk_id']=='965105' and returns['failed_ack_writer']['exit_code']==1
assert 'FileNotFoundError' in returns['failed_ack_writer']['output']
assert returns['reference_path_correction']['chunk_id']=='d8021a' and returns['reference_path_correction']['exit_code']==0
writer=returns['ack_writer']
assert writer['chunk_id']=='72796d' and writer['exit_code']==0 and not writer.get('session_id')
emitted=json.loads(writer['output'])
assert {k:emitted[k] for k in ('path','sha256')}==ar and emitted['bytes']==(ROOT/ar['path']).stat().st_size
assert emitted['writer_pid']==ack['acknowledgement_writer']['pid']==67396
assert emitted['owned_live_handles']==[] and emitted['task_revision']==1535
assert emitted['task_before_sha256']==emitted['task_after_sha256']==initial['sha256']
snapshot=ref(BASE/'pilot-reader-r6-task-at-inputs1535.json')
assert snapshot['sha256']==initial['sha256'] and (ROOT/snapshot['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
refs={}


def walk(value):
    if isinstance(value,dict):
        if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):
            r={k:value[k] for k in ('path','sha256')}
            refs[(r['path'],r['sha256'])]=r
        for child in value.values():
            walk(child)
    elif isinstance(value,list):
        for child in value:
            walk(child)


for value in (ack,ar,tr,snapshot):
    walk(value)
for r in refs.values():
    assert ref(r['path'])==r,r
total=sum((ROOT/r['path']).stat().st_size for r in refs.values())
disposition=keep('pilot-reader-round6-required-read-disposition.json',{
    'status':'bounded_current_read_scope_accepted_before_read_commit','acknowledgement':ar,'writer_terminal':tr,
    'historical_exposure':exposure['historical_r5_disposition'],
    'current_exposure_report':'No current unrelated exposure observed by the owner; no pristine historical context claim. Original604779/7c1403b9 scope and unknowns remain attributable.',
    'display_scope':'All current ACK fields, all69 source-reading rows and required guidance/ordered coverage inspected. Manager729bca terminal-transcript display was truncated; selected actual return metadata and successful writer/failure/correction were recovered atc6f1b0. No full reread of embedded historical transcript bodies is claimed.',
    'retained_attribution':'The R5 ACK binds prior source-reading history. The later R5 final handoff is separately retained as the same owner self-authored completed product and actual final receipt; the earlier ACK is not an attestation that this later final artifact had already been read.',
    'pending_before_use':ack['before_use_duties'],
    'limits':'Only required-read gate supported. Actual current admission/checkpoints, changed formal-reader before-use read, accountable correspondence and new012 release remain required. No native/public acceptance replay or new scientific finding.'})
inspection=keep('pilot-delivery-read-inspection-reader-round6.json',{
    'status':'passed','task_revision':1535,'round':6,'baseline':a['baseline'],'acknowledgement':ar,
    'writer_receipt':tr,'writer_terminal':writer,'observer_terminal_report':{'source':'Actual owner message after observer exited','pid':67419,'chunk_id':'3b0f24','exit_code':0,'session_id':None},
    'contract':ack['contract'],'task_at_reads':snapshot,'selected_sources':69,'ordered_contexts':6,'research_preimages':10,
    'direct_reference_count':len(refs),'bytes_rehashed':total,'mismatches':[],
    'read_provenance':'Fresh complete current science/role/contract reads, bounded operational metadata and exact retained prior reads remain explicitly distinct. All source rows read in4c6932/715c5d/3ae8ba, required-guidance and actual terminal metadata inc6f1b0. No recursive child-content claim.',
    'scope_exposure_disposition':disposition,'scope_limits':ack['before_use_duties'],
    'direct_references':list(refs.values()),'public_or_native_validator_calls':0,
    'next':'Commit missing assignment.reads; authorize checkpoint-only current admission/start/interface. NEW012 substantive release remains separate.'})
request=keep('pilot-delivery-reader-round6-reads-request.json',{
    'label':'pilot-delivery-reader-round6-reads','kind':'assignment.reads',
    'data':{'assignment_id':a['assignment_id'],'role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],
        'evidence':'Actual same-native R6 ACK '+ar['path']+' SHA256 '+ar['sha256']+'; manager inspection '+inspection['sha256']+'. All6 contexts/69 selected source hashes/10Research preimages exact. Fresh complete, bounded and retained coverage is explicit; physics/adapter order recovered, changed formal reader remains before-use duty. Actual ACK writer72796d exit0; local pre-write965105 failure corrected through authoritative2aae58dc reference and preserved. Historical604779 disposition retained; no new unrelated exposure reported or pristine-context claim. Current admission/checkpoints and NEW012 release remain next.'}},
    'summary':'Commit inspected current required reads for the same pilot R6 owner; no substantive release.',
    'evidence':[inspection['path']+' SHA256 '+inspection['sha256'],disposition['path']+' SHA256 '+disposition['sha256']],
    'current_summary':'Current PROJECTOR R9 verified; same pilot affected renewal follows unchanged six criteria/two roots. Completed012/013/014 and sole active015/all33requirements/34units/ninepapers retained.',
    'next_step':'Obtain genuine current admitted start/interface checkpoints, inspect actual returns and issue NEW stage012 release only.'})
assert state()==s and ref(TASKDIR/'task.json')==initial
print(json.dumps({'inspection':inspection,'disposition':disposition,'request':request,'reference_count':len(refs),'bytes':total}),flush=True)
