"""Inspect real participant admission/checkpoints and issue the two own releases."""
from team import *
import datetime
s=state();assert s['revision']==1114
raw=(TASKDIR/'task.json').read_bytes();task_hash=hashlib.sha256(raw).hexdigest()
assert task_hash=='38a6c70db21b1bd9eaaecdda04e15c566e6362d7e6245f5408d9f8995e9aa6f0'
grant_ref=ref(BASE/'projector-solvers-runtime-round7-committed-grant-exclusion.json')
assert grant_ref['sha256']=='9d26490c18b612a0cef8e1c3b8cfa153d7b4b249528dbaaf6598f131815e2dbd'
grant=json.loads((ROOT/grant_ref['path']).read_bytes());assert grant['task_revision']==1114 and grant['task_sha256']==task_hash
assert grant['trusted_closure_refs']==234 and not grant['overlaps'] and not any(grant['forbidden_entry_counts'].values())
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
records={}
for slot in ['A','B']:
 aid='G5-PROJECTOR-'+slot;a=s['orchestration']['assignments'][aid];w=TASKDIR/'artifacts/orchestration/work'/aid/'round7'
 assert a['state']=='active' and a['round']==7 and a['baseline']==s['orchestration']['subtasks']['PROJECTOR']['digest']
 read_ref=ref(BASE/('projector-'+slot+'-runtime-round7-read-inspection.json'));ri=load(ROOT/read_ref['path'])
 assert ri['status']=='passed_for_read_commit' and not ri['mismatches']
 ad=load(w/'admission-result.json');refs={}
 def add(rr):
  assert ref(rr['path'])=={k:rr[k] for k in ['path','sha256']},rr
  refs[(rr['path'],rr['sha256'])]={k:rr[k] for k in ['path','sha256']}
 if slot=='A':
  assert ad['status']=='passed' and ad['revision']==1114 and ad['native_calls']==0 and ad['process_entry_attempts']==[]
  owner=load(ROOT/ad['owner']['path']);add(ad['owner']);snapshot=ad['admission']
  assert ad['public_calls']==['source_records.admitted_scope(binding)','source_records.task_record(binding)','source_records.task_record(binding, admission)','source_records.retained_scope(binding, admission)','records_v2.owner(owner, current=True, writer_paths=...)']
  returns=load(w/'admission-checkpoint-tool-returns.json')
  assert returns['admission']['initial']['session_id']==13246 and returns['admission']['terminal']['chunk_id']=='63b149'
  assert returns['admission']['terminal']['exit_code']==0 and 'session_id' not in returns['admission']['terminal']
  assert json.loads(returns['admission']['terminal']['output'])['result']==ref(w/'admission-result.json')
  assert returns['all_launched_operations_terminal'] and not returns['live_handles']
  checkpoints=[]
  for name,prefix in [('checkpoint-start.json','start'),('checkpoint-interface.json','interface')]:
   cp=load(w/name);assert cp['task_revision']==1114 and cp['status']=='complete_empty' and len(cp['digest_pages'])==1
   d=cp['digest_pages'][0];p=cp['pending']
   for record,kind in [(d,'digest'),(p,'pending')]:
    actual=record['actual_exec_return'];assert actual==returns['checkpoint_returns'][prefix+'_'+kind] and actual['exit_code']==0
    assert json.loads(actual['output'])==record['result']
   assert '--unread' in d['argv'] and d['result']['items']==[] and d['result']['returned']==d['result']['remaining']==d['result']['total']==0
   assert p['result']['requests']==[] and p['result']['remaining']==0
   add(ref(w/name));checkpoints.append(dict(record=ref(w/name),kind='unread_digest_and_explicit_pending',visible_unread=0,pending=0,actual_child_exits=[0,0]))
  terminal=dict(admission_session=13246,admission_chunk='63b149',admission_exit=0,checkpoint_children=4,checkpoint_exits=[0,0,0,0],packaging_chunk='f72fa1',packaging_exit=0)
  sources=['admission-result.json','admission-checkpoint-tool-returns.json','admission_checkpoint.py']
 else:
  assert ad['status']=='current_public_admission_snapshot_reopen_and_current_owner_passed' and ad['task_revision']==1114 and not ad['native_process_attempts']
  owner=ad['owner'];snapshot=owner['admission'];returns=load(w/'admission-checkpoint-tool-results.json')
  assert returns['admission'][0]['session_id']==5084 and returns['admission'][-1]['chunk_id']=='8337b1' and returns['admission'][-1]['exit_code']==0
  assert json.loads(returns['admission'][-1]['output'])['result']==ref(w/'admission-result.json')
  assert returns['checkpoints'][0]['session_id']==98787 and returns['checkpoints'][-1]['chunk_id']=='1e844a' and returns['checkpoints'][-1]['exit_code']==0
  observed=[json.loads(line)['child_result'] for chunk in returns['checkpoints'] for line in chunk['output'].splitlines() if 'child_result' in json.loads(line)]
  assert len(observed)==6
  checkpoints=[];allchildren=[]
  for name in ['before-start-resume-checkpoint.json','before-shared-interface-checkpoint.json']:
   cp=load(w/name);assert cp['task_revision']==1114 and cp['status']=='complete_empty' and cp['error'] is None
   children=cp['actual_children'];assert len(children)==3;allchildren+=children
   for child in children:
    assert child['exit_code']==0 and child['stderr']==''
    value=json.loads(child['stdout'])
    if 'items'in value:assert value['items']==[] and value['returned']==value['remaining']==value['total']==0
    else:assert value['requests']==[] and value['remaining']==0
   add(ref(w/name));checkpoints.append(dict(record=ref(w/name),kind='full_visible_and_unread_digest_plus_explicit_pending',visible=0,unread=0,pending=0,actual_child_exits=[0,0,0]))
  assert allchildren==observed
  assert returns['bounded_read_failure']['exit_code']==2
  terminal=dict(admission_session=5084,admission_chunk='8337b1',admission_exit=0,checkpoint_session=98787,checkpoint_chunk='1e844a',checkpoint_exit=0,checkpoint_children=6,checkpoint_child_exits=[0]*6)
  sources=['admission-result.json','admission-checkpoint-tool-results.json']
 assert owner['binding']['actor']==a['native_id'] and owner['binding']['assignment']==aid and owner['baseline']==a['baseline']
 assert owner['admission']==snapshot and snapshot['sha256']==task_hash and (ROOT/snapshot['path']).read_bytes()==raw
 assert ad['scope']==a['fit']['writes'][0]
 for rr in a['context']+[read_ref,ri['acknowledgement'],snapshot,grant_ref]:add(rr)
 for name in sources:add(ref(w/name))
 inspection=keep('projector-'+slot+'-runtime-round7-admission-inspection.json',dict(status='passed_for_substantive_release',task_revision=1114,
  assignment=aid,native_id=a['native_id'],baseline=a['baseline'],admission=ref(w/'admission-result.json'),snapshot=snapshot,
  read_inspection=read_ref,grant_check=grant_ref,checkpoints=checkpoints,actual_terminals=terminal,
  references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],
  inspection='Complete admission and actual checkpoint/outer return records read; saved exact snapshots match stable Task 1114. A admission source fully inspected; B public-call result and actual originating-owner tool returns are separately attributed, not a claimed manager source read or producer invocation. Empty unread evidence for A supplies no blanket full-visible absence claim. No native/statement/proof/draft acceptance inferred.',
  limits='Only the current admission/checkpoint/read/grant gates passed. Actual qualified producer inputs, native outputs, mathematical/current typed and all-page delivery gates remain substantive owner work.'))
 contract_ref=ref(BASE/('contract-'+aid+'-runtime-round7.json'));contract=load(ROOT/contract_ref['path'])
 assert contract_ref in a['context'] and contract['writes']==a['fit']['writes'] and contract['criteria']==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
 records[slot]=(a,contract_ref,contract,snapshot,inspection)
assert (TASKDIR/'task.json').read_bytes()==raw
for slot,(a,contract_ref,contract,snapshot,inspection) in records.items():
 release=keep('projector-'+slot+'-runtime-round7-NEW-release.json',dict(kind='new_substantive_release',at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
  task_revision=1114,assignment=a['assignment_id'],native_id=a['native_id'],baseline=a['baseline'],contract=contract_ref,
  common_packet=ref(BASE/'inputs-G5-PROJECTOR-round7.json'),read_commit=ref(BASE/('native-reader-stage-projector-'+slot+'-runtime-round7-reads-execution.json')),
  admission_inspection=inspection,current_snapshot=snapshot,committed_grant_check=grant_ref,criteria=contract['criteria'],writes=contract['writes'],
  instructions='Execute your complete exact current round7 contract now. Preserve own source/mathematics and all prior files; renew genuinely affected current qualified native/typed and research-draft delivery evidence through actual public producers and own binding. Current profile/qualification/trusted-write checks remain required before use. Do not repeat settled qualifications or change protected tools, sources, profiles or caps. Preserve full original proposal criteria with later genuine reviewer/senior/implementer formal and causal-negative duties explicit; statement success is proof-unverified. Complete remaining before-revision/final checkpoints, every delivered page review, actual resource and helper/writer terminals. Seal the final exact candidate and stop all owned helpers/writes. Return only path/hash/status until complete current canonical candidate set; no other current proposal, verdict or Foundations access. No extra root approval gate.',
  scope='Same original six-function team; all 33 requirements, 34 units and nine papers preserved. No canonical ledger/shared source/knowledge/Git mutation, nested agent or external distribution.',
  provenance='Retain exact own read acknowledgement and its stated limits in final handoff. Same-origin current renewal makes no new independent initial-pass claim.'))
 print(json.dumps(dict(slot=slot,inspection=inspection,release=release)),flush=True)
