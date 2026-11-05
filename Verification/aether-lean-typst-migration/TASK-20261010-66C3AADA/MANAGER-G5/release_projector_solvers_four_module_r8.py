"""Inspect actual R8 participant receipts and issue own-only substantive releases."""
from team import *
import datetime
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1286
th=hashlib.sha256(raw).hexdigest();assert th=='a6b742c646ca6ab797dc8c4a550ed3720923377690ce51952864643d252f7ab7'
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
def terminal(r):assert r['exit_code']==0 and 'session_id' not in r
def empty(v):
 assert v['remaining']==0
 if 'items'in v:assert v['items']==[] and v['returned']==v['total']==0
 else:assert v['requests']==[]
gr=ref(BASE/'projector-solvers-four-module-round8-committed-grant-exclusion.json');assert gr['sha256']=='57c976f181add308e81ff08bc609e8e52ed24721b6d56093aaec6fbb727a91a3'
g=load(ROOT/gr['path']);assert g['task_revision']==1286 and g['task_sha256']==th and g['trusted_closure_refs']==244 and not g['overlaps'] and not any(g['forbidden_entry_counts'].values())
manager=load(BASE/'projector-round8-manager-start-interface-checkpoint.json');assert manager['task_sha256']==th and len(manager['items'])==1 and not manager['pending']['requests']
mi=manager['items'][0];assert mi['source']['sha256']=='3aabaf265cbf3adaa6df6628b3b02b198024ddf16fc0c9187382ae244cbcc530' and mi['message']['version']==1 and mi['reported_reading']
for child in manager['actual_children']:assert child['returncode']==0 and not child['stderr']
managerrefs=[]
for rr in [mi['source']]+mi['message']['targets']+mi['message']['evidence']:
 assert ref(rr['path'])==rr;managerrefs.append(rr)
reading=keep('projector-round8-manager-start-interface-reading.json',dict(checkpoint=ref(BASE/'projector-round8-manager-start-interface-checkpoint.json'),task_revision=1286,message_id=mi['message']['message_id'],version=1,source=mi['source'],references=managerrefs,disposition='Complete exact historical R4 timing notice and retained handling read. The current independent policy exposes only this manager/senior-addressed item to manager; it is not a current solver or mapped reviewer scientific input. Preserve the actual early Director layout timing and bounded no-scientific-relay disposition for the future same senior. No new pristine-context claim or current review acceptance. The two solver checkpoints independently report their actually permitted empty views.',pending=0,caller_correction=ref(BASE/'projector-round8-manager-checkpoint-caller-correction.json')))
records={}
for slot in ['A','B']:
 aid='G5-PROJECTOR-'+slot;a=s['orchestration']['assignments'][aid];w=TASKDIR/'artifacts/orchestration/work'/aid/'round8';assert a['state']=='active' and a['round']==8 and a['baseline']==s['orchestration']['subtasks']['PROJECTOR']['digest']
 rr=ref(BASE/f'projector-{slot}-four-module-round8-read-inspection.json');ri=load(ROOT/rr['path']);assert ri['status']=='passed_for_read_commit' and not ri['mismatches']
 ad=load(w/'admission-result.json');refs={}
 def add(r):
  r={k:r[k] for k in ['path','sha256']};assert ref(r['path'])==r;refs[(r['path'],r['sha256'])]=r
 cps=[]
 if slot=='A':
  assert ad['status']=='passed' and ad['revision']==1286 and ad['native_calls']==0 and ad['process_entry_attempts']==[]
  owner=load(ROOT/ad['owner']['path']);add(ad['owner']);snap=ad['admission'];ret=load(w/'admission-checkpoint-tool-returns.json')
  assert ret['admission']['initial']['session_id']==81485 and ret['admission']['terminal']['chunk_id']=='7bdb46';terminal(ret['admission']['terminal'])
  assert json.loads(ret['admission']['terminal']['output'])['result']==ref(w/'admission-result.json')
  assert ret['all_launched_operations_terminal'] and ret['live_handles']==[]
  for n,prefix in [('checkpoint-start.json','start'),('checkpoint-interface.json','interface')]:
   cp=load(w/n);assert cp['task_revision']==1286 and cp['task_sha256']==th and cp['status']=='complete_empty'
   assert cp['assignment']==aid and cp['actor']==a['native_id']
   for k in ['visible','unread']:
    pages=cp[k+'_pages'];assert len(pages)==1
    row=pages[0];r=row['actual_exec_return'];terminal(r);assert r==ret['checkpoints'][prefix+'_'+k];assert json.loads(r['output'])==row['result'];empty(row['result'])
   row=cp['pending'];r=row['actual_exec_return'];terminal(r);assert r==ret['checkpoints'][prefix+'_pending'];assert json.loads(r['output'])==row['result'];empty(row['result'])
   cps.append(ref(w/n));add(ref(w/n))
  terminal(ret['unchanged_task']);ut=load(w/'unchanged-task-check.json');assert ut['byte_identical_before_after'] and ut['revision']==1286 and ut['task_sha256']==ut['snapshot_sha256']==th
  terms=dict(admission_session=81485,admission_terminal='7bdb46',admission_exit=0,checkpoint_terminals=[v['chunk_id'] for v in ret['checkpoints'].values()],checkpoint_exits=[0]*6,unchanged_task_terminal='473f29',packaging_terminal='6fa9ac',packaging_exit=0,packaging_attribution='Actual originating-owner message; aggregate contains completed admission/checkpoint returns, not its own future writer terminal.')
  names=['admission-result.json','admission-checkpoint-tool-returns.json','unchanged-task-check.json','admission_checkpoint.py']
 else:
  assert ad['status']=='current_public_admission_snapshot_reopen_and_current_owner_passed' and ad['task_revision']==1286 and ad['native_process_attempts']==[] and ad['task_unchanged']
  assert ad['before_task']['sha256']==ad['after_task']['sha256']==th
  owner=ad['owner'];snap=owner['admission'];ret=load(w/'admission-checkpoint-tool-results.json')
  assert ret['admission'][0]['session_id']==60640 and ret['admission'][-1]['chunk_id']=='eb01d2';terminal(ret['admission'][-1])
  assert json.loads(ret['admission'][-1]['output'])['result']==ref(w/'admission-result.json')
  assert ret['checkpoints'][0]['session_id']==52827 and ret['checkpoints'][-1]['chunk_id']=='a7f177';terminal(ret['checkpoints'][-1])
  observed=[]
  for chunk in ret['checkpoints']:
   for line in chunk['output'].splitlines():
    v=json.loads(line)
    if 'child_result'in v:observed.append(v['child_result'])
  allchildren=[]
  for n in ['before-start-resume-checkpoint.json','before-shared-interface-checkpoint.json']:
   cp=load(w/n);assert cp['task_revision']==1286 and cp['status']=='complete_empty' and cp['error'] is None and cp['task_unchanged']
   assert cp['task_before_sha256']==cp['task_after_sha256']==th
   assert len(cp['actual_children'])==3;allchildren+=cp['actual_children']
   for child in cp['actual_children']:
    assert child['exit_code']==0 and not child['stderr'];empty(json.loads(child['stdout']))
    argv=child['argv'];assert argv[argv.index('--actor')+1]==a['native_id'] and argv[argv.index('--assignment')+1]==aid
   cps.append(ref(w/n));add(ref(w/n))
  assert allchildren==observed and len(observed)==6
  terms=dict(admission_session=60640,admission_terminal='eb01d2',admission_exit=0,checkpoint_session=52827,checkpoint_terminal='a7f177',checkpoint_exit=0,checkpoint_child_exits=[0]*6)
  names=['admission-result.json','admission-checkpoint-tool-results.json','pending-request.json']
 assert owner['binding']['actor']==a['native_id'] and owner['binding']['assignment']==aid and owner['baseline']==a['baseline']
 assert owner['admission']==snap and snap['sha256']==th and (ROOT/snap['path']).read_bytes()==raw
 assert ad['scope']==a['fit']['writes'][0]
 for r in a['context']+[rr,ri['acknowledgement'],snap,gr]:add(r)
 for n in names:add(ref(w/n))
 inspection=keep(f'projector-{slot}-four-module-round8-admission-inspection.json',dict(status='passed_for_substantive_release',task_revision=1286,assignment=aid,native_id=a['native_id'],baseline=a['baseline'],admission=ref(w/'admission-result.json'),snapshot=snap,read_inspection=rr,grant_check=gr,checkpoints=cps,actual_terminals=terms,references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/r['path']).stat().st_size for r in refs.values()),mismatches=[],inspection='Complete actual participant admission/checkpoint/outer returns inspected. Each complete visible/unread digest and pending response is empty; no hidden-page inference. Saved snapshots byte-match stable current Task1286. A saved admission source read completely; B originating-owner public-call result and terminal evidence are attributed without claiming a saved-source inspection. This is current owner admission, not proof/native/scientific acceptance.',limits='Actual qualified operation inputs, native outputs, complete typed/scientific checks, current all-page delivery, resource judgment and final stop remain owner work.'))
 cr=ref(BASE/f'contract-{aid}-four-module-round8.json');c=load(ROOT/cr['path']);assert cr in a['context'] and c['writes']==a['fit']['writes'] and c['criteria']==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
 records[slot]=(a,cr,c,snap,inspection)
assert (TASKDIR/'task.json').read_bytes()==raw
instructions='Execute your complete exact current round8 contract now. Preserve own source/mathematics and all prior files; renew genuinely affected current qualified native/typed and research-draft delivery evidence through actual public producers and own binding. Current profile/qualification/trusted-write checks remain required before use. The authorized native output ceiling is exactly decimal 2,000,000,000 bytes under initial_qualification, not pilot calibration or the original Foundations complete-export result; separate PDF/delivery 128MiB limits remain. Do not repeat unchanged qualifications or change protected tools, sources, profiles or caps. Preserve all original proposal criteria, later genuine reviewer/senior/separate-implementer formal and causal-negative/restoration duties; statement success is proof-unverified. Complete remaining before-revision/final checkpoints, every delivered page review, actual resources and helper/writer terminals. Seal final exact candidate and stop all owned helpers/writes. Return only operational status/path/hash until the complete current canonical candidate set; no current peer proposal, verdict or Foundations access. No extra Root approval gate.'
for slot,(a,cr,c,snap,inspection) in records.items():
 rel=keep(f'projector-{slot}-four-module-round8-NEW-release.json',dict(kind='new_substantive_release',at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=1286,task_sha256=th,assignment=a['assignment_id'],native_id=a['native_id'],baseline=a['baseline'],contract=cr,common_packet=ref(BASE/'inputs-G5-PROJECTOR-round8.json'),read_commit=ref(BASE/f'native-reader-stage-projector-{slot}-four-module-round8-reads-execution.json'),admission_inspection=inspection,current_snapshot=snap,committed_grant_check=gr,criteria=c['criteria'],writes=c['writes'],instructions=instructions,scope='Same six logical functions; all33 requirements,34 work units,nine papers and original Foundations complete-export duty preserved. No canonical ledger/shared source/knowledge/Git mutation, nested agent or external distribution.',provenance='Retain exact own read acknowledgement and its fresh/retained/bounded limits and disclosures in final handoff. Same-origin renewal, not a new independent initial pass.'))
 print(json.dumps({'slot':slot,'inspection':inspection,'release':rel}),flush=True)
