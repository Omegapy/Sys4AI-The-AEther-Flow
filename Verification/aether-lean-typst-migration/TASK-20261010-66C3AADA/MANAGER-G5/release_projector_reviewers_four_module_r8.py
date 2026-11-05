from team import *
import datetime
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1296
th=hashlib.sha256(raw).hexdigest();assert th=='f6362a5e6342031fd4167ac49d2cf743d2b5dbb58517af5fd46f41693edb7ec8'
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
def empty(v):
 assert v['remaining']==0
 if 'items'in v:assert v['items']==[] and v['returned']==v['total']==0
 else:assert v['requests']==[] and not v['wake']
gr=ref(BASE/'projector-reviewers-four-module-round8-committed-grant-exclusion.json');g=load(ROOT/gr['path']);assert gr['sha256']=='9d64ca0f8bac34bed0adc9f540766328435a83bc0ca2afc8eb0a905cea308144' and g['task_sha256']==th and g['trusted_closure_refs']==244 and not g['overlaps'] and not any(g['forbidden_entry_counts'].values())
m=load(BASE/'projector-round8-reviewers-manager-start-interface-checkpoint.json');old=load(BASE/'projector-round8-manager-start-interface-checkpoint.json');assert m['items']==old['items'] and m['pending']==old['pending'] and m['task_sha256']==th
for c in m['actual_children']:assert c['returncode']==0 and not c['stderr']
keep('projector-round8-reviewers-manager-checkpoint-reading.json',dict(checkpoint=ref(BASE/'projector-round8-reviewers-manager-start-interface-checkpoint.json'),prior_complete_reading=ref(BASE/'projector-round8-manager-start-interface-reading.json'),task_revision=1296,items_exactly_equal=True,pending_empty=True,actual_outer={'session_id':75347,'chunk_id':'925504','exit_code':0},disposition='One exact previously fully read manager/senior-only historical R4 timing item and all handling fields are unchanged. Preserve its earlier bounded exposure disposition for future senior; do not relay as current reviewer scientific input. No new material source or acceptance.'))
releases=[]
for slot in ['A','B']:
 aid='G5-PROJECTOR-R'+slot;a=s['orchestration']['assignments'][aid];w=TASKDIR/'artifacts/orchestration/work'/aid/'round8';assert a['round']==8 and a['state']=='active'
 ri=ref(BASE/f'projector-R{slot}-four-module-round8-read-inspection.json');reading=load(ROOT/ri['path']);assert reading['status']=='passed_for_required_read_commit' and not reading['mismatches']
 refs={}
 def add(r):
  r={k:r[k] for k in ['path','sha256']};assert ref(r['path'])==r;refs[(r['path'],r['sha256'])]=r
 def child(rr):
  add(rr);v=load(ROOT/rr['path']);assert v['exit_code']==0 and v['stderr']==''
  argv=v['command'];assert argv[argv.index('--assignment')+1]==aid and argv[argv.index('--actor')+1]==a['native_id']
  before=v.get('task_sha256_before',v.get('task_before_sha256'));after=v.get('task_sha256_after',v.get('task_after_sha256'));assert before==after==th
  parsed=json.loads(v['stdout']);empty(parsed);return parsed
 if slot=='A':
  resultref=ref(w/'admission-checkpoints-result.json');result=load(ROOT/resultref['path']);assert result['status']=='completed' and result['native_calls']==0 and result['collaboration_helper_calls']==6 and not result['owned_helper_running'] and not result['substantive_review_started'] and result['discovery_failures']==[]
  assert result['task_sha256_before']==result['task_sha256_after']==th
  ad=load(ROOT/result['public_admission']['path']);add(result['public_admission']);assert ad['status']=='passed' and ad['current_owner_verified'] and ad['reopened_exact_snapshot'] and ad['native_calls']==ad['process_calls_during_admission']==0
  owner=ad['owner'];snap=ad['snapshot_return'];assert ad['producer_scope']==a['fit']['writes'][0]
  for rr in ad['api_reads']+[ad['source']]:add(rr)
  cprefs=result['checkpoints'];assert len(cprefs)==2
  for rr in cprefs:
   add(rr);cp=load(ROOT/rr['path']);assert cp['task_sha256_after']==th and cp['pending_remaining']==cp['pending_returned']==0 and len(cp['digest_pages'])==2
   for x in cp['digest_pages']+[cp['pending']]:child(x)
  termref=ref(w/'admission-checkpoints-terminal.json');term=load(ROOT/termref['path']);assert term['session_id']==78654 and term['terminal_chunk']=='a8e37c' and term['exit_code']==0 and not term['owned_helper_running'] and term['operation']==resultref
  terms={'admission_checkpoint_outer':{'session_id':78654,'chunk_id':'a8e37c','exit_code':0},'child_exits':[0]*6,'receipt_writer':{'chunk_id':'f7cf51','exit_code':0,'attribution':'actual originating-owner message'}}
 else:
  resultref=ref(w/'checkpoint-handoff.json');result=load(ROOT/resultref['path']);assert result['task_revision']==1296 and result['task_sha256']==th and result['all_helpers_terminal'] and result['active_handles']==[] and not result['first_assessment_written'] and not result['audit_native_or_draft_started']
  ad=load(ROOT/result['admission']['path']);add(result['admission']);owner=load(ROOT/result['owner']['path']);add(result['owner']);snap=result['capture'];assert ad['owner_current_verified'] and ad['retained_scope_matches_current'] and ad['producer_snapshot_return_observed'] and ad['native_calls']==0 and ad['process_creation_forbidden'] and ad['admitted_scope']==a['fit']['writes'][0]
  for op in ad['public_operations']:assert op['success'] and op['task_before_sha256']==op['task_after_sha256']==th
  termref=result['admission_terminal'];term=load(ROOT/termref['path']);assert term['actual_exit_code']==0 and term['process_exited'] and term['observations'][0]['session_id']==15046 and term['observations'][-1]['chunk_id']=='357795' and term['observations'][-1]['exit_code']==0 and 'session_id'not in term['observations'][-1]
  emitted=[]
  for chunk in term['observations']:
   for line in chunk['output'].splitlines():
    v=json.loads(line)
    if 'operation'in v:emitted.append(v)
  assert emitted==ad['public_operations']
  cprefs=[];terms={'admission_outer':{'session_id':15046,'chunk_id':'357795','exit_code':0},'checkpoints':[],'child_exits':[0]*6,'packet_writer':{'chunk_id':'679700','exit_code':0,'attribution':'actual originating-owner message'}}
  for entry,expected_session,expected_chunk in zip(result['checkpoints'],[58235,58968],['9d39e1','5deb34']):
   cprefs.append(entry['checkpoint']);add(entry['checkpoint']);add(entry['terminal']);cp=load(ROOT/entry['checkpoint']['path']);assert cp['children_all_waited'] and cp['native_calls']==0 and cp['task_sha256']==cp['task_after_sha256']==th and len(cp['results'])==3
   for row in cp['results']:assert row['page']==0 and child(row['reference'])==row['result']
   t=load(ROOT/entry['terminal']['path']);last=t['observations'][-1];assert t['actual_exit_code']==0 and t['process_exited'] and t['observations'][0]['session_id']==expected_session and last['chunk_id']==expected_chunk and last['exit_code']==0 and 'session_id'not in last
   observed=[]
   for chunk in t['observations']:
    for line in chunk['output'].splitlines():
     v=json.loads(line)
     if 'mode'in v:observed.append(v)
   assert len(observed)==3
   for v,row in zip(observed,cp['results']):assert v['record']==row['reference'] and v['result']==row['result'] and v['exit_code']==0
   terms['checkpoints'].append({'session_id':expected_session,'chunk_id':expected_chunk,'exit_code':0})
 assert owner['binding']['assignment']==aid and owner['binding']['actor']==a['native_id'] and owner['baseline']==a['baseline'] and owner['admission']==snap and (ROOT/snap['path']).read_bytes()==raw
 for rr in [resultref,termref,snap,ri,reading['acknowledgement'],gr]+a['context']:add(rr)
 inspection=keep(f'projector-R{slot}-four-module-round8-admission-inspection.json',dict(status='passed_for_substantive_release',assignment=aid,native_id=a['native_id'],task_revision=1296,task_sha256=th,baseline=a['baseline'],admission_handoff=resultref,current_snapshot=snap,checkpoint_refs=cprefs,actual_terminals=terms,read_inspection=ri,grant_check=gr,references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT[x['path']]).stat().st_size for x in []) if False else sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],inspection='Actual public admission and exact snapshot/current-owner plus six current visible/unread/pending child results and outer terminals inspected. All views empty with actual coverage; no fabricated receipts. RA saved checkpoint source read fully, RB originating public call results and exact returned operation arrays inspected without claiming a separate saved-source read. No substantive first assessment, typed/scientific audit or draft acceptance inferred.',before_use='All precise required-reading limits remain binding before dependent assessment/audit/draft work. Preserve first-assessment isolation and current qualified delivery; no unchanged native proof/qualification rerun.'))
 cr=ref(BASE/f'contract-{aid}-four-module-round8.json');contract=load(ROOT/cr['path']);assert cr in a['context'] and contract['writes']==a['fit']['writes'] and contract['criteria']==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
 releases.append((slot,a,cr,contract,snap,inspection,reading['acknowledgement']))
assert (TASKDIR/'task.json').read_bytes()==raw
for slot,a,cr,c,snap,inspection,ackref in releases:
 rel=keep(f'projector-R{slot}-four-module-round8-NEW-release.json',dict(kind='new_substantive_review_release',at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=1296,task_sha256=th,assignment=a['assignment_id'],native_id=a['native_id'],baseline=a['baseline'],contract=cr,common_packet=ref(BASE/'inputs-G5-PROJECTOR-round8.json'),assigned_current_candidate=artifact_ref('G5-PROJECTOR-'+slot+'-R8-CANDIDATE'),own_prior_review=artifact_ref(a['assignment_id']+'-R7-REVIEW'),read_acknowledgement=ackref,read_commit=ref(BASE/f'native-reader-stage-projector-R{slot}-four-module-round8-reads-execution.json'),admission_inspection=inspection,current_snapshot=snap,committed_grant_check=gr,criteria=c['criteria'],writes=c['writes'],instructions='Execute the exact full current mapped-review contract now. Preserve a substantive immutable first assessment based on your own assigned content before other current verdicts or comparative feedback; state actual read/audit limits, and report only its path/hash to manager when preserved. Complete all deferred-before-use readings, actual mathematical/scientific/nonvacuity assessment and full current pure typed/provenance/helper/import/axiom/raw checks. No unrelated current candidate or Foundations access. Reuse exact unaffected evidence only where installed current readers permit; do not rerun successful native proof/qualification merely for ownership. Required actual own Typst review draft, qualified compile/query/PDF/all-page inspection, supported promotion/freshness, all4 collaboration checkpoints, resources, every process/writer terminal and final stopped handoff remain. Exact2b native initial_qualification and separate128MiB PDF/delivery limits are preserved; no pilot-calibration or original Foundations COMPLETE-export credit follows. No protected source/tool/profile/cap change, canonical Task/Plan/knowledge/Git write, nested agent or external distribution. No extra Root approval gate.',scope='Original six functions/three criteria and all33requirements/34units/ninepapers remain; mapped pass does not replace later real integrated scientific/formal/causal-negative/restoration acceptance.'))
 print(json.dumps({'slot':slot,'inspection':inspection,'release':rel}),flush=True)
