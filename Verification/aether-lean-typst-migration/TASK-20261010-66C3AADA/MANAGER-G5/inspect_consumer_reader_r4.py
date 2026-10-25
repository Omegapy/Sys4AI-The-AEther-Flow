"""Exact current/historical consumer handoff inspection without reader reruns."""
from operate import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-DELIVERY-CHECK/round4/oct18'
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def keep(n,d):
 p=BASE/n
 with p.open('x') as f:json.dump(d,f,indent=2);f.write('\n')
 return ref(p)
fail=keep('consumer-r4-inspection-record-shape-failure.json',{'tool':'exec_command','chunk_id':'b478cd','exit_code':1,'error':"KeyError: 'stderr'",'phase':'Read-only final checkpoint metadata inspection after exact reference checks, before any inspection or canonical write.','correction':'Final two checkpoints explicitly record exit0 and structured result but omit separate stderr capture. Validate their actual schema and preserve the capture limit; do not invent empty stderr or repeat owner work.'})
names=['result.json','result-leaf.json','criteria.json','pure-current-result.json','qualification-separation.json','source-applicability.json','changed-adapter-relationship.json','current-admission.json','prior-own-files.json','file-inventory.json','handoff-notice.json','preparation-observation.json'];docs={n:load(w/n) for n in names};result=docs['result.json'];pure=docs['pure-current-result.json'];s=state();assert s['revision']==918
assert ref(w/'result.json')['sha256']=='5999af635772e0b389d82b8790fb1a7c0ae32bc1f2a854f2f5c95240a3cb8f49'
assert [x['criterion'] for x in result['criteria']]==s['orchestration']['subtasks']['DELIVERY-CHECK']['baseline']['criteria']
assert pure['status']=='current_applicability_passed' and not pure['native_process_attempts'] and pure['current_reader']['status']=='current'
assert result['terminal']['exit_code']==0 and result['terminal']['pure_helper_session']==68472 and not result['terminal']['active_helper_handles']
assert result['held_task']['sha256']==pure['task_before_sha256']==pure['task_after_sha256']==ref(TASKDIR/'task.json')['sha256']
assert result['preservation']['count']==114 and result['preservation']['all_unchanged']
assert docs['qualification-separation.json']['current_write_grants']==s['orchestration']['assignments']['G5-DELIVERY-CHECK']['fit']['writes'] and not docs['qualification-separation.json']['overlap']
hist=result['retained_lifecycle_fixtures'];report=load(ROOT/hist['historical_run']['path']);assert hist['historical_producer_source_refs']==report['source_refs']
comparison=load(ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE-DELIVERY/round7/preservation-applicability-oct18.json')['current_delivery_source_comparison'];resolved=[]
for x in hist['historical_producer_source_refs']:
 if ref(x['path'])==x:resolved.append({'reported':x,'current':x});continue
 choices=[v['preimage'] for v in comparison.values() if v['current']['path']==x['path'] and v['preimage']['sha256']==x['sha256']];assert len(choices)==1 and ref(choices[0]['path'])==choices[0];resolved.append({'historical_path':x['path'],'historical_sha256':x['sha256'],'preserved':choices[0],'current':ref(x['path'])})
refs={}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for k,x in v.items():
   if k=='historical_producer_source_refs':
    assert x==report['source_refs']
    for row in resolved:walk(row.get('preserved',row.get('current')))
   else:walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for n,d in docs.items():walk(d);walk(ref(w/n))
for x in refs.values():assert ref(x['path'])==x,x
checkpoints=[]
for key in ['start','interface','before_result','final']:
 d=load(ROOT/result['collaboration'][key]['path']);assert d['exit_code']==0
 if 'stderr' in d:assert d['stderr']==''
 v=d['result'];assert v['remaining']==0 and v['returned']==v['total']==3 and v['checkpoint']=='bc2e22f4d236e81e50cc965b9919f9bff96326072a63ff51042f9227afe1c465'
 checkpoints.append({'phase':key,'reference':result['collaboration'][key],'exit_code':0,'result_items':3,'remaining':0,'separate_stderr_capture':'present and empty' if 'stderr' in d else 'not provided; no empty-stderr claim'})
terminal=keep('consumer-r4-terminal-observation-oct18.json',{'assignment_id':'G5-DELIVERY-CHECK','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/delivery_consumer','agent_status':'completed'}]}},'result':ref(w/'result.json'),'leaf':ref(w/'result-leaf.json'),'changes':[ref(w/'result-leaf.json')],'owner_actual_helper_return':result['terminal'],'attribution':'Native completed directly observed after final; actual68472/exit0/3e27f1 and stopped writes are owner-attributed, not a fabricated manager process wait.'})
inspection=keep('consumer-r4-manager-inspection-oct18.json',{'status':'passed_current_independent_consumer_applicability','result':ref(w/'result.json'),'leaf':ref(w/'result-leaf.json'),'terminal':terminal,'task_revision_at_inspection':918,'criteria':[{'criterion':x['criterion'],'evidence':x['finding']} for x in result['criteria']],'current_pure_check':ref(w/'pure-current-result.json'),'qualification_separation':ref(w/'qualification-separation.json'),'changed_adapter_relationship':ref(w/'changed-adapter-relationship.json'),'current_refs_reopened':len(refs),'bytes_reopened':sum((ROOT/v['path']).stat().st_size for v in refs.values()),'mismatches':[],'historical_fixture_source_disposition':{'original_report':hist['historical_run'],'exact_rows':len(resolved),'resolution':resolved,'scope':'Only declared historical producer-source rows are compared to original report and exact preimages. Every operative current reference is checked normally; no runtime/reference bypass.'},'read_coverage':'Complete250-line driver, pure-result semantic fields, all3 final criteria and attribution/terminal fields read. Current and114oldown file refs rehashed; no repeated native, fixture, page review or promotion.','checkpoint_records':checkpoints,'inspection_reader_failure':fail,'native_calls_by_manager':0,'actual_current_boundary':'Genuine918 admission, runtime(binding), disjoint19direct qualification/profile/admission/check refs and public retained engineering freshness pass. Selected call observation records no formal/accepted-result entry, within stated scope.','native_notice':'Actually received and inspected; no worker board-store post or sender receipt invented.','limits':result['limitations']})
print(json.dumps({'inspection':inspection,'terminal':terminal,'current_refs':len(refs),'bytes':sum((ROOT/v['path']).stat().st_size for v in refs.values()),'historical_sources':len(resolved)}),flush=True)
