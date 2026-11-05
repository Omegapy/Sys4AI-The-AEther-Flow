"""Conditional exact common-packet preparation; no event, wake or scientific reader."""
from team import *
SID='CORPUS-INVENTORY';s=state();o=s['orchestration'];st=o['subtasks'][SID]
assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert st['round']==3 and st['baseline']['category']=='extra-complex'
assert len(st['baseline']['criteria'])==3 and len(st['baseline']['slots'])==6
for aid,a in o['assignments'].items():
 if a['subtask_id'] in (SID,'PILOT-DELIVERY'):assert a['state']=='completed',(aid,a['state'])
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
pilot=owner.verified_current(o,'PILOT-DELIVERY',s,ROOT,TASKDIR)
projector=owner.verified_current(o,'PROJECTOR',s,ROOT,TASKDIR)
assert o['subtasks']['PILOT-DELIVERY']['round']==5 and len(pilot['criteria'])==6
assert o['subtasks']['PROJECTOR']['round']==8 and len(projector['criteria'])==3
plan_path=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan=json.loads(plan_path.read_bytes());units={r['task_id']:r for r in plan['tasks']}
assert plan['status']=='in_progress' and len(plan['requirements'])==33 and len(units)==34
assert units['TASK-012']['status']==units['TASK-013']['status']=='completed' and units['TASK-014']['status']=='in_progress'
assert units['TASK-014']['acceptance_criteria']==st['baseline']['criteria']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
instructions=ref(BASE/'corpus-inventory-round4-conditional-instructions.md')
assert instructions['sha256']=='c91da59e60c97411c408617c729a2e070388dc7bb110c859c64443e6e00c2fe0'
common_ref=ref(BASE/'corpus-round4-common-reader/common-observation.json')
common=json.loads((ROOT/common_ref['path']).read_bytes())
assert common['status']=='actual_common_public_research_observation_passed'
assert common['binding']['assignment']=='MANAGER-G5' and common['binding']['actor']=='/root/migration_manager_g5'
for r in common['evidence']:assert ref(r['path'])==r,r
for key in ('result','terminal'):assert ref(common[key]['path'])==common[key],common[key]
observed=json.loads((ROOT/common['result']['path']).read_bytes())
assert observed['status']=='passed' and observed['exit_code']==0
assert observed['operation']=='records_v2.validate'
assert observed['arguments']==['Research/Problems/observer-rest-projector/research-manifest.json']
assert observed['result']['status']=='valid_source_linked_records' and observed['result']['documents']==2
assert observed['pre_identity_check']==observed['post_identity_check']
terminal=json.loads((ROOT/common['terminal']['path']).read_bytes())
assert terminal['actual_terminal']['exit_code']==0 and 'session_id' not in terminal['actual_terminal']
assert terminal['actual_returns'][-1]==terminal['actual_terminal']
assert common['root_manifest']==ref('Research/Problems/observer-rest-projector/research-manifest.json')
for r in common['current_reuse_bindings']:assert ref(r['path'])==r,r
old_ref=ref(BASE/'inputs-G5-CORPUS-round3.json');assert old_ref['sha256']=='ba3ef80e3299c0473ac6ac97a5052b17e158c25ee724ef55d64f0690c6e37bc1'
old=json.loads((ROOT/old_ref['path']).read_bytes());assert len(old['selected_inputs'])==80
assert old['original_unit']['acceptance_criteria']==units['TASK-014']['acceptance_criteria']
assert old['original_unit']['verification_steps']==units['TASK-014']['verification_steps']
assert ref(old['source_navigation']['path'])==old['source_navigation']
nav=json.loads((ROOT/old['source_navigation']['path']).read_bytes());nav_refs={}
def collect(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:nav_refs[(v['path'],v['sha256'])]=v
  else:
   for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
collect(nav)
for r in nav_refs.values():assert ref(r['path'])==r,r
map_ref=ref('Research/lean-migration-map.json')
assert map_ref['sha256']=='3215d67cf45841d808e9a53767ff2ea8d49c19c053463dee529ed0c2933f67cd'
map_bytes=(ROOT/map_ref['path']).read_bytes();map_copy=BASE/'corpus-round4-map-preimage.json'
with map_copy.open('xb') as f:f.write(map_bytes)
assert ref(map_copy)['sha256']==map_ref['sha256']
contract=json.loads((BASE/'contract-G5-PILOT-DELIVERY-round5.json').read_bytes())
assert ref(BASE/'contract-G5-PILOT-DELIVERY-round5.json')['sha256']=='4b6f03a2c1255e422ba98cef0be6f7d25159eb98273cef3025a516336b39acbc'
assert len(contract['sources'])==62
selected=[instructions,old['source_navigation'],map_ref,common_ref];dispositions=[]
for index,r in enumerate(old['selected_inputs']):
 if index==0:
  dispositions.append({'prior':r,'current':instructions,'reason':'Current original014 instructions replace prior round3 release; full scope, prior incidents and remaining duties retained.'});continue
 if index==2:
  dispositions.append({'prior':r,'current':map_ref,'preserved_current':ref(map_copy),'reason':'Continue the actual accepted and installed round3 map; older map remains in its exact established predecessor lineage.'});continue
 if index==15:
  current=contract['sources'][47];assert current['path']=='control_records/physics/native-delivery-profiles/delivery-r9.json'
  dispositions.append({'prior':r,'current':current,'reason':'Genuine current R9 delivery profile replaces retained R8; old qualification remains historical.'});selected.append(current);continue
 if index>=42:
  dispositions.append({'prior':r,'reason':'Former pilotR4/projectorR7/TargetR9 or corresponding manager/preimage/earlier-corpus evidence retained through exact historical packet; current genuine pilotR5/projectorR8/TargetR10 set is selected below. No old acceptance is relabeled current.'});continue
 now=ref(r['path'])
 if now!=r:
  assert r['path']=='tools/physics/native_pdf.py' or r['path'].startswith('Research/Problems/observer-rest-projector/'),r
  dispositions.append({'prior':r,'current':now,'reason':'Authorized native PDF adapter or genuine current pilot source-record successor; exact prior bytes and change lineage are retained by their originating owners.'})
 selected.append(now)
for verified in (pilot,projector):selected.extend(artifact_ref(i) for i in verified['artifacts'])
# Exact current engineering/result/semantic inputs; omit redundant terminal/page wrappers.
indices=[1,4,5,6,8,10,14,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,38,39,45,47,54,60]
for index in indices:
 r=contract['sources'][index];assert ref(r['path'])==r,r;selected.append(r)
current_policy=ref(BASE/'projector-axiom-policy-four-module-r10.json')
assert current_policy['sha256']=='542e10f30b1fd568456fdfa151ec2aba61c5c7f40864c098ae518874ad019b9e'
selected.append(current_policy)
# Keep the complete accepted prior corpus product as shared history; each origin's
# own candidate/review and all distinct incident chains remain attributable role context.
for identity in ['G5-CORPUS-IMPL-R3-RESULT','G5-CORPUS-SEN-R3-SYNTHESIS']:
 selected.append(artifact_ref(identity))
selected=list({r['path']:r for r in selected}.values());assert len(selected)<=150
for r in selected:assert ref(r['path'])==r,r
context=keep('corpus-plan-context-round4.json',{'plan_id':plan['plan_id'],'revision':plan['revision'],'unit':units['TASK-014'],'requirements':[r for r in plan['requirements'] if r['requirement_id'] in units['TASK-014']['requirement_ids']],'scope':'Current original014 after genuine original013; all33requirements/34units/ninepapers retained.'})
packet=keep('inputs-G5-CORPUS-round4.json',{'original_unit':units['TASK-014'],'selected_inputs':selected,'source_navigation':old['source_navigation'],'plan_context':context,'prerequisite_verification':pilot,'current_projector_verification':projector,'common_public_research_observation':common_ref,'instructions':(ROOT/instructions['path']).read_text(),'disposition_vocabulary':old['disposition_vocabulary'],'historical_predecessor':old_ref,'prior_input_dispositions':dispositions,'map_preimage':{'original':map_ref,'preserved':ref(map_copy)},'scope':'Complete original014 current applicability and exact affected successors. Prior corpusR3/current map, all three distinct R2/R3 exposure incidents/unknowns and audited dispositions remain history. No new initial-independence or later mathematics/publication completion claim.'})
baseline=copy.deepcopy(st['baseline']);baseline['inputs']=[packet if r==old_ref else context if r==old['plan_context'] else r for r in baseline['inputs']]
assert packet in baseline['inputs'] and context in baseline['inputs']
assert {k:v for k,v in baseline.items() if k!='inputs'}=={k:v for k,v in st['baseline'].items() if k!='inputs'}
prepared=keep('corpus-round4-definition-prepared.json',{'baseline':baseline,'packet':packet,'plan_context':context,'current_task_revision':s['revision'],'prior_baseline':st['digest'],'scope':'Preparation only. Actual current role pairs/catalog/native settings/capacity and real stopped-owner receipts still precede each supported material rebind. No canonical mutation, native wake or changed candidate access.'})
assert state()['revision']==s['revision'] and (ROOT/map_ref['path']).read_bytes()==map_bytes
print(json.dumps({'prepared':prepared,'selected_inputs':len(selected),'canonical_mutations':0,'dispatches':0}),flush=True)
