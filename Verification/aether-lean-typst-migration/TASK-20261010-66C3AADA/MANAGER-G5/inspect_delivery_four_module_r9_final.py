"""Inspect actual immutable delivery return without producer or native replay."""
from team import *
import ast
s=state();assert s['revision']==1254
w=BASE.parent/'work/G5-NATIVE-DELIVERY/round9'
def read(p):return json.loads(p.read_bytes())
r=read(w/'result.json');p=read(w/'preservation.json');leaf=read(w/'result-leaf.json');terminal=read(w/'final-outer-terminal.json')
assert ref(w/'result.json')['sha256']=='87ae0ef4d7c6ebaf51be737a213237e748b0bcdb455926859a1c1ec90c283638'
assert ref(w/'result-leaf.json')['sha256']=='488778a19568a8a30f9e4082ea6060bfcf04ac04ea7ebc3e35677961dbaaf944'
assert ref(w/'final-outer-terminal.json')['sha256']=='e1953a5d562e4232c4d38bd241405e0d95c2e9574cbbe4b1be0d0e89ba935e43'
st=s['orchestration']['subtasks']['NATIVE-DELIVERY'];a=s['orchestration']['assignments']['G5-NATIVE-DELIVERY']
assert r['round']==st['round']==9 and r['native_id']==a['native_id'] and r['owner']['baseline']==st['digest']
assert [x['criterion'] for x in r['four_criteria']]==st['baseline']['criteria']
assert r['actual_native_calls']==4 and r['pure_native_calls']==r['lifecycle_tests_repeated']==r['native_boundary_import_campaigns_repeated']==0
assert not r['native_qualification_failures'] and r['full_plan_scope']=={'foundations_functions':6,'papers':9,'requirements':33,'work_units':34}
assert leaf['result']==terminal['result']==ref(w/'result.json') and terminal['leaf']==ref(w/'result-leaf.json')
assert terminal['actual_result_writer']=={'chunk':'6ba827','exit_code':0,'pid':2485}
assert terminal['receipt_writer_pid']==2504 and terminal['known_live_exec_handles']==[] and terminal['remaining_native_processes']==[] and terminal['unknown_descendants'] is False
assert r['terminal']['known_exec_handles']==[] and r['terminal']['remaining_native_processes']==[] and r['terminal']['unknown_descendants'] is False
assert (TASKDIR/'task.json').read_bytes()==(ROOT/r['owner']['admission']['path']).read_bytes()
adm=read(w/'final-current-admission.json');assert adm['status']=='passed' and adm['current_revision']==1254 and adm['current_task']==ref(TASKDIR/'task.json')
page=read(BASE/'delivery-four-module-r9-native-page-inspection.json')
assert page['status']=='passed' and page['pages']==r['pages'] and page['pdf']==r['pdf'] and page['inspection']==r['inspection']
assert page['source_delta']==r['source_delta']
assert ref('tools/physics/native_pdf.py')['sha256']==r['source_delta']['postimage_sha256']
assert len(p['old_profile_files'])==p['old_profile_count']==83 and len(p['new_profile_files'])==p['new_profile_count']==21
assert p['new_profile_files']==r['new_profile_files']
assert p['old_profile_files']==read(BASE/'delivery-four-module-r9-preserved-profiles.json')['files']
assert {str(x.relative_to(ROOT)) for x in (ROOT/'control_records/physics/native-delivery-profiles').rglob('*') if x.is_file()}=={x['path'] for x in p['old_profile_files']+p['new_profile_files']}
for pair in p['source_comparisons']:
    def bodies(path):
        tree=ast.parse((ROOT/path).read_bytes());return {x.name:ast.dump(x,include_attributes=False) for x in tree.body if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))}
    assert bodies(pair['preimage']['path'])==bodies(pair['current']['path'])
refs={}
def collect(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
        for x in v.values():collect(x)
    elif isinstance(v,list):
        for x in v:collect(x)
for obj in (r,p,leaf,terminal,adm,page):collect(obj)
for name in ('result.json','result-leaf.json','guide.md','preservation.json','final-outer-terminal.json','operation-terminals.json','final-current-admission.json','qualification-result.json','qualification.json','current-reader-result.json','visual-observation.json','final-handoff-checkpoint.json','final-checkpoint-read.json'):
    collect(ref(w/name))
ops=read(w/'operation-terminals.json')
for name,session,chunk in [('adapter_adoption',15655,'68c347'),('qualifier',4469,'81ca66'),('pure_reader',13517,'931211')]:
    x=ops[name];assert x['exit_code']==0 and x['session_id']==session and x['terminal_chunk']==chunk
assert not ops['current_failed_qualification_cases'];collect(ops)
current=read(w/'current-reader-result.json');assert current['status']=='passed' and current['native_calls']==0 and current['native_entry_attempts']==[]
assert current['negative_checks']=={'old_profile':'pdf_profile_source_changed','own_consumer':'pdf_consumer_qualification_overlap'}
assert current['checks']==r['native_observations']
for name,rr in r['native_checks'].items():
    x=read(ROOT/rr['path']);assert x['status']=={'cancel':'cancelled','timeout':'timeout'}.get(name,'passed')
    assert x['terminal_reaped'] and x['descendants_terminal'] and not x['descendant_inventory_unknown'] and not x['remaining_processes'] and not x['errors']
    assert x['limits']==r['limits']['pdf'] and x['profile']==r['profile'] and x['qualification'] is None
    assert hashlib.sha256(x['policy'].encode()).hexdigest()==x['policy_sha256'];collect(x)
assert r['limits']['selected_native_output_bytes']==2000000000 and r['limits']['pdf']['staging_output_bytes']==134217728
assert len(terminal['joined_helpers'])==12
for h in terminal['joined_helpers']:
    e=read(ROOT/h['reference']['path']);assert e['exit_code']==h['exit_code']==0 and e['joined']==h['joined'] is True and e['pid']==h['pid']
    collect(e);assert (ROOT/e['stderr']['path']).read_bytes()==b''
checkpoint=read(w/'final-handoff-checkpoint.json');cr=read(w/'final-checkpoint-read.json');collect(checkpoint);collect(cr)
assert checkpoint['remaining']==0 and checkpoint['returned_count']==checkpoint['visible_count']==8 and checkpoint['pending']['remaining']==0 and checkpoint['pending']['requests']==[]
assert cr['actual_outer_terminal']=={'exit_code':0,'initial_chunk':'9802e3','session_id':3211,'terminal_chunk':'288e7b'}
assert cr['retained_complete_body_matches']==7 and cr['incoming_new']==0 and cr['pending']==0
pages=[read(ROOT/x['path']) for x in checkpoint['pages']]
assert sum(x['returned'] for x in pages)==8 and pages[-1]['remaining']==0 and all(x['checkpoint']==r['collaboration']['digest'] for x in pages)
for pagevalue in pages:
    for x in pagevalue['items']:
        assert read(ROOT/x['source']['path'])['payload']==x['message'];collect(x['source'])
for rr in refs.values():assert ref(rr['path'])==rr,rr
native={'native_id':a['native_id'],'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':'completed'}]}},'observed_by':'/root/migration_manager_g5','observation':'Direct narrow collaboration.list_agents after actual addressed owner final reports same native completed. Initial earlier roster was running and is not used as completion. No private Foundations roster or body inspected.','actual_writer_return_attribution':{'pid':2485,'chunk_id':'6ba827','exit_code':0,'source':'Actual addressed owner message, exact later terminal record, and completed native final'},'actual_receipt_writer_return_attribution':{'pid':2504,'chunk_id':'96f32b','exit_code':0,'source':'Actual addressed owner message before completed native final'},'terminal_record':ref(w/'final-outer-terminal.json'),'result':ref(w/'result.json'),'known_handles':[]}
np=BASE/'delivery-four-module-r9-final-native-observation.json'
with np.open('x') as f:json.dump(native,f,indent=2);f.write('\n')
v={'status':'passed','task_revision':1254,'baseline':st['digest'],'round':9,'result':ref(w/'result.json'),'leaf':ref(w/'result-leaf.json'),'native_observation':ref(np),'criteria':r['four_criteria'],'source_delta':r['source_delta'],'old_profile_files_preserved':83,'new_profile_files':21,'reference_count':len(refs),'reference_bytes':sum((ROOT/x['path']).stat().st_size for x in refs.values()),'references':list(refs.values()),'mismatches':[],'page_native_inspection':ref(BASE/'delivery-four-module-r9-native-page-inspection.json'),'inspection':'Complete all non-inventory result fields, four criteria, guide, final terminal/12 helper records, actual native records/policies, current readers and exact source comparisons reviewed. Full result display bf981b was truncated; complete non-inventory fields recovered6fe41c. All reference inventories machine rehashed; no independent prose read of every transitive historical record claimed. Read-only probe e74963 assumed an absent file-inventory.json after reading the three actual final files; actual result.files is the authoritative89-reference inventory, no worker replay.','limits':r['limitations'],'remaining':r['remaining_owners'],'plan_gate':'Original011 remains active until the distinct current consumer exercises the new combined runtime.'}
out=BASE/'delivery-four-module-r9-final-manager-inspection.json'
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(out),'native_observation':ref(np),'references':len(refs),'bytes':v['reference_bytes']}),flush=True)
