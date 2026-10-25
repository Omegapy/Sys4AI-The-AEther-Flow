"""Inspect actual stopped R12 evidence without repeating native or pure validators."""
from team import *
import difflib

def keep(name,value):
    path=BASE/name
    with path.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(path)

W=BASE.parent/'work/G5-NATIVE/round12'
def read(name):return json.loads((W/name).read_bytes())
s=state();o=s['orchestration'];st=o['subtasks']['NATIVE-TRUST']
assert s['revision']==1238 and o['writer']=='/root/migration_manager_g5' and st['round']==12
r=read('result.json');t=read('final-outer-terminal.json');p=read('preservation.json');cl=read('current-trusted-closure.json');reader=read('current-reader-result.json');leaf=read('result-leaf.json');ops=read('operation-terminals.json')
assert ref(W/'result.json')['sha256']=='cfb89258c2a589da5c9579d8e09220b061253de655cd9035ca3275ec7e7b0f3c'
assert ref(W/'result-leaf.json')['sha256']=='ef90c3c597273e022a2fb168a4381406c6351626dac652f7500f2759428a51af'
assert ref(W/'final-outer-terminal.json')['sha256']=='2d463185854ea69a5e7f9d7e2f861006ffbeff3c85b09a62c269ce2305d69e28'
assert r['baseline']['sha256']==st['digest'] and [x['criterion'] for x in r['six_criteria']]==st['baseline']['criteria']
assert not r['scientific_acceptance_claim'] and not r['whole_plan_complete'] and not r['sealed_scientific_content_access'] and not r['failed_checks']
assert r['representative_complete_export']['status']=='pending_original_consumer' and not r['representative_complete_export']['small_qualification_substitute']
assert p['status']=='passed' and len(p['checked'])==p['checked_count']==97 and p['old_profiles_preserved']==22 and p['new_profiles']==1
assert sorted(str(x.relative_to(ROOT)) for x in (ROOT/'control_records/physics/native-profiles').glob('*.json'))==p['actual_profile_set']
assert (W/'current-admission-task1238.json').read_bytes()==(TASKDIR/'task.json').read_bytes()
assert read('final-public-admission.json')['actual_public_task_record_revision']==1238
manifest=read('runner-staged-manifest.json')
before=(ROOT/manifest['preimage']['path']).read_bytes();after=(ROOT/manifest['candidate']['path']).read_bytes()
# The exact old hash is read from the immutable selected preimage, not guessed.
import ast
old_selection=next(ast.literal_eval(n.value) for n in ast.parse(before).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='NATIVE_SELECTION' for t in n.targets))
expected=before.replace(old_selection['path'].encode(),b'control_records/physics/runtime-selection-four-module-r7.json').replace(old_selection['sha256'].encode(),b'b0cfa830185c29ed8dc1d610b144b0793acde29faea17a556075d7966e5e4bd3')
assert expected==after==(ROOT/manifest['target']).read_bytes()
assert r['installed_runner']==ref(manifest['target'])
profile=json.loads((ROOT/r['profile']['path']).read_bytes());assert profile['purpose']=='initial_qualification' and profile['limits']==r['limits']==dict(total_seconds=300,observed_rss_bytes=4294967296,observed_processes=16,diagnostic_bytes=65536,staging_entries=4096,staging_output_bytes=2000000000)
assert r['native_default_bytes']==r['object_view_copy_bytes']==134217728
assert reader['status']=='passed' and reader['native_calls']==reader['producer_calls']==0 and reader['old_profile_rejection']=='native_runtime_selection' and reader['qualification_only_proof_rejection']=='formal_probe_export_not_proof'
assert cl['status']=='passed' and len(cl['closure'])==cl['distinct_refs']==189 and cl['operative_shards']==90
assert cl['unchanged_limits']==dict(depth=32,distinct_refs=10000,parsed_json_bytes=8388608)
assert cl['native_calls']==cl['producer_calls']==0
tests=json.loads((ROOT/r['retained_unit_evidence']['reference']['path']).read_bytes());assert tests['tests_run']==18 and tests['errors']==tests['failures']==tests['skipped']==tests['native_calls']==0
assert r['retained_unit_evidence']['status']=='historical_R11_18_tests_not_rerun_or_relabeled_current'
refs={}
def collect(v):
    if isinstance(v,dict):
        if set(v)=={'path','sha256'}:refs[(v['path'],v['sha256'])]=v
        else:
            for x in v.values():collect(x)
    elif isinstance(v,list):
        for x in v:collect(x)
for v in [r,t,p,cl,reader,leaf,ops,manifest,tests,profile,read('boundary-qualification.json'),read('import-qualification.json'),read('operation-preparation.json')]:collect(v)
expected={'lean_boundary':('passed',0),'lake_boundary':('passed',0),'lean_cancel':('cancelled',-9),'lake_cancel':('cancelled',-9),'typst_read':('tool_failure',1),'typst_offline_attempt':('tool_failure',1),'typst_cancel':('cancelled',-9),'typst_version':('passed',0)}
native=[]
for name,x in read('boundary-qualification.json')['checks'].items():
    row=json.loads((ROOT/x['path']).read_bytes());assert (row['status'],row['exit_code'])==expected[name]
    assert row['terminal_reaped'] and row['descendants_terminal'] and not row['descendant_inventory_unknown'] and not row['remaining_processes'] and not row['errors']
    assert row['profile']==r['profile'] and row['limits']=='Seatbelt file/network/exec and inherited fork rules; per-file RLIMIT_FSIZE; sampled aggregate RSS/process/output bounds, no aggregate kernel quota.' and hashlib.sha256(row['policy'].encode()).hexdigest()==row['policy_sha256'];collect(row['inputs'])
    native.append(dict(operation=name,reference=x,status=row['status'],exit_code=row['exit_code'],terminal_reaped=True,descendants_terminal=True))
for name,x in reader['phases'].items():
    row=json.loads((ROOT/x['observation']['path']).read_bytes());ex=json.loads((ROOT/x['execution']['path']).read_bytes())
    assert row['status']=='passed' and row['exit_code']==0 and row['terminal_reaped'] and row['descendants_terminal'] and not row['descendant_inventory_unknown'] and not row['remaining_processes'] and not row['errors']
    assert row['limits']=='Seatbelt file/network/exec and inherited fork rules; per-file RLIMIT_FSIZE; sampled aggregate RSS/process/output bounds, no aggregate kernel quota.' and ex['profile']==r['profile'] and ex['qualification'] is None;collect(ex)
    native.append(dict(operation=name,reference=x['observation'],status=row['status'],exit_code=0,terminal_reaped=True,descendants_terminal=True))
assert len(native)==12
terminals={}
for filename,chunk in [('stage-tool-results.json','992f66'),('adoption-tool-results.json','d30d3a'),('qualification-tool-results.json','6663cd'),('pure-reader-tool-results.json','d792bd'),('closure-tool-results.json','5254e4'),('finish-tool-results.json','a6011e')]:
    last=read(filename)['results'][-1];assert last['exit_code']==0 and 'session_id' not in last and last['chunk_id']==chunk
    terminals[filename]=last
assert t['actual_final_writer']['session_id']==62623 and t['actual_final_writer']['exit_code']==0 and t['actual_final_writer']['terminal_chunk']=='a6011e'
def items(d):return [x for page in d['pages'] for x in json.loads(page['stdout'])['items']]
final=read('final-checkpoint.json');start=read('start-resume-checkpoint.json')
assert [x['message'] for x in items(final)]==[x['message'] for x in items(start)] and [x['source'] for x in items(final)]==[x['source'] for x in items(start)] and len(items(final))==29 and final['remaining']==0 and not final['unread_peer']
for row in final['pages']:assert row['returncode']==0 and row['terminal_reaped'] and not row['stderr']
for x in items(final):collect(x['source'])
pending=read('final-pending-execution.json');assert pending['returncode']==0 and pending['terminal_reaped'] and not pending['stderr'] and not json.loads(pending['stdout'])['requests']
size=0
historical_bindings=[]
for (path,digest),x in refs.items():
    if path=='tools/physics/run_confined.py' and digest==manifest['preimage']['sha256']:
        assert x in tests['source_refs'] and digest=='e720f6208c94694c849551772ace5b7cfdf476b65e247a3ae82c007e64d063fe'
        raw=(ROOT/manifest['preimage']['path']).read_bytes()
        historical_bindings.append(dict(historical_reference=x,preserved_exact_bytes=manifest['preimage'],source_report=r['retained_unit_evidence']['reference'],disposition='Historical R11 test source; current R12 live runner checked separately.'))
    else:raw=(ROOT/path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest,path;size+=len(raw)
assert len(historical_bindings)==1
pids=set(int(x) for x in t['known_pid_observation']['argv'][2].split(','))|set(int(x) for x in ops['known_numeric_pid_observation']['argv'][2].split(','))|{97489}
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,sorted(pids))),'-o','pid=,ppid=,stat=,command='],capture_output=True,text=True);assert ps.returncode==1 and not ps.stdout.strip() and not ps.stderr
terminal=keep('native-four-module-r12-final-native-observation.json',dict(actual_native_completed=True,receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/native_trust','agent_status':'completed'}]}},attribution='Manager directly observed same native completed after its actual final. Receipt writer fc05fa exit0/PID97489 separately reported by originating owner, not inferred from the file or PID absence.',final_writer=t['actual_final_writer'],receipt_writer=dict(pid=97489,actual_chunk='fc05fa',exit_code=0),result=ref(W/'result.json'),final_receipt=ref(W/'final-outer-terminal.json'),known_pid_absence=dict(argv=ps.args,returncode=ps.returncode,stdout=ps.stdout,stderr=ps.stderr)))
inspection=keep('native-four-module-r12-final-manager-inspection.json',dict(status='passed_six_original_engineering_criteria',task_revision=1238,round=12,baseline=st['digest'],result=ref(W/'result.json'),leaf=ref(W/'result-leaf.json'),terminal=terminal,criteria=r['six_criteria'],installed_sources=[r['installed_runner']],profile=r['profile'],boundary=r['boundary_qualification'],import_qualification=r['import_qualification'],current_reader=r['current_reader'],trusted_closure=r['trusted_closure'],preservation=r['protection'],exact_reference_checks=len(refs),bytes_hashed=size,mismatches=[],historical_bindings=historical_bindings,inspection_failure_preserved=ref(BASE/'native-four-module-r12-inspection-failure01.json'),preserved_refs=97,preserved_profiles=22,new_profiles=1,native_rows=native,actual_terminals=terminals,final_visible_messages=29,final_pending=0,source_inspection=ref(BASE/'native-four-module-r12-staged-source-inspection.json'),reads=['cde123 complete current result','65ae41 complete current reader, guide and terminal','00deba complete bounded preservation/closure metadata, operation terminals, final admission, leaf and source manifest','14e10b94 preserved exact source/qualification recipe inspection','a76cc7 complete current qualification records'],scope='Complete exact returned engineering packet, actual current qualified operations/pure outcomes and finite identity/preservation checks. No native or pure-validator rerun and no private scientific payload read.',limits='Installed2b and engineering qualification verified; representative formerly blocked COMPLETE export remains pending for original admitted consumer. Four runtime objects are installed/compatible under verified R8; genuinely affected downstream PDF/target/scientific owners remain. No whole-plan/scientific completion; all33/34/ninepapers retained.'))
assert state()['revision']==1238
print(json.dumps(dict(inspection=inspection,terminal=terminal,references=len(refs),bytes=size,known_pids_absent=len(pids))),flush=True)
