"""Final current engineering handoff inspection without replaying native validators."""
from team import *
def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
W=BASE.parent/'work/G5-NATIVE/round10'
def read(n):return json.loads((W/n).read_bytes())
s=state();assert s['revision']==1071 and s['orchestration']['writer']=='/root/migration_manager_g5'
r=read('result.json');t=read('final-outer-terminal.json');p=read('preservation.json');closure=read('current-trusted-closure.json');reader=read('current-reader-result.json')
assert ref(W/'result.json')['sha256']=='abf7128a1f78be806a6b8b8de4040735eec45cc3c9d53462d84b5f98474057ef'
assert ref(W/'result-leaf.json')['sha256']=='d03e653a133569439de80bffffc6d6fb56974f00e18f4894e1b9207786188b46'
assert ref(W/'final-outer-terminal.json')['sha256']=='87779bb29652f76554a3b8e1bcba791cd5474ec769bcafdbdc24f381ca6c4b5a'
st=s['orchestration']['subtasks']['NATIVE-TRUST'];assert st['round']==10 and r['baseline']['sha256']==st['digest']
assert [x['criterion'] for x in r['six_criteria']]==st['baseline']['criteria']
assert not r['scientific_acceptance_claim'] and not r['whole_plan_complete'] and not r['sealed_scientific_content_access']
assert p['status']=='passed' and len(p['checked'])==p['checked_count']==92
assert p['old_profiles_preserved']==20 and p['new_profiles']==1
assert sorted(str(x.relative_to(ROOT)) for x in (ROOT/'control_records/physics/native-profiles').glob('*.json'))==p['actual_profile_set']
assert (ROOT/p['task_capture']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
assert ref('tools/physics/run_confined.py')==r['source_postimage']
before=(ROOT/r['source_preimage']['path']).read_bytes();after=(ROOT/r['source_postimage']['path']).read_bytes()
assert after==before.replace(b'control_records/physics/runtime-selection-v2.json',b'control_records/physics/runtime-selection-dependency-v1.json').replace(b'9a42303a2cc42821de80153e10e916d94cd9bb5725cc25db3aafd4efb9fd0db2',b'f627588b9b857a3a6444ced5261f87d929ddab958d42649959dacf75218bc525')
assert reader['status']=='passed' and reader['native_calls']==reader['producer_calls']==0
assert reader['qualification_only_proof_rejection']=='formal_probe_export_not_proof' and reader['old_profile_rejection']=='native_runtime_selection'
assert closure['status']=='passed' and len(closure['closure'])==closure['distinct_refs']==179 and closure['operative_shards']==84
assert closure['unchanged_limits']==dict(depth=32,distinct_refs=10000,parsed_json_bytes=8388608)
refs={}
def collect(v):
    if isinstance(v,dict):
        if set(v)=={'path','sha256'}:refs[(v['path'],v['sha256'])]=v
        else:
            for x in v.values():collect(x)
    elif isinstance(v,list):
        for x in v:collect(x)
for v in [r,t,p,closure,reader,read('result-leaf.json'),read('import-qualification.json'),read('boundary-qualification.json'),read('operation-preparation.json')]:collect(v)
native_rows=[]
boundary=read('boundary-qualification.json')
for name,x in boundary['checks'].items():
    row=json.loads((ROOT/x['path']).read_bytes());assert row['terminal_reaped'] and row['descendants_terminal'] and not row['descendant_inventory_unknown'] and not row['remaining_processes'] and not row['errors']
    assert row['profile']==r['profile'];assert hashlib.sha256(row['policy'].encode()).hexdigest()==row['policy_sha256'];collect(row['inputs'])
    native_rows.append(dict(operation=name,reference=x,status=row['status'],exit_code=row['exit_code'],terminal_reaped=True,descendants_terminal=True))
for name,x in reader['phases'].items():
    row=json.loads((ROOT/x['observation']['path']).read_bytes());ex=json.loads((ROOT/x['execution']['path']).read_bytes())
    assert row['status']=='passed' and row['exit_code']==0 and row['terminal_reaped'] and row['descendants_terminal'] and not row['descendant_inventory_unknown'] and not row['remaining_processes'] and not row['errors']
    assert ex['profile']==r['profile'] and ex['qualification'] is None;collect(ex)
    native_rows.append(dict(operation=name,reference=x['observation'],status=row['status'],exit_code=0,terminal_reaped=True,descendants_terminal=True))
assert len(native_rows)==12
for filename,section in [('qualification-tool-results.json','qualification'),('pure-reader-tool-results.json','pure_reader')]:
    last=read(filename)['results'][-1]
    assert last['exit_code']==0 and 'session_id' not in last and last['chunk_id']==t[section]['terminal_chunk']
assert t['final_writer']['actual_exit_code']==0 and t['final_writer']['terminal_chunk']=='025bac' and t['final_writer']['session_id']==98780
final=read('final-checkpoint.json');start=read('start-resume-checkpoint.json')
def items(v):return [x for page in v['pages'] for x in json.loads(page['stdout'])['items']]
assert [x['source'] for x in items(final)]==[x['source'] for x in items(start)] and len(items(final))==29 and final['remaining']==0 and not final['unread_peer']
for row in final['pages']:
    assert row['returncode']==0 and row['terminal_reaped'] and not row['stderr']
for x in items(final):collect(x['source'])
pending=read('final-pending-execution.json');assert pending['returncode']==0 and pending['terminal_reaped'] and not pending['stderr'];assert not json.loads(pending['stdout'])['requests']
size=0
for (path,digest),x in refs.items():
    raw=(ROOT/path).read_bytes();assert hashlib.sha256(raw).hexdigest()==digest,path;size+=len(raw)
pids=[int(x) for x in t['known_final_helper_observation']['argv'][2].split(',')]+[12341]
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,pids)),'-o','pid=,command='],capture_output=True,text=True);assert ps.returncode==1 and not ps.stdout and not ps.stderr
terminal=keep('native-runtime-r10-final-native-observation.json',dict(actual_native_completed=True,receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/native_trust','agent_status':'completed'}]}},
 attribution='Manager directly observed completed native roster after same owner FINAL. Actual receipt-writer exit separately reported by same owner: eb2fa8 exit0/PID12341; not inferred from its self-written file or PID absence.',
 final_writer=t['final_writer'],receipt_writer=dict(pid=12341,actual_chunk='eb2fa8',exit_code=0),result=ref(W/'result.json'),final_receipt=ref(W/'final-outer-terminal.json'),known_pid_absence=dict(argv=ps.args,returncode=ps.returncode,stdout=ps.stdout,stderr=ps.stderr)))
inspection=keep('native-runtime-r10-final-manager-inspection.json',dict(status='passed_six_original_engineering_criteria',task_revision=1071,round=10,baseline=st['digest'],result=ref(W/'result.json'),leaf=ref(W/'result-leaf.json'),terminal=terminal,
 criteria=r['six_criteria'],profile=r['profile'],boundary=r['boundary_qualification'],import_qualification=r['import_qualification'],current_reader=r['current_reader'],trusted_closure=r['trusted_closure'],preservation=r['protection'],
 exact_reference_checks=len(refs),bytes_hashed=size,mismatches=[],preserved_refs=92,preserved_profiles=20,new_profiles=1,native_rows=native_rows,final_visible_messages=29,final_pending=0,
 historical_task_provenance=ref(W/'current-admission-task1071.json'),
 scope='Manager inspected complete result/guide/terminal, exact two-field source delta, actual 12 native observations and original pure-reader output, bounded current trust/preservation and full selected-reference identity. No native call, duplicate pure validator or full prepared-runtime inventory rerun.',
 limits='Engineering verification only. No old profile admitted current, qualification-selected export is not proof, Typst DNS outcome is offline-attempt only, sampled and host-enforced limits stay distinct. Original independent target/proof/PDF/pilot/corpus/Foundations and full33/34/ninepaper scope remain.'))
print(json.dumps(dict(inspection=inspection,terminal=terminal,references=len(refs),bytes=size,criteria=6,canonical_writes=0)),flush=True)
