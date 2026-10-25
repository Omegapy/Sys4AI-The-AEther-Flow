"""Conditional final original012 inspection; current refs, exact named preimages, no native rerun."""
from team import *
q=BASE.parent/'work/G5-PILOT-DELIVERY/round4'
def load(p):return json.loads(p.read_bytes())
b=load(BASE/'pilot-stage012-final-inspection-bindings-round4.json')
for r in [b['handoff'],b['writer_observation']]:assert ref(r['path'])==r,r
h=load(ROOT/b['handoff']['path']);w=load(ROOT/b['writer_observation']['path']);s=state();a=s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert s['revision']==1160 and a['state']=='active' and a['round']==4
assert a['native_id']==h['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert h['stage']=='012' and not h['all_six_criteria_complete'] and not h['original013_released']
assert h['task_revision']==1160 and [x['criterion'] for x in h['criteria']]==s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
assert all(x['stage012_status']=='supported_for_manager_original012_verification' for x in h['criteria'][:3])
assert w['handoff']==b['handoff'] and w['writes_stopped'] and w['active_handles']==[]
assert w['actual_terminal']['exit_code']==0 and 'session_id' not in w['actual_terminal']
assert w['native_status']=='running_waiting_for_stage013_release'
linked=load(q/'linked-stage012.json');m=load(q/'manifest-stage012.json');source=load(q/'source-links-before-build.json')
assert linked['documents']==h['documents'] and linked['delivery']==h['current_draft_delivery']
assert all(x['channel']=='research_draft' for x in m['documents'])
accepted=load(ROOT/h['current_draft_delivery']['record']['path']);candidate_ref=accepted['candidate'];candidate=load(ROOT/candidate_ref['path'])
assert candidate_ref['sha256']=='4272b3d2f4d9c23773a39f91b668be9a2e749c8da1875366d4b61ef1f87b1c4b'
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
pres=load(q/'preservation-before.json');assert len(pres['old_own_files'])==346 and len(pres['research_preimages'])==10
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
assert term['operations']['build']['session_id']==30689 and term['operations']['promotion']['session_id']==83869
for n in ['checkpoint-before-resume-current.json','checkpoint-before-resume-unread.json','checkpoint-before-shared-interface-current.json','checkpoint-before-shared-interface-unread.json','checkpoint-before-candidate-revision.json','checkpoint-before-stage012-handoff.json']:
 e=load(q/n);assert e.get('returncode',e.get('exit_code'))==0 and e['stderr']==''
 d=json.loads(e['stdout']);assert d['remaining']==0 and len(d['items'])==1
 assert d['items'][0]['source']['sha256']=='da00dd9c8dc3633657dc3e21fd17b9eb6957bfc6b2011e5aac971cc0760cc374'
for n in ['checkpoint-before-resume-pending.json','checkpoint-before-shared-interface-pending.json','checkpoint-before-candidate-pending.json','checkpoint-stage012-handoff-pending.json']:
 e=load(q/n);assert e.get('returncode',e.get('exit_code'))==0 and json.loads(e['stdout'])['requests']==[]
page_ref=ref(BASE/'pilot-stage012-manager-page-observations-round4.json');assert page_ref['sha256']=='81207b06c3834213587d20304227b0879d345fc35bf80dadd3470e283605260e'
source_ref=ref(BASE/'pilot-stage012-source-inspection-round4.json');assert source_ref['sha256']=='2bbd82d5bceccb922cf656022e89239b2513f72a16e3724bcbb62dfa035acccd'
assert linked['native_operation_counts']=={'new':6,'reused':0}
out={'status':'passed','handoff':b['handoff'],'task_revision':1160,'assignment':a['assignment_id'],'native_id':a['native_id'],'round':4,'original_unit':'TASK-012','criteria':[{'criterion':r['criterion'],'outcome':'passed within original012','evidence':r['finding']} for r in h['criteria'][:3]],'source_inspection':source_ref,'page_and_native_inspection':page_ref,'current_delivery':h['current_draft_delivery'],'preservation':h['preservation'],'reference_check':{'unique_refs':len(refs),'bytes':sum((ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[],'refs':list(refs.values()),'scope':'Current selected handoff/source/delivery leaves and exact346 old own byte identities; not recursive reinterpretation of every historical artifact.'},'historical_manifest_binding':{'source_links':ref(q/'source-links-before-build.json'),'exact_original':source['research_manifest'],'preserved':linked['preserved_pre_delivery_manifest'],'current':h['current_research_manifest'],'scope':'Only explicitly identified pre-link path/hash resolved to exact preserved bytes, with live path equal recorded successor.'},'actual_terminals':ref(q/'terminal-observations-stage012.json'),'separate_writer_observation':b['writer_observation'],'native_status':w['native_status'],'failure_dispositions':h['failure_dispositions'],'source_disposition':'Complete unchanged source reading and full accountable current semantic/delta review retain exact two identities, ordered bilinear premises, witness and all limits. Current NativeR10/PDFR8 six new job records/all3pages/19labels, admitted-route non-TeX and footer attribution are separately recorded. No new science or independent self-review claim.','completion_checkpoint':h['completion_checkpoint'],'disposition':'Original012 three criteria supported. Current board disposition/registration and plan012 completion/013 activation follow supported helpers; same worker remains live for NEW013 release. No all-six or remaining-full-plan completion.'}
p=BASE/'pilot-stage012-manager-inspection-round4.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
assert state()['revision']==1160
print(json.dumps({'inspection':ref(p),'unique_refs':len(refs),'bytes':out['reference_check']['bytes']}),flush=True)
