"""Prepare the original target owner with current operative inputs and separate history."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner

def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
def read(r):
 assert ref(r['path'])==r
 return json.loads((ROOT/r['path']).read_bytes())
s=state();assert s['revision']==1467 and s['status']=='open';tr=ref(TASKDIR/'task.json');o=s['orchestration'];assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
aid='G5-PROJECTOR-TARGETS';sid='PROJECTOR-TARGETS';a=o['assignments'][aid];st=o['subtasks'][sid]
assert a['state']=='completed' and a['round']==st['round']==10 and a['native_id']=='/root/migration_manager_g5/projector_targets'
assert all(x['state'] in ('completed','stopped','revoked') for k,x in o['assignments'].items() if k!='MANAGER-G5')
verified={dep:owner.verified_current(o,dep,s,ROOT,TASKDIR) for dep in dict.fromkeys(st['baseline']['dependencies']+['NATIVE-DELIVERY','DELIVERY-CHECK','PUBLICATION-INPUTS'])}
assert verified['NATIVE-TRUST']['result_id']=='G5-RESULT-NATIVE-R13' and verified['NATIVE-DELIVERY']['result_id']=='G5-RESULT-NATIVE-DELIVERY-R10' and verified['DELIVERY-CHECK']['result_id']=='G5-RESULT-DELIVERY-CHECK-R7'
assert read(ref(BASE/'consumer-reader-r7-integration-terminal.json'))['exit_code']==0 and read(ref(BASE/'delivery-reader-r10-consumer-r7-plan-terminal.json'))['exit_code']==0
planpath=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=json.loads(planpath.read_bytes());assert plan['revision']==464 and plan['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34 and next(x for x in plan['tasks'] if x['task_id']=='TASK-015')['status']=='in_progress'
catref=ref(BASE/'target-reader-r11-catalog.json');cat=read(catref);assert not cat['invalid_roles'] and cat['index_status']=='current';entry=next(x for x in cat['valid_roles'] if x['name']==a['role']['name']);role=dict(a['role'],catalog=catref)
for p,h,cp in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:assert role[p]==entry[cp] and role[h]==entry[h]==ref(role[p])['sha256']
settingsref=ref(BASE/'target-reader-r11-settings.json');settings=read(settingsref);assert settings['effective_equality'] and settings['model']=='gpt-6-astra' and settings['effort']=='xhigh' and settings['native_id']==a['native_id'] and settings['no_override']
nativeref=ref(BASE/'target-reader-r11-native-capacity.json');native=read(nativeref);assert native['retained_receipt']==a['observations'][-1]['receipt'] and native['available_slots']>=1
actorrows=native['actual_current_roster']['result']['agents'];assert {x['agent_name'] for x in actorrows if x['agent_status']=='running'}=={'/root','/root/migration_manager_g5'}
awareness=ref(BASE/'target-reader-r11-scoped-awareness.json');assert read(awareness)['curator_awareness']['state']=='clear'
priorbaseline=baseline_ref(sid);assert priorbaseline['sha256']==st['digest'] and read(priorbaseline)==st['baseline']
priorcontract=next(r for r in st['baseline']['inputs'] if 'contract-G5-PROJECTOR-TARGETS' in r['path']);assert priorcontract in a['context'];read(priorcontract)
old={'path':'tools/physics/formal_check.py','sha256':'fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe'};preimage=ref(BASE/'native-paired-reader-install-r13-preimages/formal_check.py');assert preimage['sha256']==old['sha256'] and a['context'].count(old)==1
retained=[]
for r in a['context']:
 current=preimage if r==old else r;assert ref(current['path'])==current;retained.append({'original':r,'retained':current,'status':'historical_attribution_not_current_lease'})
snap=BASE/'target-reader-r11-task-r1467.json'
with snap.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
history=keep('target-reader-r11-history.json',{'prior_baseline':priorbaseline,'prior_contract':priorcontract,'prior_context_dispositions':retained,'actual_prior_stop':a['observations'][-1],'construction_snapshot':ref(snap),'scope':'All76 prior exact input references retained with only old live adapter resolved to its immutable same-byte preimage. Historical ownership/results are not current eligibility. The selected current operative set is explicit in the new contract; no history or required scientific source is deleted.'})
priorleaf=artifact_ref('G5-PROJECTOR-TARGETS-R10-RESULT');leaf=read(priorleaf);adoptionref=artifact_ref('G5-PROJECTOR-TARGETS-R10-ADOPTION');adoption=read(adoptionref)
# Original own R10 records are exact predecessor inputs to derive/compare; their old adapter-bearing approvals remain historical, not current approvals.
predecessor_keys=['environment','native_inventory','shared_compile','trusted_template_export','question','source_model','admissibility','witness_source','witness_compile','witness_replay','source_derivation_provenance','frozen_target']
predecessors=[adoption[k] for k in predecessor_keys]+[priorleaf,adoptionref,leaf['manager_assembly'],leaf['native_chain'],leaf['operative_evidence'],leaf['checks'],leaf['preservation'],leaf['result'],leaf['native_outer_terminal'],leaf['pure_outer_terminal']]
current_names=['tools/physics/formal_check.py','tools/physics/run_confined.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/schema/formal-runtime-v1.json','aether-flow-ontology/lean/Tools/Export.lean','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean','control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json','control_records/physics/runtime-selection-four-module-r7.json','tools/runtime/runtime-inputs.json']
current=[ref(n) for n in current_names];assert current[0]['sha256']=='ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17'
current += [r for r in a['context'] if '/template02/' in r['path']]
assert len([r for r in current if '/template02/' in r['path']])==1
policy=artifact_ref('G5-POLICY-PROJECTOR-TARGETS');instructions=ref(BASE/'target-reader-r11-conditional-instructions.md');assert instructions['sha256']=='d847add1108ee2c953564fb2a4175d352b45d33a6e8201e388ffd00f97904e45'
upstream=[artifact_ref(x) for x in ['G5-NATIVE-R13-RESULT','G5-NATIVE-DELIVERY-R10-RESULT','G5-DELIVERY-CHECK-R7-RESULT']]
meta=[history,preimage,instructions,catref,settingsref,nativeref,awareness,ref(BASE/'native-paired-reader-install-r13-broader-impact.json')]
context=[]
for r in [policy,*current,*predecessors,*upstream,*meta]:
 assert ref(r['path'])==r and (ROOT/r['path']).stat().st_size<=250000
 if r not in context:context.append(r)
b=copy.deepcopy(st['baseline']);b.update(objective='Renew the independent projector target/environment/native-mechanism records after isolated formal-reader R13, preserving exact mathematics and applicable admitted R10 native evidence.',authority='Existing full-plan implementation and actual current R13/R10/distinct-consumerR7 verification; original independent target owner with own evidence root only.',deliverable='Current complete typed target/environment/inventory and pending manager assembly, exact per-field source/type/provenance deltas, applicable retained native evidence and real affected public-reader observations.',stop='Return original three criteria and exact stopped pending assembly or concrete preserved owner gate. No scientific redesign, manager approval, protected-source edit, arbitrary native replay or qualification campaign.')
contract={'task_id':TASK,'execution_id':o['execution_id'],'generation':5,'assignment_id':aid,'native_id':a['native_id'],'subtask':sid,'proposed_round':11,'role':role,'criteria':b['criteria'],'requirements':b['requirements'],'reads':b['reads'],'writes':b['writes'],'protected':b['protected'],'policy':policy,'current_operative_inputs':current,'exact_predecessors_to_renew_or_compare':predecessors,'current_upstream_results':upstream,'historical_attribution':history,'sources':context,'instructions_file':instructions,'instructions':(ROOT/instructions['path']).read_text(),'instruction_status':'Actual current prerequisites verified during preparation. Same-original first followup is required reading only; committed reads, current admission/checkpoints and NEW release remain.','required_reads':['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],'construction_snapshot':ref(snap),'construction_is_not_current_lease':True,'current_prerequisites':{dep:{'result_id':v['result_id'],'round':v['round'],'baseline':v['baseline']} for dep,v in verified.items()},'input_selection':'Current operative code/runtime/source refs, exact R10 predecessor records, current prerequisite result leaves and complete baseline/policy/contract remain directly bound. Older unused context versions retain exact source/hash attribution in history rather than repeated direct current admission. All nested operative scientific/native/trust reference edges still require exact before-use validation and complete current public traversal; this packaging is no source/currentness exemption.','observed_plan':{'revision':464,'sha256':ref(planpath)['sha256'],'active_original':'TASK-015'},'scope':'Same independent generic owner; original3criteria and later six-function scientific team/full33/34/ninepaper duties. No shared install, protected Lean/proof change, Task/Plan/Git or external distribution.'}
cp=keep('contract-G5-PROJECTOR-TARGETS-reader-r11.json',contract);b['inputs']=[policy,cp];context.append(cp)
for k in ['category','criteria','requirements','dependencies','slots','reads','writes','protected','implementation_required']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit'])
for k in ['objective','authority','deliverable','stop']:fit[k]=b[k]
definition={'subtask_id':sid,'baseline':b,'reason':'Exact formal reader whole-file transition affects environment/native inventory/trust bindings; current owner renews only those records and genuine affected checks, preserving mathematical source and actual unchanged native evidence. Complete historical refs remain retained separately; no dependency waiver.'};owner.validate_event_data('subtask.revise',definition)
prepared=keep('target-reader-r11-prepared.json',{'definition':definition,'contract':cp,'role':role,'fit':fit,'context':context,'settings':settingsref,'native':nativeref,'history':history,'canonical_mutations':0,'native_wakes':0})
request=keep('target-reader-r11-revise-request.json',{'label':'target-reader-r11-revise','kind':'subtask.revise','data':definition,'summary':'Bind original independent projector target reader transition under unchanged mathematical criteria.','evidence':[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],'current_summary':'Current delivery and distinct consumer verified; exact projector target/trust bindings next. Original015/full33/34/ninepapers and independent scientific gates remain.','next_step':'Actual definition terminal, exact same-owner non-waking packet/input commit, then required reads/admission/checkpoints and NEW release.'})
assert ref(TASKDIR/'task.json')==tr
print(json.dumps({'prepared':prepared,'contract':cp,'request':request,'selected_context_count':len(context),'historical_context_refs':len(retained)}),flush=True)
