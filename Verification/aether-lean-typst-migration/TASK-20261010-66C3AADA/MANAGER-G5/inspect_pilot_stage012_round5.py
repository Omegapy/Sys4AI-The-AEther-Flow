"""Conditional final original012 inspection; current refs, exact named preimages, no native rerun."""
from team import *
q=BASE.parent/'work/G5-PILOT-DELIVERY/round5'
def load(p):return json.loads(p.read_bytes())
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--bindings-sha256',required=True);args=ap.parse_args()
binding_path=BASE/'pilot-stage012-final-inspection-bindings-round5.json'
assert ref(binding_path)['sha256']==args.bindings_sha256
b=load(binding_path)
for r in [b['handoff'],b['writer_observation'],b['page_inspection'],b['source_inspection'],b['candidate']]:assert ref(r['path'])==r,r
h=load(ROOT/b['handoff']['path']);w=load(ROOT/b['writer_observation']['path']);s=state();a=s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert s['revision']==1325 and a['state']=='active' and a['round']==5
assert a['native_id']==h['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert h['stage']=='012' and not h['all_six_criteria_complete'] and not h['original013_released']
assert h['task_revision']==1325 and [x['criterion'] for x in h['criteria']]==s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
assert all(x['stage012_status']=='supported_for_manager_original012_verification' for x in h['criteria'][:3])
assert w['handoff']==b['handoff'] and w['writes_stopped'] and w['active_handles']==[]
assert w['actual_terminal']['exit_code']==0 and 'session_id' not in w['actual_terminal']
assert w['native_status']=='running_waiting_for_stage013_release'
linked=load(q/'linked-stage012.json');m=load(q/'manifest-stage012.json');source=load(q/'source-links-before-build.json')
assert linked['documents']==h['documents'] and linked['delivery']==h['current_draft_delivery']
assert all(x['channel']=='research_draft' for x in m['documents'])
accepted=load(ROOT/h['current_draft_delivery']['record']['path']);candidate_ref=accepted['candidate'];candidate=load(ROOT/candidate_ref['path'])
assert candidate_ref==b['candidate']
assert load(ROOT/b['page_inspection']['path'])['candidate']==candidate_ref
assert accepted==dict(candidate,state='accepted',candidate=candidate_ref,layout_review=ref(q/'layout-review-stage012.json'))
pointer=load(ROOT/h['current_draft_delivery']['current_pointer']['path'])
assert pointer['state']=='current' and pointer['record']==h['current_draft_delivery']['record'] and pointer['publication'] is None
research=load(ROOT/h['current_research_manifest']['path']);pre_link=load(ROOT/linked['preserved_pre_delivery_manifest']['path'])
assert {k for k in research if research[k]!=pre_link[k]}=={'documents','update'}
for old,new in zip(pre_link['documents'],research['documents']):assert {k:v for k,v in old.items() if k!='delivery'}=={k:v for k,v in new.items() if k!='delivery'}
assert research['update']['previous']==pre_link['update']['previous']+[linked['preserved_pre_delivery_manifest']]
assert source['research_manifest']['sha256']==linked['preserved_pre_delivery_manifest']['sha256']
assert source['research_manifest']['path']==h['current_research_manifest']['path'] and ref(h['current_research_manifest']['path'])==h['current_research_manifest']
# This single source-links live-path preimage is checked against its explicit immutable copy;
# no historical-reference blanket exception and no recursive parsing of every old artifact.
refs={}
def collect(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:refs[(v['path'],v['sha256'])]=v
  else:
   for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for value in [h,linked,m,accepted,candidate,research]:collect(value)
for n in ['semantic-review-stage012.json','layout-review-stage012.json','page-observations-stage012.json']:
 collect(load(q/n))
for row in h['documents']:collect(load(ROOT/row['detail']['path']))
pres=load(q/'preservation-before.json');assert len(pres['old_own_files'])==502 and len(pres['research_preimages'])==10
collect(pres['old_own_files']);collect(pres['protected_selected_sources'])
for row in pres['research_preimages']:
 assert row['original']['sha256']==row['preserved']['sha256'];collect(row['preserved'])
for r in source['unchanged_research_files']:
 assert (ROOT/r['path']).read_bytes()==(q/'preimages'/pathlib.Path(r['path']).name).read_bytes()
assert len(source['unchanged_research_files'])==6
for r in refs.values():
 p=ROOT/r['path'];assert not p.is_symlink() and p.resolve().is_relative_to(ROOT) and ref(p)==r,r
term=load(q/'terminal-observations-stage012.json');assert set(term['operations'])=={'build','promotion','link','handoff_checkpoint'}
for name,operation in term['operations'].items():
 assert operation['returns'] and operation['terminal']==operation['returns'][-1]
 assert operation['terminal']['exit_code']==0 and 'session_id' not in operation['terminal'] and operation['command'].strip()
 if operation['session_id'] is not None:assert all(row.get('session_id')==operation['session_id'] for row in operation['returns'][:-1])
assert term['operations']['build']['session_id']==98678
assert {k:v['terminal'] for k,v in term['operations'].items()}==b['actual_operation_terminals']
for n in ['checkpoint-before-resume-current-page0.json','checkpoint-before-resume-unread-page0.json','checkpoint-before-shared-interface-current-page0.json','checkpoint-before-shared-interface-unread-page0.json','checkpoint-before-candidate-revision-current-page0.json','checkpoint-before-stage012-handoff-current-page0.json']:
 e=load(q/n);assert e.get('returncode',e.get('exit_code'))==0 and e['stderr']==''
 d=json.loads(e['stdout']);assert d['remaining']==0 and len(d['items'])==1
 assert d['items'][0]['source']['sha256']=='da00dd9c8dc3633657dc3e21fd17b9eb6957bfc6b2011e5aac971cc0760cc374'
for n in ['checkpoint-before-resume-pending-page0.json','checkpoint-before-shared-interface-pending-page0.json','checkpoint-before-candidate-revision-pending-page0.json','checkpoint-before-stage012-handoff-pending-page0.json']:
 e=load(q/n);assert e.get('returncode',e.get('exit_code'))==0 and json.loads(e['stdout'])['requests']==[]
page_ref=ref(BASE/'pilot-stage012-manager-page-observations-round5.json');assert page_ref==b['page_inspection']
source_ref=ref(BASE/'pilot-stage012-source-inspection-round5.json');assert source_ref==b['source_inspection'] and source_ref['sha256']=='b21598ecc94cbeb0850de4458455fee6479c122bad75db9011ffcd9057e56ee6'
assert linked['native_operation_counts']=={'new':6,'reused':0}
out={'status':'passed','handoff':b['handoff'],'task_revision':1325,'assignment':a['assignment_id'],'native_id':a['native_id'],'round':5,'original_unit':'TASK-012','criteria':[{'criterion':r['criterion'],'outcome':'passed within original012','evidence':r['finding']} for r in h['criteria'][:3]],'source_inspection':source_ref,'page_and_native_inspection':page_ref,'current_delivery':h['current_draft_delivery'],'preservation':h['preservation'],'reference_check':{'unique_refs':len(refs),'bytes':sum((ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[],'refs':list(refs.values()),'scope':'Current selected handoff/source/delivery leaves and exact502 old own byte identities; not recursive reinterpretation of every historical artifact.'},'historical_manifest_binding':{'source_links':ref(q/'source-links-before-build.json'),'exact_original':source['research_manifest'],'preserved':linked['preserved_pre_delivery_manifest'],'current':h['current_research_manifest'],'scope':'Only explicitly identified pre-link path/hash resolved to exact preserved bytes, with live path equal recorded successor.'},'actual_terminals':ref(q/'terminal-observations-stage012.json'),'separate_writer_observation':b['writer_observation'],'native_status':w['native_status'],'failure_dispositions':h['failure_dispositions'],'source_disposition':'Complete unchanged source reading and full accountable current semantic/delta review retain exact two identities, ordered bilinear premises, witness and all limits. Current NativeR12/PDFR9 six new job records/all3pages/19labels, admitted-route non-TeX and footer attribution are separately recorded. No new science or independent self-review claim.','completion_checkpoint':h['completion_checkpoint'],'disposition':'Original012 three criteria supported. Current board disposition/registration and plan012 completion/013 activation follow supported helpers; same worker remains live for NEW013 release. No all-six or remaining-full-plan completion.'}
p=BASE/'pilot-stage012-manager-inspection-round5.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
assert state()['revision']==1325
print(json.dumps({'inspection':ref(p),'unique_refs':len(refs),'bytes':out['reference_check']['bytes']}),flush=True)
