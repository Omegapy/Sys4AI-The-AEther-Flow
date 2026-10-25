"""Serial exact senior terminal, artifact and synthesis registration."""
from operate import *
s=state();assert s['revision']==962
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round6'
full=ref(w/'synthesis-round6.json');assert full['sha256']=='c2e981293ccd0f73a93145aba444ad348c7a7e2934bdeb1fd4db4cf769caa1ec'
d=json.loads((ROOT/full['path']).read_bytes());ir=ref(BASE/'projector-senior-manager-inspection-round6.json');assert ir['sha256']=='aaa550482c00c6fa82473273b80944778ebd9dafde8999e48b9732307fb84ee1'
terminal=json.loads((BASE/'projector-senior-round6-terminal-roster.json').read_bytes())
assert next(x for x in terminal['result']['agents'] if x['agent_name']==d['native_id'])['agent_status'].get('completed')
def emit(label,kind,data,summary):
 request={'label':label,'kind':kind,'data':data,'summary':summary,'evidence':[full['path']+' SHA256 '+full['sha256'],ir['path']+' SHA256 '+ir['sha256']],'current_summary':'Original TASK-009 round6 senior full synthesis and current draft inspected; all3criteria retain separate integrated current acceptance. Same original team and full33requirements/34units/ninepapers remain.','next_step':'Complete current exact senior acceptance, then the same distinct IMPL typed handoff/stop, genuine final RB reviews and same IMPL positive/causal-negative acceptance.'}
 p=BASE/(label+'-request.json')
 with p.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
 r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)]);assert r.returncode==0,r.returncode
emit('projector-senior-r6-terminal-oct20','assignment.observe',{'assignment_id':'G5-PROJECTOR-SEN','receipt':terminal,'changes':[full,d['changed_files']]},'Record actual same senior completed after the full R6 synthesis and current draft; every owned process and write stopped.')
assert state()['revision']==963
emit('projector-senior-r6-artifact-oct20','artifact.register',{'artifact_id':'G5-PROJECTOR-SEN-R6-SYNTHESIS','assignment_id':'G5-PROJECTOR-SEN','source_path':full['path']},'Register the exact inspected complete R6 senior synthesis and corrected compact disposition encoding.')
assert state()['revision']==964
emit('projector-senior-r6-synthesis-oct20','synthesis.record',{'synthesis_id':'G5-SYNTHESIS-PROJECTOR-R6','assignment_id':'G5-PROJECTOR-SEN','candidate_ids':[x['candidate_id'] for x in d['candidates']],'review_ids':[x['review_id'] for x in d['reviews']],'baseline':d['baseline']['sha256'],'round':6,'artifact_id':'G5-PROJECTOR-SEN-R6-SYNTHESIS','dispositions':d['ledger_dispositions'],'resolved_conflicts':d['resolved_conflicts']},'Record the complete coherent current R6 synthesis from both exact candidates and their mapped current passes, preserving full linked dispositions and remaining owner gates.')
assert state()['revision']==965
print(json.dumps({'revision':965,'synthesis':'G5-SYNTHESIS-PROJECTOR-R6','next':'Current board assessment and exact manager acceptance'}),flush=True)
