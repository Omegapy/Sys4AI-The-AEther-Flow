"""Exact final engineering inspection; no validator/native/test replay."""
from team import *
import ast
W=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE/paired-reader-install-r13'
refs={}
def check(r):
    p=ROOT/r['path'];assert p.is_file() and not p.is_symlink()
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],r
    refs[(r['path'],r['sha256'])]=p.stat().st_size
def scan(x):
    if isinstance(x,dict):
        if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):check(x)
        for v in x.values():scan(v)
    elif isinstance(x,list):
        for v in x:scan(v)
def load(p):
    r=ref(p);check(r);return json.loads((ROOT/r['path']).read_bytes())
def keep(name,x):
    p=BASE/name
    with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
    return ref(p)
s=state();assert s['revision']==1446 and s['status']=='open'
o=s['orchestration'];a=o['assignments']['G5-NATIVE'];assert a['round']==13 and a['state']=='active'
r=load(W/'result.json');leaf=load(W/'result-leaf.json');t=load(W/'final-terminal.json');app=load(W/'retained-applicability.json');pres=load(W/'preservation.json');m=load(W/'operation01.json')
for x in [r,leaf,t,app,pres,m]:scan(x)
assert r['status']=='installed_engineering_handoff_complete' and r['baseline']==baseline_ref('NATIVE-TRUST')
assert r['task_revision']==1446 and r['round']==13 and r['native_id']==a['native_id']
assert [x['text'] for x in r['criteria']]==o['subtasks']['NATIVE-TRUST']['baseline']['criteria']
assert r['installed_files_changed']==['tools/physics/formal_check.py'] and r['installed']==ref('tools/physics/formal_check.py')
assert not r['scientific_acceptance'] and not r['full_plan_complete']
assert all(r[k]==0 for k in ['heavy_pair_repeats','native_production_calls','profiles_changed','rollback_calls'])
assert r['limits']==m['limits'] and r['raw_line_bytes']==8388608 and r['pdf_bound_separate']==134217728
assert pres['status']=='passed' and pres['protected_inputs']==m['protected_inputs'] and pres['code_inputs']==m['code_inputs']
assert pres['protected_count']==164 and pres['profile_count']==23 and pres['profile_set_unchanged']
assert pres['temporary_install_file_consumed'] and pres['test_fixture_directory_empty'] and not pres['rollback_executed']
assert pres['task_before']==pres['task_after']==ref(TASKDIR/'task.json')
assert not (W/'install01/replacement.tmp').exists() and not any((W/'tests01/fixtures').iterdir())
assert sorted(p.name for p in (ROOT/'control_records/physics/native-profiles').glob('*.json'))==m['profile_names']
tests=load(ROOT/r['tests']['path']);scan(tests)
assert tests['counts']=={'tests':14,'failures':0,'errors':0,'skipped':0} and tests['status']=='passed'
assert tests['stale_environment_refusal']=='changed_reference:tools/physics/formal_check.py'
assert tests['semantic_outcomes']==load(ROOT/tests['retained_result']['path'])['semantic_outcomes']['candidate']
assert tests['installed_module']==r['installed'] and tests['fixtures_cleaned']
for key in ['install_observation','tests_observation']:
    obs=load(ROOT/r[key]['path']);scan(obs)
    assert obs['status']=='passed' and obs['exit_code']==0 and obs['terminal_reaped'] and obs['descendants_terminal']
    assert not obs['postcheck_errors'] and not obs['remaining_processes'] and not obs['descendant_inventory_unknown']
    assert obs['launch']['operation']==r['operation'] and obs['launch']['release']==r['release']
for key in ['install_terminal','test_terminal']:
    x=r[key];actual=load(ROOT/x['tool_returns']['path']);assert actual['results'][-1]['exit_code']==x['exit_code']==0 and actual['results'][-1]['chunk_id']==x['terminal_chunk']
assert t['actual_writer']['exit_code']==0 and t['actual_writer']['terminal_chunk']=='7ccbe4'
actual=load(ROOT/t['tool_returns']['path']);assert actual['results'][-1]['exit_code']==0 and actual['results'][-1]['chunk_id']=='7ccbe4'
assert t['known_pid_observation']['returncode']==1 and not t['known_pid_observation']['stdout'] and not t['unread_peer'] and t['pending']['remaining']==0
oldtext=(ROOT/r['preimage']['path']).read_text();newtext=(ROOT/r['installed']['path']).read_text()
old={n.name:n for n in ast.parse(oldtext).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
new={n.name:n for n in ast.parse(newtext).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
assert set(new)-set(old)=={'_RowMap'} and {n for n in old if ast.dump(old[n],include_attributes=False)!=ast.dump(new[n],include_attributes=False)}==set(app['changed_functions'])=={'_raw_export','_compare_environment','_validate_record'}
for n,h in app['unchanged_exact_function_source_hashes'].items():
    before=ast.get_source_segment(oldtext,old[n]);after=ast.get_source_segment(newtext,new[n]);assert before==after and hashlib.sha256(after.encode()).hexdigest()==h
profile=load(ROOT/app['native_profile']['path']);boundary=load(ROOT/app['boundary_observation']['path']);imports=load(ROOT/app['import_observation']['path'])
assert profile['runner']==app['runner'] and profile['source_records']==app['source_records'] and profile['selection']==app['runtime_selection']
assert boundary['profile']==imports['profile']==app['native_profile'] and imports['exporter']==app['exporter'] and imports['rechecker']==app['rechecker']
assert app['profile_purpose']=='initial_qualification' and app['native_runs']==app['new_profiles']==0
c=load(ROOT/r['final_checkpoint']['path']);scan(c);assert c['returned']==32 and c['remaining']==0 and not c['unread_peer'] and c['pending_result']['remaining']==0
items=[]
for p in c['pages']:
    assert p['returncode']==0 and p['terminal_reaped'];d=json.loads(p['stdout']);assert d['offset']==len(items);items+=d['items']
assert len(items)==32
prior=load(W/'start-resume-checkpoint.json');prior_items=[x for p in prior['pages'] for x in json.loads(p['stdout'])['items']]
byid={x['message']['message_id']:x for x in items}
for x in prior_items:assert byid[x['message']['message_id']]['source']==x['source'] and byid[x['message']['message_id']]['message']==x['message']
for x in items:check(x['source']);assert json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
assert len(c['new_messages'])==1 and c['new_messages'][0]['message']['message_id']=='G5-NATIVE.paired_reader_installed_r13'
pages=load(BASE/'native-paired-reader-install-r13-manager-final-digest.json');manager_items=[x for p in pages for x in p['items']]
assert len(manager_items)==37 and not pages[-1]['remaining']
oldpages=load(BASE/'native-four-module-r12-manager-final-digest-with-notice.json');olditems=[x for p in oldpages for x in p['items']]
mapping={x['message']['message_id']:x for x in manager_items}
for x in olditems:assert mapping[x['message']['message_id']]['source']==x['source'] and mapping[x['message']['message_id']]['message']==x['message']
assert len(olditems)==34 and {x['message']['message_id'] for x in manager_items}-{x['message']['message_id'] for x in olditems}=={'G5-NATIVE.paired_reader_scope_boundary01','G5-NATIVE.paired_reader_complete_pair01','G5-NATIVE.paired_reader_installed_r13'}
for x in manager_items:check(x['source']);assert json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
final='''Installed the exact reviewed compact reader in [formal_check.py](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/tools/physics/formal_check.py).

All **14 installed tests passed**. Other protected sources and all 23 profiles remain unchanged. All helpers stopped.

[Engineering result](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE/paired-reader-install-r13/result.json)

Target, independent-review and public-acceptance renewals remain with their original owners; the full migration is not complete.'''
native=keep('native-paired-reader-install-r13-final-native-observation.json',{'actual_native_completed':True,'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':{'completed':final}}]}},'actual_final_writer':t['actual_writer'],'receipt_writer':{'pid':1909,'terminal_chunk':'70513e','exit_code':0,'provenance':'Actual same-owner terminal message, then actual native completion independently observed.'},'remaining_handles':[],'writes_stopped':True,'terminal':ref(W/'final-terminal.json')})
snap=BASE/'native-paired-reader-install-r13-final-task-r1446.json'
with snap.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
inspection=keep('native-paired-reader-install-r13-final-manager-inspection.json',{'status':'passed_current_installed_engineering_scope','task_revision':1446,'task_snapshot':ref(snap),'result':ref(W/'result.json'),'leaf':ref(W/'result-leaf.json'),'native_stop':native,'preservation':ref(W/'preservation.json'),'applicability':ref(W/'retained-applicability.json'),'worker_checkpoint':ref(W/'final-checkpoint.json'),'manager_digest':ref(BASE/'native-paired-reader-install-r13-manager-final-digest.json'),'installed':r['installed'],'criteria':r['criteria'],'all_six_original_engineering_criteria_supported':True,'current_scientific_acceptance':False,'manager_material_disposition_pending':True,'references':[{'path':p,'sha256':h,'bytes':n} for (p,h),n in sorted(refs.items())],'reference_count':len(refs),'reference_bytes':sum(refs.values()),'source_review':'Complete result/applicability/terminal2d2c16, final writer source9c035d, actual install5d0595 and installed tests/log52967d; prior source/packet inspections retained. Independent AST/exact source applicability, preserved references and actual terminal/data checks only; no validator/native/test replay.','checkpoint_scope':'Worker32 versions:31 exact retained plus new installed notice, fully read03de80. Manager37 versions:34 exact prior payload/source values plus three fully inspected paired-reader notices. Current owner dispositions/snapshot follow before canonical verification.','limitations':r['pending_original_owner_gates']})
assert ref(TASKDIR/'task.json')['sha256']==ref(snap)['sha256']
print(json.dumps({'inspection':inspection,'native_stop':native,'reference_count':len(refs),'bytes':sum(refs.values())}),flush=True)
