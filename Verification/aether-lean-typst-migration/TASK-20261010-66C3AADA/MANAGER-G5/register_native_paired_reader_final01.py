"""Register actual stopped staged assessment; installed verification remains pending."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();assert s['revision']==1441 and s['status']=='open'
o=s['orchestration'];a=o['assignments']['G5-NATIVE']
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and a['state']=='active' and a['round']==12
ir=ref(BASE/'native-paired-reader-final01-manager-inspection.json');assert ir['sha256']=='550e54a8e8170a80fea9f42590098e2fda94c723e27c96a688d2bb55e4ba3ada'
i=json.loads((ROOT/ir['path']).read_bytes());assert i['status']=='passed_as_stopped_finite_engineering_assessment' and i['task_revision']==1441
assert (ROOT/i['task_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
rr=i['result'];assert ref(rr['path'])==rr
r=json.loads((ROOT/rr['path']).read_bytes());assert r['complete_changed_logic_operations']==r['complete_changed_decomposition_operations']==1 and not r['original_six_criteria_replaced_or_newly_completed']
nr=ref(BASE/'native-paired-reader-final01-native-stop.json');assert nr['sha256']=='d7ff24fd6a5054c47a3657efc24aa37b4759570e5ed4d5987e73010f3e26d9e5'
n=json.loads((ROOT/nr['path']).read_bytes());receipt=n['receipt'];assert receipt['tool']=='collaboration.list_agents'
entry=next(v for v in receipt['result']['agents'] if v['agent_name']==a['native_id']);assert set(entry['agent_status'])=={'completed'}
assert n['actual_writer']['exit_code']==n['actual_receipt_writer']['exit_code']==0 and not n['remaining_handles'] and n['writes_stopped']
subtasks=copy.deepcopy(o['subtasks']);reviews=copy.deepcopy(o['reviews']);artifact='G5-NATIVE-PAIRED-READER-ASSESSMENT01';assert artifact not in o['artifacts']
events=[('stop','assignment.observe',{'assignment_id':'G5-NATIVE','receipt':receipt,'changes':[rr]}),('artifact','artifact.register',{'artifact_id':artifact,'assignment_id':'G5-NATIVE','source_path':rr['path']})]
for index,(suffix,kind,data) in enumerate(events):
    assert state()['revision']==1441+index;owner.validate_event_data(kind,data)
    label='native-paired-reader-final01-'+suffix
    request={'label':label,'kind':kind,'data':data,'summary':'Record stopped staged paired-reader assessment '+suffix+'.','evidence':[rr['path']+' SHA256 '+rr['sha256'],ir['path']+' SHA256 '+ir['sha256'],nr['path']+' SHA256 '+nr['sha256']],'current_summary':'Complete Logic and Decomposition staged pairs passed within unchanged limits. Exact finite impact and one-file proposal are inspected; all installed sources and profiles remain unchanged. Original six criteria are preserved, not newly verified by this engineering assessment. Full33/34/ninepaper scope continues.','next_step':'Prepare exact same-owner installed material scope and selected current-consumer dispositions; then current admission and separate executable release. Preserve old evidence and perform only genuinely affected downstream owner renewals and actual public acceptance.'}
    p=BASE/(label+'-request.json')
    with p.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
    run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)])
    assert run.returncode==0 and state()['revision']==1442+index
current=state();assert current['orchestration']['subtasks']==subtasks and current['orchestration']['reviews']==reviews
cr=artifact_ref(artifact);assert cr['sha256']==rr['sha256'] and (ROOT/cr['path']).read_bytes()==(ROOT/rr['path']).read_bytes()
p=BASE/'native-paired-reader-final01-registration.json'
with p.open('x') as f:
    json.dump({'status':'two_serial_events_committed','revision':current['revision'],'artifact_id':artifact,'canonical_result':cr,'owned_result':rr,'inspection':ir,'native_stop':nr,'subtasks_and_reviews_unchanged':True,'installed_changes':0,'new_six_criterion_verification':False},f,indent=2);f.write('\n')
print(json.dumps({'registration':ref(p),'revision':current['revision']}),flush=True)
