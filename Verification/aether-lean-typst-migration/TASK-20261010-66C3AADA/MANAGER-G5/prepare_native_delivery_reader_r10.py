"""Same original delivery owner; current evidence renewal, no installed mutation."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
def keep(name,x):
    p=BASE/name
    with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
    return ref(p)
def read(r):
    assert ref(r['path'])==r
    return json.loads((ROOT/r['path']).read_bytes())
s=state();assert s['revision']==1451 and s['status']=='open'
o=s['orchestration'];a=o['assignments']['G5-NATIVE-DELIVERY'];st=o['subtasks']['NATIVE-DELIVERY']
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and a['state']=='completed' and a['round']==st['round']==9
assert a['native_id']=='/root/migration_manager_g5/native_delivery' and st['baseline']['category']=='generic' and len(st['baseline']['criteria'])==4
native=owner.verified_current(o,'NATIVE-TRUST',s,ROOT,TASKDIR);assert native['result_id']=='G5-RESULT-NATIVE-R13' and native['round']==13
assert read(ref(BASE/'native-paired-reader-install-r13-integration-terminal.json'))['exit_code']==0
assert read(ref(BASE/'native-paired-reader-r13-plan-terminal.json'))['exit_code']==0
for dep in st['baseline']['dependencies']:owner.verified_current(o,dep,s,ROOT,TASKDIR)
planpath=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=json.loads(planpath.read_bytes())
assert plan['revision']==463 and plan['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34
assert next(t for t in plan['tasks'] if t['task_id']=='TASK-015')['status']=='in_progress'
assert all(x['state'] in ('completed','stopped','revoked') for aid,x in o['assignments'].items() if aid!='MANAGER-G5')
assert a['observations'][-1]['receipt']['tool']=='collaboration.list_agents'
entry=next(x for x in a['observations'][-1]['receipt']['result']['agents'] if x['agent_name']==a['native_id']);assert entry['agent_status']=='completed' or isinstance(entry['agent_status'],dict) and set(entry['agent_status'])=={'completed'}
catalog=ref(BASE/'native-delivery-reader-r10-catalog.json');cat=read(catalog);assert cat['index_status']=='current' and not cat['invalid_roles']
selected=next(x for x in cat['valid_roles'] if x['name']==a['role']['name']);role=dict(a['role'],catalog=catalog)
for pk,hk,ck in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:assert role[pk]==selected[ck] and ref(role[pk])['sha256']==role[hk]==selected[hk]
settings=ref(BASE/'native-delivery-reader-r10-settings.json');sett=read(settings);assert sett['effective_equality'] and sett['model']=='gpt-6-astra' and sett['effort']=='xhigh' and not (ROOT/'.codex/config.toml').exists()
taskref=ref(TASKDIR/'task.json');snap=BASE/'native-delivery-reader-r10-task-r1451.json'
with snap.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
old={'path':'tools/physics/formal_check.py','sha256':'fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe'}
preimage=ref(BASE/'native-paired-reader-install-r13-preimages/formal_check.py');assert preimage['sha256']==old['sha256']
current=ref('tools/physics/formal_check.py');assert current['sha256']=='ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17' and a['context'].count(old)==1
history=keep('native-delivery-reader-r10-history.json',{'prior_baseline':baseline_ref('NATIVE-DELIVERY'),'prior_context':a['context'],'prior_native_stop':a['observations'][-1],'construction_snapshot':ref(snap),'replacement':{'historical_live_reference':old,'immutable_same_byte_preimage':preimage,'current_adapter':current},'scope':'Only direct old live adapter hash drifted among68 predecessor refs. Preserve old contract/read/run/qualification statements as attributable history; current instruction governs revalidation and does not repeat old installed/R9 qualification work.'})
prior=artifact_ref('G5-NATIVE-DELIVERY-R9-RESULT');prior_result=read(prior)
consumer=artifact_ref('G5-DELIVERY-CHECK-R6-RESULT');read(consumer)
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE-DELIVERY'
instructions=ref(BASE/'native-delivery-reader-r10-conditional-instructions.md');assert instructions['sha256']=='2ac6129048e0661b14e8f0ed1a67278de80a3e712e45876853e8c8f81f937d6f'
extra=[history,settings,catalog,current,instructions,prior,prior_result['result'],prior_result['guide'],prior_result['qualification'],prior_result['profile'],prior_result['runtime'],consumer,artifact_ref('G5-NATIVE-R13-RESULT'),ref(BASE/'native-paired-reader-install-r13-integration.json'),ref(BASE/'native-paired-reader-install-r13-integration-terminal.json'),ref(BASE/'native-paired-reader-install-r13-final-manager-inspection.json'),ref(BASE/'native-paired-reader-r13-plan-evidence.json'),ref(BASE/'native-paired-reader-r13-plan-terminal.json'),ref(BASE/'native-paired-reader-r13-topological-renewal-preparation.json'),ref(BASE/'native-paired-reader-install-r13-broader-impact.json')]
N=BASE.parent/'work/G5-NATIVE/paired-reader-install-r13'
extra += [ref(N/n) for n in ['result.json','retained-applicability.json','preservation.json','tests01/result.json','final-terminal.json']]
context=[]
for r in [*(preimage if r==old else r for r in a['context']),*extra]:
    assert ref(r['path'])==r and (ROOT/r['path']).stat().st_size<=250000
    if r not in context:context.append(r)
b=copy.deepcopy(st['baseline'])
b.update(objective='Renew exact current native/PDF delivery engineering evidence after the isolated formal-reader R13 transition, retaining unchanged observed operations and all four original criteria.',authority='Existing full-plan implementation and current verified R13 engineering; same originating generic owner, own-root-only affected evidence revalidation.',writes=[own],deliverable='Current-round four-criterion engineering applicability and genuinely affected public-reader evidence, exact retained source/profile/native/page scope, preserved failures and actual stopped handoff; no installed or profile change.',rationale='The same original physics-delivery engineer owns native PDF/delivery interfaces; formal reader whole-file pins changed while PDF/runtime mechanism bytes remain. Current consumer and scientific owners remain distinct.',stop='Return exact immutable current evidence and actual stopped helpers/writers; leave distinct consumer and original target/scientific/Research renewals to their original owners.')
b['protected']=list(dict.fromkeys(b['protected']+['tools','tests','control_records','aether-flow-ontology','Research','.sys4ai/physics/runtime']))
policy=artifact_ref('G5-POLICY-NATIVE-DELIVERY')
contract={'task_id':TASK,'execution_id':o['execution_id'],'generation':5,'assignment_id':'G5-NATIVE-DELIVERY','native_id':a['native_id'],'subtask':'NATIVE-DELIVERY','proposed_round':10,'role':role,'criteria':b['criteria'],'requirements':b['requirements'],'reads':b['reads'],'writes':b['writes'],'protected':b['protected'],'policy':policy,'instructions_file':instructions,'instructions':(ROOT/instructions['path']).read_text(),'instruction_status':'This is the actual material continuation after verified/stopped NATIVE R13 at Task1451. First wake is required reading only; current read/admission/checkpoints and NEW release remain. The source file conditional framing is discharged only by the committed baseline/input transitions.','required_reads':['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],'current_native_verification':{'result_id':native['result_id'],'round':13,'baseline':native['baseline'],'artifacts':native['artifacts']},'historical_inputs':history,'sources':extra,'construction_snapshot':ref(snap),'construction_is_not_current_lease':True,'observed_plan':{'revision':463,'sha256':ref(planpath)['sha256'],'active_original':'TASK-015'},'native_scope':'Same original actor, fresh metadata-only capacity receipt and exact effective equality before dispatch; no replacement/override/nested agent.','preserved_limits':{'native_output_bytes':2000000000,'native_profile_purpose':'initial_qualification','pdf_output_bytes':134217728,'observed_rss_bytes':4294967296,'total_seconds':300,'observed_processes':16,'diagnostic_bytes':65536,'staging_entries':4096},'full_scope':'All33requirements/34units/ninepapers and original scientific duties; no blanket rerender, native replay, acceptance waiver or external distribution.'}
cp=keep('contract-G5-NATIVE-DELIVERY-reader-r10.json',contract);assert (ROOT/cp['path']).stat().st_size<=250000
b['inputs']=[policy,cp];context.append(cp)
for k in ['category','criteria','requirements','dependencies','slots','reads','implementation_required']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit'])
for k in ['objective','reads','writes','deliverable','stop','rationale','authority']:fit[k]=b[k]
definition={'subtask_id':'NATIVE-DELIVERY','baseline':b,'reason':'Current NATIVE R13 verification changes the dependency digest and one direct reader input. Reconcile the stopped original owner through a current evidence-only round, preserving original criteria and unchanged PDF/native/source evidence; no dependency waiver or installed change.'}
owner.validate_event_data('subtask.revise',definition)
prepared=keep('native-delivery-reader-r10-prepared.json',{'definition':definition,'contract':cp,'role':role,'fit':fit,'context':context,'settings':settings,'catalog':catalog,'history':history,'canonical_mutations':0,'native_wakes':0,'next':'Commit definition, then fresh capacity/exact nonwaking material message, assignment.inputs and same-original followup. Preserve narrow preimage substitution/current adapter separately.'})
request=keep('native-delivery-reader-r10-revise-request.json',{'label':'native-delivery-reader-r10-revise','kind':'subtask.revise','data':definition,'summary':'Bind original delivery owner current evidence renewal after the exact reader change.','evidence':[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],'current_summary':'R13 reader installed and verified, Plan463 preserves007/008 completed and015 active. Same delivery owner will revalidate only genuinely affected evidence and retain unchanged actual native/PDF work.','next_step':'Observed definition terminal, then exact same-owner material input, current required reads/admission/checkpoints and NEW release; distinct consumer/scientific gates remain.'})
assert ref(TASKDIR/'task.json')==taskref
print(json.dumps({'prepared':prepared,'contract':cp,'request':request,'context_count':len(context)}),flush=True)
