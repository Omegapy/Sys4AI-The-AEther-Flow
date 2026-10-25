from pathlib import Path
from team import *
import time
started=time.monotonic();s=state();assert s['revision']==712
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round4';p=w/'synthesis-round4.json';r=ref(str(p.relative_to(ROOT)));assert r['sha256']=='00d91df43cca052f2e543db5753ccaa0ef928c077d9ebfa187eefd5c4215f3eb'
d=json.loads(p.read_bytes());c=json.loads((w/'proposal-core.json').read_bytes());assert d['baseline']==s['orchestration']['subtasks']['PROJECTOR']['digest'] and d['round']==4
assert d['selection']['source']['sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
assert d['resolved_conflicts']==[] and d['dispositions']['unresolved']==[] and d['ledger_dispositions']['unresolved']==[]
assert [x['requirement'] for x in d['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
for k in c:
 if k not in ['kind','status','dispositions','discussion']:assert d[k]==c[k],k
assert {k:v for k,v in d['dispositions'].items() if k!='verification'}=={k:v for k,v in c['dispositions'].items() if k!='verification'}
for k in c['discussion']:assert d['discussion'][k]==c['discussion'][k],k
refs={}
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):refs[(x['path'],x['sha256'])]={'path':x['path'],'sha256':x['sha256']}
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
walk(d)
for n in ['source-review.json','preservation-baseline.json','changed-files.json','final-integrity.json','freshness-handoff.json']:
 walk(json.loads((w/n).read_bytes()))
count=0;total=0
for q in refs.values():
 path=Path(q['path']) if Path(q['path']).is_absolute() else ROOT/q['path']
 with path.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 assert h==q['sha256'],q['path'];count+=1;total+=path.stat().st_size
n=d['native_delivery'];detail=json.loads((ROOT/n['document_detail']['path']).read_bytes());assert detail['page_count']==n['page_count']==4 and n['pages_inspected']==[1,2,3,4]
pageobs=json.loads((BASE/'projector-senior-r4-manager-page-observations.json').read_bytes());assert pageobs['pdf']==n['pdf'] and pageobs['pages']==n['page_previews'] and pageobs['source']==n['editable_typst']
for q in n['native_runs'].values():
 v=json.loads((ROOT/q['path']).read_bytes());assert v['status']=='passed' and v['exit_code']==0 and v['terminal_reaped'] and v['descendants_terminal'] and not v['descendant_inventory_unknown'] and not v['errors'] and not v['remaining_processes']
fresh=json.loads((ROOT/n['freshness']['path']).read_bytes());assert fresh['status']=='current' and fresh['native_launch_attempts']==[] and fresh['freshness']['record']==n['accepted_record']
accepted=json.loads((ROOT/n['accepted_record']['path']).read_bytes());pointer=json.loads((ROOT/n['current_pointer']['path']).read_bytes());assert pointer['record']==n['accepted_record']
assert n['channel']=='research_draft' and n['formal_evidence']==[] and n['correspondence_refs']==[]
assert d['discussion']['final_digest_coverage']['remaining']==0 and len(d['discussion']['target_dispositions'])==2
assert not d['discussion']['store_reported_reading'] and not d['discussion']['receipt_published']
report={'status':'current_exact_senior_proposal_inspected_passed_pending_canonical_acceptance','task_revision':712,'synthesis':r,'core':d['full_proposal_core'],'checked_references':list(refs.values()),'unique_reference_count':count,'bytes_rehashed':total,'mismatches':0,'elapsed_seconds':round(time.monotonic()-started,6),'content_read_scope':'Manager read complete current core and Typst, full final semantic packet; one initial combined diff output was truncated and closed with exact recursive changed-field reads. Unchanged core fields compared exactly. Ledger dispositions, full criteria/procedure, both target dispositions, failure/limitations/current delivery and stopping fields read. Reference arrays checked computationally, not claimed as prose reading. Current mapped candidates/reviews already independently inspected.','selection':d['selection']['source'],'mathematical_disposition':'Retain exact B source and product-space witness, A explanation/one-file negative/restoration procedure. Same real bilinearity/c>0/g(u,u)=-c²/shared definition, no extra geometry or recovery claim. No mandatory defect or incompatible commitment. Current R8/R7 prerequisites remain; final integrated positive, both intended negatives/restores, actual resource sufficiency and genuine final RB owner leaves remain mandatory.','visual_observation':ref(str((BASE/'projector-senior-r4-manager-page-observations.json').relative_to(ROOT))),'delivery':'Exact actual four-page PDF and owner layout review/promoted draft/current freshness inspected; three native observations passed with known terminal state. No manager native/formal rerun.','timing_disposition':'Actual Director early A-page view remains disclosed. Same-originator context/read/first-assessment evidence supports bounded current proposal acceptance; no fresh initial-independence or unobserved contamination claim. Senior covers both exact targets.','receipt_disposition':'COLLAB_SCOPE exit2 is preserved. Actual native acknowledgement and complete four read checkpoints do not claim a published participant receipt; manager-owned current assessment follows synthesis registration.','actual_native_observation':{'tool':'collaboration.list_agents','agents':[{'agent_name':'/root/migration_manager_g5/projector_senior','agent_status':'completed'}]},'native_calls':0,'remaining':'Canonical current synthesis and manager material assessment/acceptance; separate IMPL and final original009 gates. TASK012/013 remain later; all34 original units retained.'}
ir=ref(save('projector-senior-manager-inspection-round4.json',report));print(json.dumps({'inspection':ir,'references':count,'bytes':total}),flush=True)
