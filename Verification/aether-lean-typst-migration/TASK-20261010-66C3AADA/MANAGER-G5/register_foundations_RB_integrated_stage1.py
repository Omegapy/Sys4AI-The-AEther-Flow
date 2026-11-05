"""Two serial same-reviewer events; original mapped review remains unchanged."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();assert s['revision']==1429 and s['status']=='open';o=s['orchestration'];assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
a=o['assignments']['G5-FOUNDATIONS-RB'];assert a['state']=='active' and a['round']==3 and a['native_id']=='/root/migration_manager_g5/foundations_rb'
ir=ref(BASE/'foundations-RB-integrated-stage1-final-manager-inspection.json');assert ir['sha256']=='d57c610f291c28c69e950072960daba88180dd8f201ea32bcce167c31faa8216'
i=json.loads((ROOT/ir['path']).read_bytes());assert i['status']=='passed_current_integrated_review_only' and i['task_revision']==1429
assert (ROOT/i['task_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
rr=i['review'];assert ref(rr['path'])==rr
nt=json.loads((ROOT/i['terminal']['path']).read_bytes());assert ref(i['terminal']['path'])==i['terminal']
assert nt['actual_final_writer']['exit_code']==0 and nt['actual_receipt_writer']['exit_code']==0 and nt['remaining_handles']==[] and nt['writes_stopped']
receipt=nt['native_receipt'];assert receipt['tool']=='collaboration.list_agents';entry=next(x for x in receipt['result']['agents'] if x['agent_name']==a['native_id']);assert set(entry['agent_status'])=={'completed'}
assert owner.acceptance_current(o,'G5-ACCEPTANCE-FOUNDATIONS-R3',s,ROOT,TASKDIR)['synthesis_id']=='G5-SYNTHESIS-FOUNDATIONS-R3'
artifact='G5-FOUNDATIONS-RB-INTEGRATED-STAGE1-REVIEW';assert artifact not in o['artifacts'];prior_reviews=copy.deepcopy(o['reviews'])
steps=[('stop','assignment.observe',{'assignment_id':a['assignment_id'],'receipt':receipt,'changes':[rr]}),('artifact','artifact.register',{'artifact_id':artifact,'assignment_id':a['assignment_id'],'source_path':rr['path']})]
for index,(suffix,kind,data) in enumerate(steps,1):
    owner.validate_event_data(kind,data);assert state()['revision']==1428+index
    label='foundations-RB-integrated-stage1-register-'+suffix
    request={'label':label,'kind':kind,'data':data,'summary':'Record actual stopped integrated Foundations reviewer '+suffix+'.','evidence':[rr['path']+' SHA256 '+rr['sha256'],ir['path']+' SHA256 '+ir['sha256'],i['terminal']['path']+' SHA256 '+i['terminal']['sha256']],'current_summary':'Distinct integrated Foundations review is complete within its stated scope: eight Logic theorem leaves and four definition correspondences; Decomposition retains the measured paired-reader gap. Original mapped reviews and all33 requirements/34 units/nine papers remain unchanged.','next_step':'Same original implementer eligible Logic public acceptance through exact material inputs, fresh reads/current admission/checkpoints/NEW release; separate supported reader repair and all later Foundations/plan duties remain.'}
    path=BASE/(label+'-request.json')
    with path.open('x') as stream:json.dump(request,stream,indent=2);stream.write('\n')
    outcome=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(path)])
    assert outcome.returncode==0 and state()['revision']==1429+index
assert state()['orchestration']['reviews']==prior_reviews
cr=artifact_ref(artifact);assert cr['sha256']==rr['sha256'] and (ROOT/cr['path']).read_bytes()==(ROOT/rr['path']).read_bytes()
p=BASE/'foundations-RB-integrated-stage1-registration.json'
with p.open('x') as stream:json.dump({'status':'two_serial_events_committed','revision':state()['revision'],'artifact_id':artifact,'owned_review':rr,'canonical_review':cr,'inspection':ir,'terminal':i['terminal'],'original_mapped_reviews_unchanged':True,'native_or_validator_calls':0},stream,indent=2);stream.write('\n')
print(json.dumps({'registration':ref(p),'revision':state()['revision']}),flush=True)
