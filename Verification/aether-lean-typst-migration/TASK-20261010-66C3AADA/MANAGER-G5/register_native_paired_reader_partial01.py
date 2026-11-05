"""Register finite stopped staged evidence, not a new installed NATIVE result."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();assert s['revision']==1437 and s['status']=='open'
o=s['orchestration'];a=o['assignments']['G5-NATIVE'];assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and a['state']=='active' and a['round']==12
ir=ref(BASE/'native-paired-reader-partial01-manager-inspection-v2.json');assert ir['sha256']=='d7ea8975e4a9ccb86a54c8935e1d72354a621ada284ef19766a7d484378e0fa2'
i=json.loads((ROOT/ir['path']).read_bytes());assert i['status']=='passed_as_partial_stopped_evidence' and i['task_revision']==1437
assert (ROOT/i['task_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
rr=i['result'];assert ref(rr['path'])==rr;result=json.loads((ROOT/rr['path']).read_bytes());assert result['actual_raw_pair_parses']==result['decomposition_attempts']==0 and not result['six_criterion_completion_claim']
nr=i['native_stop'];assert ref(nr['path'])==nr;n=json.loads((ROOT/nr['path']).read_bytes());receipt=n['receipt'];assert receipt['tool']=='collaboration.list_agents';entry=next(r for r in receipt['result']['agents'] if r['agent_name']==a['native_id']);assert set(entry['agent_status'])=={'completed'} and n['actual_writer']['exit_code']==n['actual_receipt_writer']['exit_code']==0 and not n['remaining_handles'] and n['writes_stopped']
original_subtasks=copy.deepcopy(o['subtasks']);original_reviews=copy.deepcopy(o['reviews']);artifact='G5-NATIVE-PAIRED-READER-PARTIAL01';assert artifact not in o['artifacts']
for index,(suffix,kind,data) in enumerate([('stop','assignment.observe',{'assignment_id':'G5-NATIVE','receipt':receipt,'changes':[rr]}),('artifact','artifact.register',{'artifact_id':artifact,'assignment_id':'G5-NATIVE','source_path':rr['path']})]):
    assert state()['revision']==1437+index;owner.validate_event_data(kind,data)
    label='native-paired-reader-partial01-'+suffix
    request={'label':label,'kind':kind,'data':data,'summary':'Record partial paired-reader assessment '+suffix+' with exact read-scope boundary.','evidence':[rr['path']+' SHA256 '+rr['sha256'],ir['path']+' SHA256 '+ir['sha256'],nr['path']+' SHA256 '+nr['sha256']],'current_summary':'Same NATIVE staged compact reader and finite tests preserved; four wrapper/admission failures occurred before any raw parse. Two exact manuscript read grants need ordinary material correction. Installed R12 and completed Logic evidence remain unchanged; original015 and full33/34/ninepaper scope continue.','next_step':'Commit exact same-owner material read scope and retained evidence, obtain delta reads/current admission/checkpoints/NEW release, then finish the unperformed bounded real pair and impact proposal.'}
    p=BASE/(label+'-request.json')
    with p.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
    run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)]);assert run.returncode==0 and state()['revision']==1438+index
current=state();assert current['orchestration']['subtasks']==original_subtasks and current['orchestration']['reviews']==original_reviews
cr=artifact_ref(artifact);assert cr['sha256']==rr['sha256'] and (ROOT/cr['path']).read_bytes()==(ROOT/rr['path']).read_bytes()
p=BASE/'native-paired-reader-partial01-registration.json'
with p.open('x') as f:json.dump({'status':'two_serial_events_committed','revision':current['revision'],'artifact_id':artifact,'canonical_result':cr,'owned_result':rr,'inspection':ir,'native_stop':nr,'subtasks_and_reviews_unchanged':True,'six_criterion_completion':False,'raw_pair_parses':0,'decomposition_attempts':0},f,indent=2);f.write('\n')
print(json.dumps({'registration':ref(p),'revision':current['revision']}),flush=True)
