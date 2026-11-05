"""Prepare the exact reviewed one-file owner transition; no canonical mutation."""
from team import *
import sqlite3,tomllib,datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
def keep(name,x):
    p=BASE/name
    if p.exists():
        old=json.loads(p.read_bytes())
        if name=='native-paired-reader-install-r13-settings.json':
            assert {k:v for k,v in old.items() if k!='observed_at'}=={k:v for k,v in x.items() if k!='observed_at'}
        else:assert old==x
        return ref(p)
    with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
    return ref(p)
def read(r):
    assert ref(r['path'])==r
    return json.loads((ROOT/r['path']).read_bytes())
s=state();assert s['revision']==1443 and s['status']=='open'
o=s['orchestration'];a=o['assignments']['G5-NATIVE'];st=o['subtasks']['NATIVE-TRUST']
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and a['state']=='completed' and a['round']==st['round']==12
assert a['native_id']=='/root/migration_manager_g5/native_trust'
assert all(v['state'] in ('completed','revoked','stopped') for k,v in o['assignments'].items() if k!='MANAGER-G5')
registration=ref(BASE/'native-paired-reader-final01-registration.json');reg=read(registration)
assert reg['revision']==1443 and reg['status']=='two_serial_events_committed'
assert artifact_ref(reg['artifact_id'])==reg['canonical_result']
assert (ROOT/reg['canonical_result']['path']).read_bytes()==(ROOT/reg['owned_result']['path']).read_bytes()
inspection=read(reg['inspection']);assert inspection['status']=='passed_as_stopped_finite_engineering_assessment' and inspection['installed_changes']==0
Q=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE/paired-reader-assessment/readscope-continuation';W=Q.parent
proposal=read(ref(Q/'install-proposal01.json'))
planpath=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan=json.loads(planpath.read_bytes());assert plan['revision']==461 and len(plan['requirements'])==33 and len(plan['tasks'])==34
assert next(x for x in plan['tasks'] if x['task_id']=='TASK-015')['status']=='in_progress'
assert next(x for x in plan['tasks'] if x['task_id']=='TASK-007')['acceptance_criteria']+next(x for x in plan['tasks'] if x['task_id']=='TASK-008')['acceptance_criteria']==st['baseline']['criteria']
taskref=ref(TASKDIR/'task.json');snap=BASE/'native-paired-reader-install-r13-task-r1443.json'
if snap.exists():assert snap.read_bytes()==(TASKDIR/'task.json').read_bytes()
else:
    with snap.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
catalog=ref(BASE/'native-paired-reader-install-r13-catalog.json');cat=read(catalog);assert cat['index_status']=='current' and not cat['invalid_roles']
chosen=next(x for x in cat['valid_roles'] if x['name']==a['role']['name']);role=dict(a['role'],catalog=catalog)
for pk,hk,ck in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:assert role[pk]==chosen[ck] and ref(role[pk])['sha256']==role[hk]==chosen[hk]
con=sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro',uri=True);con.row_factory=sqlite3.Row
rows=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(ident,)).fetchone()) for ident in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b','01a12b8d-2fee-75f3-b4bb-c2e4e19266c6']];con.close()
assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in rows)
link=json.loads(rows[-1]['source'])['subagent']['thread_spawn'];assert link['parent_thread_id']==rows[1]['id'] and link['agent_path']==a['native_id']
cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes();conf=tomllib.loads(cfg.decode());ag=conf.get('agents',{})
assert not ag.get('default_subagent_model') and not ag.get('default_subagent_reasoning_effort') and not any(isinstance(v,dict) and v.get('config_file') for v in ag.values()) and not (ROOT/'.codex/config.toml').exists()
settings=keep('native-paired-reader-install-r13-settings.json',{'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':rows,'model':'gpt-6-astra','effort':'xhigh','config_sha256':hashlib.sha256(cfg).hexdigest(),'global_default_context_only':{'model':conf.get('model'),'effort':conf.get('model_reasoning_effort')},'subagent_override':False,'role_pair_full_read':'0a83ea','same_native_stop':reg['native_stop'],'capacity_observation':'Actual current Root-inclusive collaboration.list_agents returned Root/G5 running and original IMPL/NATIVE completed; two active of four. Fresh dispatch capacity will be bound immediately before assignment.inputs.'})
awareness=ref(BASE/'native-paired-reader-install-r13-awareness.json');aw=read(awareness);assert aw['returncode']==0 and aw['result']['curator_awareness']['state']=='clear'
pre_dir=BASE/'native-paired-reader-install-r13-preimages';pre_dir.mkdir(exist_ok=True)
old=ref('tools/physics/formal_check.py');assert old['sha256']=='fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe'
if (pre_dir/'formal_check.py').exists():assert (pre_dir/'formal_check.py').read_bytes()==(ROOT/old['path']).read_bytes()
else:
    with (pre_dir/'formal_check.py').open('xb') as f:f.write((ROOT/old['path']).read_bytes())
candidate=BASE/'native-paired-reader-install-r13-candidate.py'
if candidate.exists():assert candidate.read_bytes()==(W/'stage01/formal_check.py').read_bytes()
else:
    with candidate.open('xb') as f:f.write((W/'stage01/formal_check.py').read_bytes())
assert ref(candidate)['sha256']=='ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17'
change={'path':old['path'],'preimage':ref(pre_dir/'formal_check.py'),'postimage':ref(candidate),'original_stage':ref(W/'stage01/formal_check.py'),'diff':ref(W/'stage01/formal_check.diff'),'allowed_delta':'Exactly the reviewed immutable row-byte Mapping and its decode-use adjustments; no other installed path.','rollback':'Only exact current postimage may be restored to the immutable preimage under still-current authority; preserve all records and report actual partial state.'}
history=keep('native-paired-reader-install-r13-input-history.json',{'prior_context':a['context'],'prior_baseline':baseline_ref('NATIVE-TRUST'),'construction_snapshot':ref(snap),'mutable_preimage_replacement':{'old_live_ref':old,'immutable_preimage':change['preimage']},'meaning':'Preserve historical contracts/receipts as exact immutable provenance. Replace the sole operative direct installed preimage reference in current context; the operation checks actual pre/post installed bytes separately. No old environment or historical result is relabeled current.'})
# Exact current producer/consumer edges, inspected independently of validation.
manifest=ref('Research/Problems/observer-rest-projector/research-manifest.json');m=read(manifest)
formal=m['documents'][0]['formal_evidence'][0];fr=read(formal);target=read(fr['target']);env=read(target['environment_closure']);pol=read(fr['trust_policy']);inv=read(pol['native_mechanism_inventory'])
assert env['adapter']==old and old in inv['sources']
delivery_manifest=m['documents'][0]['delivery']['manifest'];dm=read(delivery_manifest)
assert dm['documents'][0]['formal_evidence'] and formal in dm['documents'][0]['formal_evidence']
legacy=ref('Research/Problems/source-boundary-audit/research-manifest.json');lm=read(legacy);assert lm['schema_version']==1 and all(set(d)=={'document_id','entrypoint','fragments','delivery'} for d in lm['documents'])
current_sources=[]
for sid in ['PROJECTOR-TARGETS','PROJECTOR','PILOT-DELIVERY','CORPUS-INVENTORY','NATIVE-DELIVERY','DELIVERY-CHECK','PUBLICATION-INPUTS']:
    v=o['subtasks'][sid]['verified'][-1]
    current_sources.append({'subtask':sid,'round':v['round'],'result_id':v['result_id'],'artifacts':[artifact_ref(k) for k in v['artifacts']],'inspection':v['inspection']})
broader=keep('native-paired-reader-install-r13-broader-impact.json',{'kind':'selected_current_consumer_binding_inspection','task_snapshot':ref(snap),'plan':ref(planpath),'changed_path':old['path'],'exact_edges':{'research_manifest':manifest,'formal_record':formal,'target':fr['target'],'environment':target['environment_closure'],'trust_policy':fr['trust_policy'],'native_inventory':pol['native_mechanism_inventory'],'scientific_delivery_manifest':delivery_manifest,'scientific_delivery_record':m['documents'][0]['delivery']['record']},'direct_adapter_matches':2,'shared_edition_scope':'The incomplete-note has no direct formal_evidence but shares the scientific accepted edition. Its current delivery pointer is not exempt: freshness inspects the accepted-result sibling. Retain render bytes, renew actual affected consumer binding. Root public-source corroboration a2f171/c0c6a9 and e8e2b0/e322de/6603c0/d00e40/faf68c; no new validator/native call.','selected_canonical_results':current_sources,'owner_route':['G5-NATIVE exact installed reader engineering','Original PROJECTOR-TARGETS and FOUNDATIONS-TARGETS immutable environment/native inventory successors','MANAGER-G5 target/trust/policy/approval/current input reconciliation','Original separate IMPL and distinct integrated RB current typed/scientific/nonvacuity renewal, with actual public acceptance','G5-PILOT-DELIVERY current scientific delivery/Research metadata and consumer renewal; G5-CORPUS owner exact affected applicability rather than new inventory mathematics'],'retention':'Unchanged source, native compile/complete export/replay, rendered bytes and prior visual observations remain attributable. Determine permitted reuse from actual consuming APIs; do not label old formal/Research freshness current after adapter changes. No blanket native or nine-paper rerender.','legacy_boundary':{'reference':legacy,'schema_version':1,'direct_v2_formal_evidence_field':False,'disposition':'Legacy schema1 document has entrypoint/fragments/delivery only; no direct v2 formal_evidence field. No current v2 proof or general legacy/project validation claim.'},'finite_scope':'Direct selected metadata/source inspection only; no public validator/native call or universal project-wide exclusion. The worker finite44-record Foundations impact and two-draft analysis remain separately attributed.'})
upstream=[]
for dep in st['baseline']['dependencies']:
    v=owner.verified_current(o,dep,s,ROOT,TASKDIR);upstream.extend(artifact_ref(k) for k in v['artifacts']);upstream.extend(v['inspection'])
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE';b=copy.deepcopy(st['baseline'])
b.update(objective='Install and verify the exact lossless complete formal-reader representation that passed finite tests and real paired measurements, preserving all scientific gates and existing limits.',authority='Existing full-plan local implementation authority and exact reviewed stopped original-owner engineering result; one installed adapter path only.',writes=[own,'tools/physics/formal_check.py'],deliverable='Exact installed pre/post receipt, finite affected installed-reader tests, preservation and original six-criterion engineering dispositions with separately owned current target/review/public-consumer renewal pending.',stop='Stop every helper and writer after the installed engineering return; original target/scientific/public acceptance owners then complete genuinely affected gates.',rationale='Same originating physics-delivery engineer owns the trusted reader systems implementation; distinct mathematical target, scientific review and public consumer owners remain accountable.')
b['reads']=list(a['fit']['reads'])
b['protected']=list(dict.fromkeys([p for p in b['protected'] if p!='tools/physics/formal_check.py']+['tools/physics/run_confined.py','control_records/physics/native-profiles','aether-flow-ontology','Research','tests']))
instructions=ref(BASE/'native-paired-reader-install-r13-instructions.md')
newrefs=[change['preimage'],change['postimage'],history,broader,settings,awareness,catalog,registration,reg['inspection'],reg['native_stop'],reg['canonical_result'],ref(BASE/'native-paired-reader-final01-registration-terminal.json'),ref(Q/'result01.json'),ref(Q/'result-leaf01.json'),ref(Q/'install-proposal01.json'),ref(Q/'install-proposal01.md'),ref(Q/'selected-consumer-impact01.json'),ref(Q/'delivery-consumer-impact01.json'),ref(Q/'measured-pair-summary01.json'),ref(Q/'final-terminal01.json'),ref(Q/'final-preservation01.json'),instructions,*upstream]
context=[]
assert a['context'].count(old)==1
for r in [*(change['preimage'] if r==old else r for r in a['context']),*newrefs]:
    assert ref(r['path'])==r and (ROOT/r['path']).stat().st_size<=250000
    if r not in context:context.append(r)
assert not any(r['path']==old['path'] for r in context)
policy=artifact_ref('G5-POLICY-NATIVE-TRUST')
contract={'task_id':TASK,'execution_id':o['execution_id'],'generation':5,'assignment_id':'G5-NATIVE','native_id':a['native_id'],'subtask':'NATIVE-TRUST','proposed_round':13,'role':role,'criteria':b['criteria'],'requirements':b['requirements'],'reads':b['reads'],'writes':b['writes'],'protected':b['protected'],'policy':policy,'installed_change':change,'instructions_file':instructions,'instructions':(ROOT/instructions['path']).read_text(),'required_reads':['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],'source_evidence':newrefs,'historical_context':history,'construction_snapshot':ref(snap),'construction_is_not_current_lease':True,'scope':'One exact installed adapter file and own evidence root. All unchanged successful work remains attributable; no other source/profile/limit/owner change, native production, nested agents, Git or external distribution.'}
cp=keep('contract-G5-NATIVE-paired-reader-install-r13.json',contract);assert (ROOT/cp['path']).stat().st_size<250000
b['inputs']=[policy,cp];context.append(cp)
for k in ['category','criteria','requirements','dependencies','slots','implementation_required']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit'])
for k in ['objective','reads','writes','deliverable','stop','rationale','authority']:fit[k]=b[k]
definition={'subtask_id':'NATIVE-TRUST','baseline':b,'reason':'Actual stopped complete-pair assessment and finite tests support exact one-file lossless reader adoption. Preserve original six engineering criteria, all limits and distinct current target/scientific/public consumers. All affected native actors are stopped; no replacement.'}
owner.validate_event_data('subtask.revise',definition)
prepared=keep('native-paired-reader-install-r13-prepared.json',{'definition':definition,'contract':cp,'fit':fit,'role':role,'context':context,'settings':settings,'catalog':catalog,'broader_impact':broader,'construction_snapshot':ref(snap),'canonical_mutations':0,'native_wakes':0,'runtime_requirement':'Bind fresh actual Root-inclusive capacity and same-native settings evidence before input handoff.'})
request=keep('native-paired-reader-install-r13-revise-request.json',{'label':'native-paired-reader-install-r13-revise','kind':'subtask.revise','data':definition,'summary':'Freeze exact same-owner one-file formal-reader installation scope with original six criteria.','evidence':[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],'current_summary':'Staged complete pairs and finite tests passed; installation remains pending. All affected owners are stopped. Preserve full33 requirements/34units/ninepapers and all individual Foundations duties.','next_step':'Actual definition terminal, exact nonwaking input delivery, committed same-owner assignment.inputs, current reads/admission/checkpoints and NEW executable release; then one-file adoption and only affected downstream owner renewals.'})
assert ref(TASKDIR/'task.json')==taskref and state()==s
print(json.dumps({'prepared':prepared,'contract':cp,'request':request,'context_count':len(context),'broader_impact':broader,'settings':settings}),flush=True)
