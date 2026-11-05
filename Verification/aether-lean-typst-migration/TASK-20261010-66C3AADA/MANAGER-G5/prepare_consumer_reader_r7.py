"""Conditional same original consumer; prepare exact evidence only after R10 verification."""
from team import *
import argparse
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
ap=argparse.ArgumentParser();ap.add_argument('--task-revision',type=int,required=True);args=ap.parse_args()
def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
def read(r):
 assert ref(r['path'])==r
 return json.loads((ROOT/r['path']).read_bytes())
s=state();tr=ref(TASKDIR/'task.json');o=s['orchestration'];assert s['revision']==args.task_revision and s['status']=='open' and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
aid='G5-DELIVERY-CHECK';sid='DELIVERY-CHECK';a=o['assignments'][aid];st=o['subtasks'][sid]
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/delivery_consumer' and a['round']==st['round']==6
assert all(x['state'] in ('completed','stopped','revoked') for k,x in o['assignments'].items() if k!='MANAGER-G5')
verified={dep:owner.verified_current(o,dep,s,ROOT,TASKDIR) for dep in [*st['baseline']['dependencies'],'NATIVE-DELIVERY']}
assert verified['NATIVE-TRUST']['result_id']=='G5-RESULT-NATIVE-R13' and verified['NATIVE-DELIVERY']['result_id']=='G5-RESULT-NATIVE-DELIVERY-R10'
assert o['assignments']['G5-NATIVE-DELIVERY']['state']=='completed'
terminal=ref(BASE/'delivery-reader-r10-integration-terminal.json');assert read(terminal)['exit_code']==0
planpath=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=json.loads(planpath.read_bytes())
assert plan['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34 and next(x for x in plan['tasks'] if x['task_id']=='TASK-015')['status']=='in_progress'
catref=ref(BASE/'consumer-reader-r7-catalog.json');cat=read(catref);assert not cat['invalid_roles'] and cat['index_status']=='current';selected=next(x for x in cat['valid_roles'] if x['name']==a['role']['name']);role=dict(a['role'],catalog=catref)
for p,h,cp in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:assert role[p]==selected[cp] and role[h]==selected[h]==ref(role[p])['sha256']
settingsref=ref(BASE/'consumer-reader-r7-settings.json');settings=read(settingsref);assert settings['effective_equality'] and settings['model']=='gpt-6-astra' and settings['effort']=='xhigh' and settings['no_override']
assert settings['native_id']==a['native_id'] and not (ROOT/'.codex/config.toml').exists()
stop=a['observations'][-1]['receipt'];assert stop['tool']=='collaboration.list_agents';row=next(x for x in stop['result']['agents'] if x['agent_name']==a['native_id']);assert row['agent_status']=='completed' or isinstance(row['agent_status'],dict) and set(row['agent_status'])=={'completed'}
priorbaseline=baseline_ref(sid);assert priorbaseline['sha256']==st['digest'] and read(priorbaseline)==st['baseline']
priorcontract=[x for x in a['context'] if x in st['baseline']['inputs'] and 'contract-G5-DELIVERY-CHECK' in x['path']];assert len(priorcontract)==1;read(priorcontract[0])
old={'path':'tools/physics/formal_check.py','sha256':'fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe'};pre=ref(BASE/'native-paired-reader-install-r13-preimages/formal_check.py');assert pre['sha256']==old['sha256'] and a['context'].count(old)==1
current=ref('tools/physics/formal_check.py');assert current['sha256']=='ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17'
snap=BASE/('consumer-reader-r7-task-r'+str(s['revision'])+'.json')
with snap.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
history=keep('consumer-reader-r7-history.json',{'prior_baseline':priorbaseline,'prior_contract':priorcontract[0],'prior_context':a['context'],'actual_prior_stop':a['observations'][-1],'construction_snapshot':ref(snap),'replacement':{'historical_live_reference':old,'immutable_same_byte_preimage':pre,'current_adapter':current},'attribution':'Historical exact owner/source/native/page records remain history; current input substitution does not relabel earlier execution or provide a current lease.'})
instructions=ref(BASE/'consumer-reader-r7-conditional-instructions.md');assert instructions['sha256']=='7d7abf0bb402401719ec6939f909d0616d68c030b2e5620d38d66f761a3e9182'
extra=[history,catref,settingsref,instructions,current,artifact_ref('G5-DELIVERY-CHECK-R6-RESULT'),artifact_ref('G5-NATIVE-R13-RESULT'),artifact_ref('G5-NATIVE-DELIVERY-R10-RESULT'),ref(BASE/'delivery-reader-r10-final-manager-inspection.json'),ref(BASE/'delivery-reader-r10-integration.json'),terminal,ref(BASE/'native-paired-reader-install-r13-broader-impact.json')]
leaf=read(artifact_ref('G5-NATIVE-DELIVERY-R10-RESULT'))
# The registered leaf itself is sufficient to bind the current handoff; its actual fields remain owner evidence.
context=[]
for r in [*(pre if x==old else x for x in a['context']),*extra]:
 assert ref(r['path'])==r and (ROOT/r['path']).stat().st_size<=250000
 if r not in context:context.append(r)
b=copy.deepcopy(st['baseline']);b.update(objective='Renew the same independent engineering delivery consumer after the isolated formal-reader transition, preserving exact applicable native/page evidence and original three criteria.',authority='Existing full-plan implementation and current verified R13/R10 engineering; same distinct original consumer, original own-root grant and all acceptance duties.',deliverable='Compact current three-criterion consumer evidence with actual admission/non-overlap/public reader observations and exact retained genuine native/page/promotion applicability, preservation and stopped handoff.',stop='Return current three-criterion evidence and actual stopped handles/writers, or one exact preserved owner gate; no shared/profile/source change, scientific acceptance or qualification replay.')
policy=artifact_ref('G5-POLICY-DELIVERY-CHECK')
contract={'task_id':TASK,'execution_id':o['execution_id'],'generation':5,'assignment_id':aid,'subtask':sid,'proposed_round':7,'native_id':a['native_id'],'role':role,'criteria':b['criteria'],'requirements':b['requirements'],'reads':b['reads'],'writes':b['writes'],'protected':b['protected'],'policy':policy,'sources':extra,'instructions_file':instructions,'instructions':(ROOT/instructions['path']).read_text(),'instruction_status':'Actual current prerequisites have been verified during preparation. First followup is required-reading only; committed reads, fresh admission/checkpoints and NEW release still precede substantive work.','required_reads':['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],'construction_snapshot':ref(snap),'construction_is_not_current_lease':True,'observed_plan':{'revision':plan['revision'],'sha256':ref(planpath)['sha256'],'active_original':'TASK-015'},'current_prerequisites':{dep:{'result_id':v['result_id'],'round':v['round'],'baseline':v['baseline']} for dep,v in verified.items()},'historical_inputs':history,'scope':'Current distinct original generic consumer; no installed/native-profile/scientific/Research/Task/Plan/Git writes or external distribution. Preserve complete33/34/ninepaper scope and original scientific evidence-or-specific-obligation duty.'}
cp=keep('contract-G5-DELIVERY-CHECK-reader-r7.json',contract);b['inputs']=[policy,cp];context.append(cp)
for k in ['category','criteria','requirements','dependencies','slots','reads','writes','protected','implementation_required']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit'])
for k in ['objective','authority','deliverable','stop']:fit[k]=b[k]
definition={'subtask_id':sid,'baseline':b,'reason':'Verified NATIVE R13 changes upstream digest and one direct reader reference. Same original distinct consumer performs current affected revalidation, retaining exact unaffected real delivery evidence and every original criterion; no dependency waiver.'};owner.validate_event_data('subtask.revise',definition)
prepared=keep('consumer-reader-r7-prepared.json',{'definition':definition,'contract':cp,'role':role,'fit':fit,'context':context,'settings':settingsref,'catalog':catref,'history':history,'canonical_mutations':0,'native_wakes':0})
request=keep('consumer-reader-r7-revise-request.json',{'label':'consumer-reader-r7-revise','kind':'subtask.revise','data':definition,'summary':'Bind the same distinct consumer affected current evidence renewal after verified R13 and R10.','evidence':[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],'current_summary':'Delivery R10 verified at engineering scope. The original independent consumer current lease/result and downstream scientific renewals remain; original015 active and full33/34/ninepaper scope preserved.','next_step':'After actual definition terminal, exact non-waking inputs, committed assignment.inputs and same-original followup for reads/admission/checkpoints before NEW release.'})
assert ref(TASKDIR/'task.json')==tr
print(json.dumps({'prepared':prepared,'contract':cp,'request':request,'context_count':len(context)}),flush=True)
