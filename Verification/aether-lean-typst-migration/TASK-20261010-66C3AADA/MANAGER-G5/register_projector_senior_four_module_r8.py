"""Conditional serial R8 senior stop/artifact/synthesis integration; never dispatches."""
from operate import *
inspection_path=BASE/'projector-senior-four-module-r8-final-inspection.json'
inspection=json.loads(inspection_path.read_bytes());assert inspection['status']=='passed'
full=inspection['synthesis'];assert ref(full['path'])==full
terminal_path=BASE/'projector-senior-four-module-r8-terminal-observation.json'
terminal=json.loads(terminal_path.read_bytes());assert inspection['terminal_observation']==ref(terminal_path)
receipt=terminal['native_receipt'];assert receipt['tool']=='collaboration.list_agents'
actor='/root/migration_manager_g5/projector_senior'
entry=next(x for x in receipt['result']['agents'] if x['agent_name']==actor)
assert isinstance(entry['agent_status'],dict) and entry['agent_status'].get('completed')
assert terminal['final_writer']['exit_code']==0 and terminal['live_handles']==[] and terminal['writes_stopped'] is True
s=state();initial=s['revision'];assert initial==inspection['task_revision'] and initial>1303
assert ref(TASKDIR/'task.json')['sha256']==inspection['task_sha256']
a=s['orchestration']['assignments']['G5-PROJECTOR-SEN'];assert a['state']=='active' and a['native_id']==actor and a['round']==8
full_value=json.loads((ROOT/full['path']).read_bytes())
assert full_value['round']==8 and full_value['baseline']['sha256']==a['baseline']
assert [v['criterion'] for v in full_value['criteria']]==[1,2,3]
assert [v['text'] for v in full_value['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
assert [v['candidate_id'] for v in full_value['candidates']]==['G5-CANDIDATE-PROJECTOR-A-R8','G5-CANDIDATE-PROJECTOR-B-R8']
assert [v['review_id'] for v in full_value['reviews']]==['G5-REVIEW-PROJECTOR-A-R8','G5-REVIEW-PROJECTOR-B-R8']
ir=ref(inspection_path)
def emit(label,kind,data,summary):
 request={'label':label,'kind':kind,'data':data,'summary':summary,'evidence':[full['path']+' SHA256 '+full['sha256'],ir['path']+' SHA256 '+ir['sha256']],'current_summary':'Original TASK-009 R8 current coherent senior proposal and native draft inspected. All three criteria preserve the separate affected integrated positive/negative native chains, genuine reviewer judgments and current formal acceptance. Full 33 requirements, 34 units and nine papers remain.','next_step':'Complete current material-thread assessment and exact manager acceptance, then SAME distinct IMPL positive native/typed stop, SAME RB integrated review and SAME IMPL final positive/intended negatives/restoration/resources.'}
 p=BASE/(label+'-request.json')
 with p.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
 outcome=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)])
 assert outcome.returncode==0,outcome.returncode
emit('projector-senior-four-module-r8-terminal','assignment.observe',{'assignment_id':'G5-PROJECTOR-SEN','receipt':receipt,'changes':[full]},'Record actual same senior completed after current R8 synthesis and draft, with real final writer exit and all processes/writes stopped.')
assert state()['revision']==initial+1
emit('projector-senior-four-module-r8-artifact','artifact.register',{'artifact_id':'G5-PROJECTOR-SEN-R8-SYNTHESIS','assignment_id':'G5-PROJECTOR-SEN','source_path':full['path']},'Register the exact inspected full current R8 senior synthesis and its complete linked evidence.')
assert state()['revision']==initial+2
emit('projector-senior-four-module-r8-synthesis','synthesis.record',{'synthesis_id':'G5-SYNTHESIS-PROJECTOR-R8','assignment_id':'G5-PROJECTOR-SEN','candidate_ids':[x['candidate_id'] for x in full_value['candidates']],'review_ids':[x['review_id'] for x in full_value['reviews']],'baseline':a['baseline'],'round':8,'artifact_id':'G5-PROJECTOR-SEN-R8-SYNTHESIS','dispositions':full_value['dispositions'],'resolved_conflicts':full_value['resolved_conflicts']},'Record the coherent current R8 selection and exact attributable dispositions, preserving both mapped passes and all remaining owner gates.')
assert state()['revision']==initial+3
print(json.dumps({'revision':state()['revision'],'synthesis':'G5-SYNTHESIS-PROJECTOR-R8','next':'Current board assessment and exact manager acceptance; no scientific completion implied.'}),flush=True)
