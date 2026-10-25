"""Conditional exact common-packet preparation; no event, wake or scientific reader."""
from team import *
SID='CORPUS-INVENTORY';s=state();o=s['orchestration'];st=o['subtasks'][SID]
assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert st['round']==2 and st['baseline']['category']=='extra-complex'
assert len(st['baseline']['criteria'])==3 and len(st['baseline']['slots'])==6
for aid,a in o['assignments'].items():
 if a['subtask_id'] in (SID,'PILOT-DELIVERY'):assert a['state']=='completed',(aid,a['state'])
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
pilot=owner.verified_current(o,'PILOT-DELIVERY',s,ROOT,TASKDIR)
projector=owner.verified_current(o,'PROJECTOR',s,ROOT,TASKDIR)
assert o['subtasks']['PILOT-DELIVERY']['round']==4 and len(pilot['criteria'])==6
assert o['subtasks']['PROJECTOR']['round']==7 and len(projector['criteria'])==3
plan_path=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan=json.loads(plan_path.read_bytes());units={r['task_id']:r for r in plan['tasks']}
assert plan['status']=='in_progress' and len(plan['requirements'])==33 and len(units)==34
assert units['TASK-012']['status']==units['TASK-013']['status']=='completed' and units['TASK-014']['status']=='in_progress'
assert units['TASK-014']['acceptance_criteria']==st['baseline']['criteria']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
instructions=ref(BASE/'corpus-inventory-round3-conditional-instructions.md')
assert instructions['sha256']=='bfcef57d2fdeb80838bed01b0ecd8766edb9f1bd83d24036a98713de42697595'
old_ref=ref(BASE/'inputs-G5-CORPUS-round2.json');assert old_ref['sha256']=='e3a4cd443919b6e3a0d4f51296a8a3d4d9a48ec83fc7ead205df450654af5c56'
old=json.loads((ROOT/old_ref['path']).read_bytes());assert len(old['selected_inputs'])==63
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
assert map_ref['sha256']=='df3f2ff6ecc4f2c7a619739756cb960cfe2e9b04ec1206ec4c084a387ed0fe9a'
map_bytes=(ROOT/map_ref['path']).read_bytes();map_copy=BASE/'corpus-round3-map-preimage.json'
with map_copy.open('xb') as f:f.write(map_bytes)
assert ref(map_copy)['sha256']==map_ref['sha256']
contract=json.loads((BASE/'contract-G5-PILOT-DELIVERY-round4.json').read_bytes())
assert ref(BASE/'contract-G5-PILOT-DELIVERY-round4.json')['sha256']=='cc59af4e575589ae1565c4bfadc610abeabf45a06b7559a0d5ca780695ef99f0'
assert len(contract['sources'])==62
selected=[instructions,old['source_navigation'],map_ref];dispositions=[]
for index,r in enumerate(old['selected_inputs']):
 if index==0:
  dispositions.append({'prior':r,'current':instructions,'reason':'Current original014 instructions replace prior round2 release; full scope, prior incidents and remaining duties retained.'});continue
 if index==2:
  dispositions.append({'prior':r,'current':map_ref,'preserved_current':ref(map_copy),'reason':'Continue the actual accepted and installed round2 map; older map remains in its exact established predecessor lineage.'});continue
 if index==15:
  current=contract['sources'][47];assert current['path']=='control_records/physics/native-delivery-profiles/delivery-r8.json'
  dispositions.append({'prior':r,'current':current,'reason':'Genuine current R8 delivery profile replaces retained R5; old qualification remains historical.'});selected.append(current);continue
 if index>=42:
  dispositions.append({'prior':r,'reason':'Former pilotR3/projectorR6/TargetR8 or corresponding manager/preimage evidence retained through exact historical packet; current genuine pilotR4/projectorR7/TargetR9 set is selected below. No old acceptance is relabeled current.'});continue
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
current_policy=ref(BASE/'projector-axiom-policy-runtime-r9.json')
assert current_policy['sha256']=='f5dd0622f9875f7a60a8d0c32e6b6384876a4ba745c1f0775ec5bd18cd08e2d5'
selected.append(current_policy)
# Keep the complete accepted prior corpus product as shared history; each origin's
# own candidate/review and both distinct incident chains remain attributable role context.
for identity in ['G5-CORPUS-IMPL-R2-RESULT','G5-CORPUS-SEN-R2-SYNTHESIS']:
 selected.append(artifact_ref(identity))
selected=list({r['path']:r for r in selected}.values());assert len(selected)<=150
for r in selected:assert ref(r['path'])==r,r
context=keep('corpus-plan-context-round3.json',{'plan_id':plan['plan_id'],'revision':plan['revision'],'unit':units['TASK-014'],'requirements':[r for r in plan['requirements'] if r['requirement_id'] in units['TASK-014']['requirement_ids']],'scope':'Current original014 after genuine original013; all33requirements/34units/ninepapers retained.'})
packet=keep('inputs-G5-CORPUS-round3.json',{'original_unit':units['TASK-014'],'selected_inputs':selected,'source_navigation':old['source_navigation'],'plan_context':context,'prerequisite_verification':pilot,'current_projector_verification':projector,'instructions':(ROOT/instructions['path']).read_text(),'disposition_vocabulary':old['disposition_vocabulary'],'historical_predecessor':old_ref,'prior_input_dispositions':dispositions,'map_preimage':{'original':map_ref,'preserved':ref(map_copy)},'scope':'Complete original014 current applicability and exact affected successors. Prior corpusR2/current map, two exposure incidents/unknowns and audited dispositions remain history. No new initial-independence or later mathematics/publication completion claim.'})
baseline=copy.deepcopy(st['baseline']);baseline['inputs']=[packet if r==old_ref else context if r==old['plan_context'] else r for r in baseline['inputs']]
assert packet in baseline['inputs'] and context in baseline['inputs']
assert {k:v for k,v in baseline.items() if k!='inputs'}=={k:v for k,v in st['baseline'].items() if k!='inputs'}
prepared=keep('corpus-round3-definition-prepared.json',{'baseline':baseline,'packet':packet,'plan_context':context,'current_task_revision':s['revision'],'prior_baseline':st['digest'],'scope':'Preparation only. Actual current role pairs/catalog/native settings/capacity and real stopped-owner receipts still precede each supported material rebind. No canonical mutation, native wake or changed candidate access.'})
assert state()['revision']==s['revision'] and (ROOT/map_ref['path']).read_bytes()==map_bytes
print(json.dumps({'prepared':prepared,'selected_inputs':len(selected),'canonical_mutations':0,'dispatches':0}),flush=True)
