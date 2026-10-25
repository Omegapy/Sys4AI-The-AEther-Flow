"""Inspect actual stopped R11 evidence without repeating native or pure validators."""
from team import *
import difflib

def keep(name,value):
    path=BASE/name
    with path.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(path)

W=BASE.parent/'work/G5-NATIVE/round11'
def read(name):return json.loads((W/name).read_bytes())
s=state();o=s['orchestration'];st=o['subtasks']['NATIVE-TRUST']
assert s['revision']==1210 and o['writer']=='/root/migration_manager_g5' and st['round']==11
r=read('result.json');t=read('final-outer-terminal.json');p=read('preservation.json');cl=read('current-trusted-closure.json');reader=read('current-reader-result.json');leaf=read('result-leaf.json');ops=read('operation-terminals.json')
assert ref(W/'result.json')['sha256']=='8873f79fe1d10c4aad85a8f4da543163e102c4433de743d077d08cc3f86a034a'
assert ref(W/'result-leaf.json')['sha256']=='5a7827b231c250e71ff7144fa4134bff6910a5d9ab29d09262a81175d704111b'
assert ref(W/'final-outer-terminal.json')['sha256']=='6d83d82c20f2a70b1decdf91e0130bf42184b20c89b2415cfaf6a34b429e4e1c'
assert r['baseline']['sha256']==st['digest'] and [x['criterion'] for x in r['six_criteria']]==st['baseline']['criteria']
assert not r['scientific_acceptance_claim'] and not r['whole_plan_complete'] and not r['sealed_scientific_content_access'] and not r['failed_checks']
assert r['representative_complete_export']['status']=='pending_original_consumer' and not r['representative_complete_export']['small_probe_is_substitute']
assert p['status']=='passed' and len(p['checked'])==p['checked_count']==83 and p['old_profiles_preserved']==21 and p['new_profiles']==1
assert sorted(str(x.relative_to(ROOT)) for x in (ROOT/'control_records/physics/native-profiles').glob('*.json'))==p['actual_profile_set']
assert (W/'current-admission-task1210.json').read_bytes()==(TASKDIR/'task.json').read_bytes()
assert read('final-public-admission.json')['actual_public_task_record_revision']==1210
manifest=read('staged-manifest.json')
for row in manifest['rows']:
    before=(ROOT/row['preimage']['path']).read_bytes();after=(ROOT/row['candidate']['path']).read_bytes()
    assert (ROOT/row['target']).read_bytes()==after
    diff=''.join(difflib.unified_diff(before.decode().splitlines(True),after.decode().splitlines(True),fromfile=row['target']+' (preimage)',tofile=row['target']+' (candidate)'))
    assert diff==(ROOT/row['diff']['path']).read_text()
assert r['installed_sources']==[ref(x['target']) for x in manifest['rows']]
profile=json.loads((ROOT/r['profile']['path']).read_bytes());assert profile['purpose']=='initial_qualification' and profile['limits']==r['limits']==dict(total_seconds=300,observed_rss_bytes=4294967296,observed_processes=16,diagnostic_bytes=65536,staging_entries=4096,staging_output_bytes=2000000000)
assert r['native_default_bytes']==r['object_view_copy_bytes']==134217728
assert reader['status']=='passed' and reader['native_calls']==reader['producer_calls']==0 and reader['old_profile_rejection']=='native_owner_changed' and reader['qualification_only_proof_rejection']=='formal_probe_export_not_proof'
assert cl['status']=='passed' and len(cl['closure'])==cl['distinct_refs']==179 and cl['operative_shards']==84
assert cl['unchanged_limits']==dict(depth=32,distinct_refs=10000,parsed_json_bytes=8388608)
assert cl['native_calls']==cl['producer_calls']==0
tests=read('focused-tests-result.json');assert tests['tests_run']==18 and tests['errors']==tests['failures']==tests['skipped']==tests['native_calls']==0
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
for filename,chunk in [('focused-tests-tool-results.json','41f834'),('qualification-tool-results.json','e02244'),('pure-reader-tool-results.json','ffb3c2'),('closure-tool-results.json','586a66'),('finish-tool-results.json','5f6452')]:
    last=read(filename)['results'][-1];assert last['exit_code']==0 and 'session_id' not in last and last['chunk_id']==chunk
    terminals[filename]=last
assert t['actual_final_writer']['session_id']==5707 and t['actual_final_writer']['exit_code']==0 and t['actual_final_writer']['terminal_chunk']=='5f6452'
def items(d):return [x for page in d['pages'] for x in json.loads(page['stdout'])['items']]
final=read('final-checkpoint.json');start=read('start-resume-checkpoint.json')
assert [x['message'] for x in items(final)]==[x['message'] for x in items(start)] and [x['source'] for x in items(final)]==[x['source'] for x in items(start)] and len(items(final))==29 and final['remaining']==0 and not final['unread_peer']
for row in final['pages']:assert row['returncode']==0 and row['terminal_reaped'] and not row['stderr']
for x in items(final):collect(x['source'])
pending=read('final-pending-execution.json');assert pending['returncode']==0 and pending['terminal_reaped'] and not pending['stderr'] and not json.loads(pending['stdout'])['requests']
size=0
for (path,digest),x in refs.items():
    raw=(ROOT/path).read_bytes();assert hashlib.sha256(raw).hexdigest()==digest,path;size+=len(raw)
pids=set(int(x) for x in t['known_pid_observation']['argv'][2].split(','))|set(int(x) for x in ops['known_numeric_pid_observation']['argv'][2].split(','))|{71332}
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,sorted(pids))),'-o','pid=,ppid=,stat=,command='],capture_output=True,text=True);assert ps.returncode==1 and not ps.stdout.strip() and not ps.stderr
terminal=keep('native-output-r11-final-native-observation.json',dict(actual_native_completed=True,receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/native_trust','agent_status':'completed'}]}},attribution='Manager directly observed same native completed after its actual final. Receipt writer c5efc0 exit0/PID71332 separately reported by originating owner, not inferred from the file or PID absence.',final_writer=t['actual_final_writer'],receipt_writer=dict(pid=71332,actual_chunk='c5efc0',exit_code=0),result=ref(W/'result.json'),final_receipt=ref(W/'final-outer-terminal.json'),known_pid_absence=dict(argv=ps.args,returncode=ps.returncode,stdout=ps.stdout,stderr=ps.stderr)))
inspection=keep('native-output-r11-final-manager-inspection.json',dict(status='passed_six_original_engineering_criteria',task_revision=1210,round=11,baseline=st['digest'],result=ref(W/'result.json'),leaf=ref(W/'result-leaf.json'),terminal=terminal,criteria=r['six_criteria'],installed_sources=r['installed_sources'],profile=r['profile'],boundary=r['boundary_qualification'],import_qualification=r['import_qualification'],current_reader=r['current_reader'],trusted_closure=r['trusted_closure'],preservation=r['protection'],exact_reference_checks=len(refs),bytes_hashed=size,mismatches=[],preserved_refs=83,preserved_profiles=21,new_profiles=1,native_rows=native,actual_terminals=terminals,final_visible_messages=29,final_pending=0,source_inspection=ref(BASE/'native-output-r11-staged-source-inspection.json'),reads=['d659f3 complete result','ed85c4 complete guide/terminal','be2534 complete selected preservation/closure/terminal metadata and closure source','ca3467 actual return/final admission/leaf fields'],scope='Complete exact returned engineering packet, actual current qualified operations/pure outcomes and finite identity/preservation checks. No native or pure-validator rerun and no private scientific payload read.',limits='Installed2b and engineering qualification verified; representative formerly blocked COMPLETE export remains pending for original admitted consumer. Missing four runtime objects and genuinely affected downstream owners remain. No whole-plan/scientific completion; all33/34/ninepapers retained.'))
assert state()['revision']==1210
print(json.dumps(dict(inspection=inspection,terminal=terminal,references=len(refs),bytes=size,known_pids_absent=len(pids))),flush=True)
