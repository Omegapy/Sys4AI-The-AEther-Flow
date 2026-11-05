"""Conditional same-corpus renewal packet; no ledger event, wake or science call."""
from team import *
import argparse

ap=argparse.ArgumentParser();ap.add_argument('--bindings-sha256',required=True);args=ap.parse_args()
bp=BASE/'corpus-inventory-reader-round5-bindings.json'
assert ref(bp)['sha256']==args.bindings_sha256
b=json.loads(bp.read_bytes())
def exact(r):
    assert ref(r['path'])==r,r
    return json.loads((ROOT/r['path']).read_bytes())
def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    assert p.stat().st_size<=250000
    return ref(p)

task_before=ref(TASKDIR/'task.json');assert task_before==b['task']
s=state();o=s['orchestration'];sid='CORPUS-INVENTORY';st=o['subtasks'][sid]
assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert st['round']==4 and st['baseline']['category']=='extra-complex'
assert len(st['baseline']['criteria'])==3 and len(st['baseline']['slots'])==6
for aid,a in o['assignments'].items():
    if a['subtask_id'] in (sid,'PILOT-DELIVERY'):assert a['state']=='completed',(aid,a['state'])
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
pilot=owner.verified_current(o,'PILOT-DELIVERY',s,ROOT,TASKDIR)
projector=owner.verified_current(o,'PROJECTOR',s,ROOT,TASKDIR)
assert o['subtasks']['PILOT-DELIVERY']['round']==6 and len(pilot['criteria'])==6
assert o['subtasks']['PROJECTOR']['round']==9 and len(projector['criteria'])==3
plan=exact(b['plan']);units={r['task_id']:r for r in plan['tasks']}
assert plan['status']=='in_progress' and len(plan['requirements'])==33 and len(units)==34
assert all(units[k]['status']=='completed' for k in ('TASK-009','TASK-012','TASK-013','TASK-014'))
assert [x['task_id'] for x in plan['tasks'] if x['status']=='in_progress']==['TASK-015']
assert units['TASK-014']['acceptance_criteria']==st['baseline']['criteria']

# Bind existing canonical predecessor bytes before reading or copying history.
prior_baseline=baseline_ref(sid)
assert prior_baseline['sha256']==st['digest'] and exact(prior_baseline)==st['baseline']
old_path=str((BASE/'inputs-G5-CORPUS-round4.json').relative_to(ROOT))
old_refs=[r for r in st['baseline']['inputs'] if r['path']==old_path]
assert len(old_refs)==1
old_ref=old_refs[0];old=exact(old_ref)
assert len(old['selected_inputs'])==81
assert old['original_unit']['acceptance_criteria']==units['TASK-014']['acceptance_criteria']
assert old['original_unit']['verification_steps']==units['TASK-014']['verification_steps']
assert old['plan_context'] in st['baseline']['inputs'];exact(old['plan_context'])
nav=exact(old['source_navigation']);nav_refs={}
def collect(value):
    if isinstance(value,dict):
        if set(value)=={'path','sha256'}:nav_refs[(value['path'],value['sha256'])]=value
        else:
            for x in value.values():collect(x)
    elif isinstance(value,list):
        for x in value:collect(x)
collect(nav)
for r in nav_refs.values():assert ref(r['path'])==r,r

instructions=ref(BASE/'corpus-inventory-reader-round5-conditional-instructions.md')
assert instructions['sha256']=='684e35c2f383da1c363b181e72956e1003aed396a30f057c04442f646c0b3f87'
common_ref=b['common_observation'];common=exact(common_ref)
assert common['status']=='actual_common_public_research_observation_passed'
assert common['binding']['assignment']=='MANAGER-G5' and common['binding']['actor']=='/root/migration_manager_g5'
for r in common['evidence']:assert ref(r['path'])==r,r
observed=exact(common['result']);terminal=exact(common['terminal'])
assert observed['status']=='passed' and observed['exit_code']==0 and observed['operation']=='records_v2.validate'
assert observed['arguments']==['Research/Problems/observer-rest-projector/research-manifest.json']
assert observed['result']['status']=='valid_source_linked_records' and observed['result']['documents']==2
assert observed['pre_identity_check']==observed['post_identity_check']
assert terminal['actual_terminal']['exit_code']==0 and 'session_id' not in terminal['actual_terminal']
assert terminal['actual_returns'][-1]==terminal['actual_terminal']
assert common['root_manifest']==ref(observed['arguments'][0])
for r in common['current_reuse_bindings']:assert ref(r['path'])==r,r

map_ref=ref('Research/lean-migration-map.json')
assert map_ref==b['current_map'] and map_ref['sha256']=='4bf7ac62c126827aa91254dd2e0a1f28bf5794eda9f305527cdfeb8a4fb17e0e'
map_bytes=(ROOT/map_ref['path']).read_bytes();map_copy=BASE/'corpus-reader-round5-map-preimage.json'
with map_copy.open('xb') as f:f.write(map_bytes)
assert ref(map_copy)['sha256']==map_ref['sha256']
contract_ref=ref(BASE/'contract-G5-PILOT-DELIVERY-reader-round6.json')
assert contract_ref['sha256']=='0f37784cccea1fe15ddb2108158692a5360d728b7719eca2bff87df22d89f099'
contract=exact(contract_ref);assert len(contract['sources'])==69
for r in contract['sources']:assert ref(r['path'])==r,r
allowed_current={r['path']:r for r in contract['sources']}
for r in b['current_pilot_research_files']:
    assert r['path'].startswith('Research/Problems/observer-rest-projector/') and ref(r['path'])==r
    allowed_current[r['path']]=r
assert len(b['current_pilot_research_files'])==10

export_boundary=ref(BASE/'corpus-reader-round5-foundations-export-boundary.json')
assert export_boundary['sha256']=='6a1e398a46f855a3a4bb255772ac737bd971f2789d8569ab1b1d20a4dd50a063'
export_status=exact(export_boundary)
assert export_status['A']['status']==export_status['B']['status']=='passed'
for source in export_status['source_records']:assert ref(source['path'])==source
selected=[instructions,old['source_navigation'],map_ref,common_ref,export_boundary];dispositions=[]
for index,r in enumerate(old['selected_inputs']):
    if index==0:
        dispositions.append({'prior':r,'current':instructions,'reason':'Current R5 applicability instructions preserve the entire original014 scope and distinct exposure histories.'});continue
    if index==1:
        assert r==old['source_navigation']
        dispositions.append({'prior':r,'current':r,'reason':'Exact unchanged nine-paper/source navigation.'});continue
    if index==2:
        dispositions.append({'prior':r,'current':map_ref,'preserved_current':ref(map_copy),'reason':'Accepted installed CorpusR4 map is the current preimage; prior map remains explicitly historical.'});continue
    if index==3:
        dispositions.append({'prior':r,'current':common_ref,'reason':'Actual current G5 public observation replaces prior R4 support observation only for its exact stated covered roots.'});continue
    if index>=43:
        dispositions.append({'prior':r,'reason':'Immutable prior corpus packet retains this historical engineering/science/product lineage. Actual verified PilotR6/ProjectorR9/TargetR11/DeliveryR10/ConsumerR7 and accepted CorpusR4 references are selected below; no old native call is relabeled new.'});continue
    now=ref(r['path'])
    if now!=r:
        assert now==allowed_current[r['path']],r
        assert r['path']=='tools/physics/formal_check.py' or r['path'].startswith('Research/Problems/observer-rest-projector/'),r
        reason='Exact affected installed reader or genuinely completed PilotR6 record successor, with originating historical preservation retained.'
    else:reason='Exact unchanged selected source or public interface.'
    selected.append(now);dispositions.append({'prior':r,'current':now,'reason':reason})
assert len(dispositions)==len(old['selected_inputs'])
for verified in (pilot,projector):selected.extend(artifact_ref(i) for i in verified['artifacts'])
# The complete current pilot contract is directly retained. Its own history and
# administrative refs retain those scopes, not independent scientific credit.
selected += contract['sources'] + [contract_ref]
target_ref=ref(BASE/'projector-frozen-target-reader-r11.json')
assert target_ref['sha256']=='bab51554a3d0680847d5884839cedc2d3f4d17fc6e325606d9c16fc2800bcef4'
assert exact(target_ref)['trust_policy']==b['current_axiom_policy']
selected.append(b['current_axiom_policy']);exact(b['current_axiom_policy'])
for identity in ('G5-CORPUS-IMPL-R4-RESULT','G5-CORPUS-SEN-R4-SYNTHESIS'):
    selected.append(artifact_ref(identity))
unique={}
for r in selected:
    assert r['path'] not in unique or unique[r['path']]==r,r
    unique[r['path']]=r
selected=list(unique.values());assert len(selected)<=150
for r in selected:assert ref(r['path'])==r,r
context=keep('corpus-plan-context-reader-round5.json',{'plan_id':plan['plan_id'],'revision':plan['revision'],'unit':units['TASK-014'],'requirements':[r for r in plan['requirements'] if r['requirement_id'] in units['TASK-014']['requirement_ids']],'scope':'Affected current014 renewal after actual PilotR6 verification. Completed Plan history and sole active015 preserved; all33requirements/34units/ninepapers remain.'})
packet=keep('inputs-G5-CORPUS-reader-round5.json',{'original_unit':units['TASK-014'],'selected_inputs':selected,'source_navigation':old['source_navigation'],'plan_context':context,'prerequisite_verification':pilot,'current_projector_verification':projector,'common_public_research_observation':common_ref,'instructions':(ROOT/instructions['path']).read_text(),'disposition_vocabulary':old['disposition_vocabulary'],'historical_predecessor':old_ref,'prior_baseline':prior_baseline,'prior_input_dispositions':dispositions,'map_preimage':{'original':map_ref,'preserved':ref(map_copy)},'scope':'Complete original014 current applicability and exact affected successors. Accepted CorpusR4/current map, all distinct incidents and their limitations remain history. No pristine-context claim, invented independent review, private Foundations input, or whole-plan/scientific publication completion.'})
baseline=copy.deepcopy(st['baseline']);baseline['inputs']=[packet if r==old_ref else context if r==old['plan_context'] else r for r in baseline['inputs']]
assert packet in baseline['inputs'] and context in baseline['inputs']
assert {k:v for k,v in baseline.items() if k!='inputs'}=={k:v for k,v in st['baseline'].items() if k!='inputs'}
prepared=keep('corpus-reader-round5-definition-prepared.json',{'baseline':baseline,'packet':packet,'plan_context':context,'current_task_revision':s['revision'],'current_task':task_before,'prior_baseline':st['digest'],'prior_baseline_file':prior_baseline,'scope':'Preparation only. Genuine same-owner stops, fresh role/settings/capacity and supported material-input gates remain before original actor continuations. No event, wake or new candidate access.'})
assert ref(TASKDIR/'task.json')==task_before and ref(b['plan']['path'])==b['plan'] and (ROOT/map_ref['path']).read_bytes()==map_bytes
print(json.dumps({'prepared':prepared,'selected_inputs':len(selected),'canonical_mutations':0,'dispatches':0}),flush=True)
