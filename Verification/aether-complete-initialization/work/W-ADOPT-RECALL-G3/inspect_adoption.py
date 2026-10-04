from pathlib import Path
import hashlib,json,re,datetime
ROOT=Path.cwd(); WORK=ROOT/'Verification/aether-complete-initialization/work/W-ADOPT-RECALL-G3'
def digest(p): return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def read(p): return json.loads((ROOT/p).read_text())
def ref(p): return {'path':p,'sha256':digest(p)}
def check(p,expected):
 live=digest(p)
 return {'path':p,'expected_sha256':expected,'current_sha256':live,'matches':live==expected}
def save(name,data): (WORK/name).write_text(json.dumps(data,indent=2)+'\n')
observed=datetime.datetime.now(datetime.timezone.utc).isoformat()
prior=read('Verification/aether-complete-initialization/work/W-RECALL-FINAL-G2/adoption-inspection.json')
retained=[check(r['path'],r.get('expected_sha256',r.get('sha256'))) for r in prior['code_runtime_and_retained_evidence']+prior['owner_receipts']]
for r in retained:
 r['disposition']='Adopt exact original bytes with original producer/test provenance.' if r['matches'] else 'Expected Task-owner/capture compatibility repair; inspect current full closure and require manager current isolated-reader integration. Prior runtime observation remains historical.'
assert [r['path'] for r in retained if not r['matches']]==['.agents/skills/ontology/assets/project-app/owner-compatibility.json']
origin=[]
task=read('Tasks/Task-implement-aether-flow-complete-sys4ai-initialization-2026-10-03--F0EBF352/task.json')
for aid,role in [('W-RECALL','Original core runtime and reader implementation plus 18 focused checks'),('W-RECALL-G2','Successor integration: 11 actual isolated-reader checks and initial operating-guide correction'),('W-RECALL-FINAL-G2','Final optional-runtime guidance and original evidence adoption')]:
 a=task['orchestration']['assignments'][aid]
 origin.append({'assignment':aid,'native_id':a['native_id'],'generation':a['generation'],'current_state':a['state'],'contribution':role,'result':ref('Verification/aether-complete-initialization/work/'+aid+'/result.json')})
root_read_path='Verification/aether-complete-initialization/work/W-RECALL-G2/root-isolated-readers-v2.json'
root_read=read(root_read_path);assert root_read['status']=='passed' and len(root_read['checks'])==11 and all(root_read['checks'].values())
assert root_read['preserved_file_count']==149 and not root_read['changed_paths']
root_closure={}
for call in root_read['actual_owner_calls']:root_closure.update(call['verified_files'])
root_context=[check(p,h) for p,h in root_closure.items()]
current_manifest=read('.agents/skills/ontology/assets/project-app/owner-compatibility.json')
owner_pins=[]
for owner in ['memory','task','roles']:
 for p,h in current_manifest['owners'][owner]['files'].items():owner_pins.append({'owner':owner,**check(p,h)})
assert all(r['matches'] for r in owner_pins)
runtime=read('tools/runtime/runtime-inputs.json');runtime_pins=[check(r['path'],r['sha256']) for r in runtime['inputs']];assert all(r['matches'] for r in runtime_pins)
final_result=read('Verification/aether-complete-initialization/work/W-RECALL-FINAL-G2/result.json')
unchanged=[check(r['path'],r['sha256']) for r in final_result['unchanged_guides']]
unchanged+=[check(r['path'],r['after_sha256']) for r in final_result['changed_files'] if r['path']!='docs/sys4ai-runtime.md'];assert all(r['matches'] for r in unchanged)
# Record exact note applicability supplied by the manager, not a new lifecycle decision.
applicability=read('Verification/aether-complete-initialization/manager/g3/memory-applicability-after-owner-repair.json')
applicability_summary=[{'record_id':r['record_id'],'record':r['record'],**{k:r['evidence'][k] for k in ['historical_support','current_applicability','verified_current','diagnostics']}} for r in applicability['records']]
links=[]
for p in ['docs/sys4ai-runtime.md']+[r['path'] for r in unchanged]:
 for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',(ROOT/p).read_text()):
  if '://' in target or target.startswith('#'):continue
  resolved=(ROOT/p).parent/target.split('#',1)[0];links.append({'source':p,'target':target,'exists':resolved.exists()})
assert all(r['exists'] for r in links)
change=read('Verification/aether-complete-initialization/work/W-ADOPT-RECALL-G3/documentation-change.json')
base=(WORK/'runtime-guide-before.md').read_text();live=(ROOT/'docs/sys4ai-runtime.md').read_text()
assert live.replace(change['new_sentence'],change['old_sentence'])==base
assert digest('docs/sys4ai-runtime.md')==change['after_sha256']
old_task_path='Tasks/Task-qualify-aether-flow-initialization-2026-10-02--B64A749D/task.json'
# Locate only the exact old Task ID; path spelling is read from the current filesystem.
old_task=[]
for p in (ROOT/'Tasks').glob('*/task.json'):
 t=json.loads(p.read_text())
 if t['task_id']=='TASK-20261002-B64A749D':old_task.append({'source':ref(p.relative_to(ROOT).as_posix()),'status':t['status'],'revision':t['revision'],'stage':t['orchestration'].get('stage')})
assert len(old_task)==1 and old_task[0]['status']=='completed' and old_task[0]['revision']==309
plan_path='Implementation_Plans/Plan_aether-flow-initialization-minimal-testing_2026-10-02_D5C7F0CB/plan.json';plan=read(plan_path)
prior_plan={'source':ref(plan_path),'status':plan['status'],'revision':plan['revision']};assert plan['status']=='completed' and plan['revision']==103
parent_obs_path='Verification/aether-complete-initialization/manager/g2/prior-parent-task-observation.json';parent_obs=read(parent_obs_path)
static={'observed_at':observed,'status':'passed','current_owner_manifest':ref('.agents/skills/ontology/assets/project-app/owner-compatibility.json'),'owner_pins':owner_pins,'runtime_pins':runtime_pins,'unchanged_guides':unchanged,'relative_links':links,'single_sentence_change':change,'prior_child':old_task[0],'prior_plan':prior_plan,'parent_observation':ref(parent_obs_path),'boundary':'Static inspection only. The parent Task observation is retained manager evidence; no outside-root read. No setup/test/runtime command repeated and no environment or canonical-owner mutations.'}
save('static-checks.json',static)
adoption={'schema_version':1,'observed_at':observed,'assignment':'W-ADOPT-RECALL-G3','native_id':'/root/aether_complete_manager_g3/adopt_recall','generation':3,'original_producers':origin,'retained_current_hash_checks':retained,'prior_actual_reader':{'source':ref(root_read_path),'passed_checks':root_read['checks'],'preserved_file_count':149,'actual_calls':len(root_read['actual_owner_calls']),'old_execution_closure':root_context,'limits':root_read['limitations'],'current_limit':'The original 11 checks used the original owner closure/configuration. Changed capture and Task-owner source bytes, current memory applicability and refreshed products require manager final isolated-reader observation; old execution is not relabeled.'},'manager_applicability_source':ref('Verification/aether-complete-initialization/manager/g3/memory-applicability-after-owner-repair.json'),'manager_applicability_summary':applicability_summary,'direct_source_inspection':['Saved-note selection occurs before corpus scoring/truncation and persists through note reopening; current active state, project and hash are rechecked.','The retained beyond-fifteen test creates sixteen stronger document hits, observes a 15-document mixed page, then discovers and fully opens the saved note.','The isolated owner runner retains -I -S -B, verified full closure, explicit denial of writes/network/subprocess, bounded output and timeout.','PDF cached text requires exact source, project, producer, extractor and current-config completed reindex receipt. Missing/tampered/stale products fail unavailable; reader does no repair.','The launcher prefers child .venv Python3.12; explicit setup creates a missing local environment with hash-pinned requirements and rejects invalid child boundaries.','Current runtime guide source differs only in the explicitly requested applicability sentence; all other adopted guides remain exact.'],'static_checks':ref('Verification/aether-complete-initialization/work/W-ADOPT-RECALL-G3/static-checks.json'),'test_repetition':'None. Exact unchanged 18 focused checks remain attributed to W-RECALL; 11 actual-root checks remain attributed to W-RECALL-G2 at their recorded context.','scope_boundary':'No code/configuration/runtime/Task/science/knowledge writes. Canonical manager owns final current runtime observation, source rebinds, products and whole-Task acceptance.'}
save('adoption-inspection.json',adoption)
print(json.dumps({'retained_checked':len(retained),'retained_exact':sum(r['matches'] for r in retained),'owner_pins':len(owner_pins),'runtime_pins':len(runtime_pins),'links':len(links),'original_reader_closure_changes':[r for r in root_context if not r['matches']],'frozen_guide':change['after_sha256']},indent=2))
