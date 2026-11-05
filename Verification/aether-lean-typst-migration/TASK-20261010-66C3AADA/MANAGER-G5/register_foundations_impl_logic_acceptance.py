"""Record the finite stopped Logic acceptance without closing original015."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();assert s['revision']==1433 and s['status']=='open';o=s['orchestration'];a=o['assignments']['G5-FOUNDATIONS-IMPL']
assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and a['state']=='active' and a['round']==3
ir=ref(BASE/'foundations-impl-stage1-acceptance-final-manager-inspection.json');assert ir['sha256']=='aedcad70544641956b0ef8fa1b160c615df1f39101ba1eef1d4908eb788a6b6f';i=json.loads((ROOT/ir['path']).read_bytes())
assert i['status']=='passed_finite_logic_acceptance_handoff' and i['task_revision']==1433 and (ROOT/i['task_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
rr=i['result'];assert ref(rr['path'])==rr;nt=json.loads((ROOT/i['terminal']['path']).read_bytes());assert ref(i['terminal']['path'])==i['terminal']
assert nt['result']==rr and nt['actual_final_writer']['exit_code']==0 and nt['remaining_handles']==[] and nt['writes_stopped']
receipt=nt['native_receipt'];assert receipt['tool']=='collaboration.list_agents';entry=next(x for x in receipt['result']['agents'] if x['agent_name']==a['native_id']);assert set(entry['agent_status'])=={'completed'}
assert owner.acceptance_current(o,'G5-ACCEPTANCE-FOUNDATIONS-R3',s,ROOT,TASKDIR)['synthesis_id']=='G5-SYNTHESIS-FOUNDATIONS-R3'
artifact='G5-FOUNDATIONS-IMPL-R3-LOGIC-ACCEPTANCE';assert artifact not in o['artifacts'];original_subtask=copy.deepcopy(o['subtasks']['FOUNDATIONS']);original_reviews=copy.deepcopy(o['reviews'])
steps=[('stop','assignment.observe',{'assignment_id':a['assignment_id'],'receipt':receipt,'changes':[rr]}),('artifact','artifact.register',{'artifact_id':artifact,'assignment_id':a['assignment_id'],'source_path':rr['path']})]
for n,(suffix,kind,data) in enumerate(steps,1):
    owner.validate_event_data(kind,data);assert state()['revision']==1432+n
    label='foundations-impl-logic-acceptance-register-'+suffix
    request={'label':label,'kind':kind,'data':data,'summary':'Record finite stopped Foundations Logic acceptance '+suffix+'.','evidence':[rr['path']+' SHA256 '+rr['sha256'],ir['path']+' SHA256 '+ir['sha256'],i['terminal']['path']+' SHA256 '+i['terminal']['sha256'],str((BASE/'foundations-impl-stage1-acceptance-inspector-correction.json').relative_to(ROOT))+' SHA256 '+ref(BASE/'foundations-impl-stage1-acceptance-inspector-correction.json')['sha256']],'current_summary':'Eight Logic theorems have actual public formal acceptance after distinct integrated review; four definitions have real separate statement correspondence. Sources and prior evidence preserved. Decomposition paired-reader memory gap and all later Foundations/full33requirements/34units/ninepaper duties remain.','next_step':'Prepare the existing original tooling-owner bounded evidence-only reader assessment from the actual stopped-consumer boundary, then affected installation/metadata/review if supported; independently owned accepted-predecessor support and remaining staged Foundations implementation continue through existing gates.'}
    p=BASE/(label+'-request.json')
    with p.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
    result=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)])
    assert result.returncode==0 and state()['revision']==1433+n
assert state()['orchestration']['subtasks']['FOUNDATIONS']==original_subtask and state()['orchestration']['reviews']==original_reviews
cr=artifact_ref(artifact);assert cr['sha256']==rr['sha256'] and (ROOT/cr['path']).read_bytes()==(ROOT/rr['path']).read_bytes()
p=BASE/'foundations-impl-logic-acceptance-registration.json'
with p.open('x') as f:json.dump({'status':'two_serial_events_committed','revision':state()['revision'],'artifact_id':artifact,'canonical_result':cr,'owned_result':rr,'inspection':ir,'terminal':i['terminal'],'accepted_logic_record':i['accepted_logic_record'],'public_statement_results':[x['result'] for x in i['definition_statements']],'original_subtask_and_mapped_reviews_unchanged':True,'original015_completed':False},f,indent=2);f.write('\n')
print(json.dumps({'registration':ref(p),'revision':state()['revision']}),flush=True)
