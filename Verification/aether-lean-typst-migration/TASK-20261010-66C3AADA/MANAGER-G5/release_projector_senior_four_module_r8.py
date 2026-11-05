from team import *
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1304
sha=hashlib.sha256(raw).hexdigest();assert sha=='8e8402e2c8b2a3265708db2631ecc40ec0b339de19cbdec200022c5f284e9685'
a=s['orchestration']['assignments']['G5-PROJECTOR-SEN'];assert a['state']=='active' and a['round']==8 and a['native_id']=='/root/migration_manager_g5/projector_senior'
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round8'
def load(p):return json.loads((ROOT/p).read_bytes())
def keep(n,o):
 p=BASE/n
 with p.open('x') as f:json.dump(o,f,indent=2);f.write('\n')
 return ref(p)
summary=load(w/'admission-checkpoints-result.json');assert ref(w/'admission-checkpoints-result.json')['sha256']=='c88de3127805272b5953311dcf163ea7fadc4ef76713163294e789274f13f4f9'
assert summary['status']=='completed' and summary['task_sha256_before']==summary['task_sha256_after']==sha and summary['collaboration_helper_calls']==6
assert summary['native_calls']==summary['other_process_calls']==summary['receipt_mutations']==0 and summary['substantive_work_started'] is False
ad=load(summary['public_admission']['path']);assert ad['status']=='passed' and ad['task_revision']==1304 and ad['task_sha256_before']==ad['task_sha256_after']==sha and ad['native_calls']==ad['process_calls_during_admission']==0
capture=ad['owner']['admission'];assert (ROOT/capture['path']).read_bytes()==raw and capture['sha256']==sha
current=load(ad['current_owner_return']['path']);assert current['returned_assignment']==a and current['reopened_task_revision']==1304
assert ad['owner']['binding']=={'task_path':str((TASKDIR/'task.json').relative_to(ROOT)),'assignment':'G5-PROJECTOR-SEN','actor':a['native_id'],'execution':'EXEC-LEAN-TYPST-20261010','generation':5}
term=load(w/'admission-checkpoints-terminal.json');assert term['returncode']==0 and term['actual_child_reaped'] and term['stderr']==''
expected=load(BASE/'projector-round8-senior-manager-start-interface-checkpoint.json')['items'];assert len(expected)==1
refs={};objects=[summary,ad,current,term];children=[];notices=[]
for cp in summary['checkpoints']:
 c=load(cp['path']);objects.append(c);assert c['task_sha256']==sha and c['pending_requests']==c['pending_remaining']==c['receipt_mutations']==0
 assert c['current_pages']==c['unread_pages']==1
 for rr in c['actual_responses']:
  v=load(rr['path']);objects.append(v);assert v['exit_code']==0 and v['actual_child_reaped'] and v['stderr']=='' and v['task_sha256_before']==v['task_sha256_after']==sha
  response=json.loads(v['stdout']);assert response['remaining']==0
  if 'items' in response:
   assert response['total']==response['returned']==1 and len(response['items'])==1
   item=response['items'][0];old=expected[0];assert item['message']==old['message'] and item['source']==old['source'] and item['handling']==old['handling'] and item['reported_reading'] is False
   notices.append(dict(source=item['source'],version=item['message']['version'],reported_reading=False,source_body_and_manager_handling_equal=True))
  else:assert response['requests']==[] and response['wake'] is False
  children.append(dict(reference=rr,exit_code=0,reaped=True))
assert len(children)==6 and len(notices)==4
contract=ref(BASE/'contract-G5-PROJECTOR-SEN-four-module-round8.json');c=load(contract['path']);assert c['baseline']['sha256']==a['baseline'] and c['role']==a['role']
grant=ref(BASE/'projector-SEN-four-module-round8-committed-grant-exclusion.json');g=load(grant['path']);assert g['status']=='passed' and g['task_sha256']==sha and g['trusted_closure_refs']==244 and not g['overlaps'] and not any(g['forbidden_entry_counts'].values())
read=ref(BASE/'projector-SEN-four-module-round8-read-inspection.json');r=load(read['path']);assert r['status']=='passed_for_required_read_commit' and r['acknowledgement']==ref(w/'read-acknowledgement.json')
def gather(o):
 if isinstance(o,dict):
  if isinstance(o.get('path'),str) and isinstance(o.get('sha256'),str):refs[(o['path'],o['sha256'])]={'path':o['path'],'sha256':o['sha256']}
  for v in o.values():gather(v)
 elif isinstance(o,list):
  for v in o:gather(v)
for o in [*objects,summary['public_admission'],ref(w/'admission-checkpoints-result.json'),ref(w/'admission-checkpoints-terminal.json'),c,a['context'],grant,read,capture]:gather(o)
for rr in refs.values():assert ref(rr['path'])==rr
assert (TASKDIR/'task.json').read_bytes()==raw
inspection=keep('projector-SEN-four-module-r8-admission-inspection.json',dict(status='passed',task_revision=1304,task_sha256=sha,contract=contract,read_inspection=read,public_admission=summary['public_admission'],actual_outer_terminal={'session_id':84446,'terminal_chunk':'d10210','exit_code':0,'source':'Actual originating-owner terminal message plus saved child return'},terminal_file=ref(w/'admission-checkpoints-terminal.json'),checkpoints=summary['checkpoints'],children=children,notices=notices,reference_count=len(refs),reference_bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),references=list(refs.values()),mismatches=[],grant=grant,scope='Actual public scope/snapshot/reopen/current-owner and six actual checkpoint child returns. Full notice body and two manager handling records exactly equal the manager previously read source; reported_reading false is not relabeled a senior store receipt. Actual senior native message acknowledges complete current content. Old unpublished COLLAB_SCOPE failure remains. No qualification/proof/scientific acceptance inferred.'))
release=keep('projector-SEN-four-module-round8-NEW-release.json',dict(kind='NEW_substantive_current_senior_release',task_revision=1304,task_sha256=sha,assignment_id=a['assignment_id'],native_id=a['native_id'],baseline=a['baseline'],contract=contract,admission_inspection=inspection,public_admission=summary['public_admission'],owner=ad['owner'],read_inspection=read,grant=grant,current_material_context=ref(BASE/'projector-four-module-r8-senior-material-context.json'),criteria=c['criteria'],writes=a['fit']['writes'],instructions='Proceed with the exact contracted coherent current R8 synthesis now. All complete current proposals, mapped passes, immutable first assessments and material disclosures are supplied. Independently assess exact mathematics/model/scientific scope, preserve all contributor dispositions and original three criteria. Reuse exact completed current pure audits with their genuine unchanged input/dependency applicability; no duplicated proof/qualification campaign merely for senior ownership. Author context-sufficient editable current Typst synthesis with genuine qualified build/query/PDF, inspect every actual page, supported research_draft promotion/final freshness, all prior inputs/results/failures preserved, before-revision/final checkpoints and actual final writer/native stop. No optional prolonging cleanup or early final acceptance. Actual returned synthesis must keep separate same IMPL integrated four-operation positive handoff/stop, genuine same RB integrated scientific/nonvacuity leaves, then same IMPL real positive and both intended causal negatives, exact restorations/final positive/current resource judgment. Decimal2000000000 initial qualification is not pilot calibration or original Foundations COMPLETE export. No protected source/profile/runtime or Task/Plan/knowledge/Git edits; no nested agents, external distribution or current Foundations bodies. All33 requirements/34units/ninepapers remain.',historical_notice_disposition='Retain historical early Director timing, current complete-set/first-assessment attribution, bounded administrative exposure and exact current/old failures. Current store reported_reading false and two manager handling records are not senior transport proof; actual current native acknowledgement is separately preserved. No invented new initial independence or receipt.',remaining='Exact final senior proposal and manager acceptance precede any implementer; all later original012/013/014/015 and remaining scope stay active.'))
print(json.dumps({'inspection':inspection,'release':release,'references':len(refs)}),flush=True)
