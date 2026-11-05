"""Serial stop and exact artifact registration; preserves current mapped review."""
from operate import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();initial_revision=s['revision'];assert s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['stage']=='active'
ir=ref(BASE/'projector-final-RB-reader-round9-manager-inspection.json');i=json.loads((ROOT/ir['path']).read_bytes());assert i['status']=='passed_current_integrated_review_only'
assert i['task_revision']==initial_revision
assert ref(i['task_snapshot']['path'])==i['task_snapshot']
assert (ROOT/i['task_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
a=s['orchestration']['assignments']['G5-PROJECTOR-RB'];assert a['round']==9 and a['baseline']==s['orchestration']['subtasks']['PROJECTOR']['digest']
assert s['orchestration']['subtasks']['PROJECTOR']['round']==9
assert owner.acceptance_current(s['orchestration'],'G5-ACCEPTANCE-PROJECTOR-R9',s,ROOT,TASKDIR)['round']==9
r=i['review'];assert ref(r['path'])==r
nr=i['actual_native_terminal'];assert ref(nr['path'])==nr;n=json.loads((ROOT/nr['path']).read_bytes());receipt=n['native_receipt'];assert receipt['tool']=='collaboration.list_agents'
entry=next(x for x in receipt['result']['agents'] if x['agent_name']=='/root/migration_manager_g5/projector_rb');assert set(entry['agent_status'])=={'completed'}
assert n['actual_final_writer']['exit_code']==0 and not n['remaining_handles'] and n['writes_stopped']
assert s['orchestration']['assignments']['G5-PROJECTOR-RB']['state']=='active'
steps=[('terminal','assignment.observe',{'assignment_id':'G5-PROJECTOR-RB','receipt':receipt,'changes':[r]}),('artifact','artifact.register',{'artifact_id':'G5-PROJECTOR-RB-R9-INTEGRATED-REVIEW','assignment_id':'G5-PROJECTOR-RB','source_path':r['path']})]
for offset,(suffix,kind,data) in enumerate(steps,1):
 assert ref(r['path'])==r
 owner.validate_event_data(kind,data);label='projector-final-RB-reader-r9-'+suffix
 request={'label':label,'kind':kind,'data':data,'summary':'Record actual stopped current integrated RB scientific/nonvacuity review: '+suffix+'.','evidence':[r['path']+' SHA256 '+r['sha256'],ir['path']+' SHA256 '+ir['sha256']],'current_summary':'Original TASK-009 current integrated scientific/nonvacuity review and reviewed native draft are complete and stopped. Same distinct IMPL final formal acceptance, both current causal negatives/restorations/final resource judgment remain. All33 requirements,34 units,nine papers preserved.','next_step':'Same IMPL exact material handoff and current reads/admission/checkpoints/NEW release, then real final positive/negative/restoration/resource acceptance.'}
 p=BASE/(label+'-request.json')
 with p.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
 outcome=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)])
 assert outcome.returncode==0 and state()['revision']==initial_revision+offset
registered=state()['orchestration']['artifacts']['G5-PROJECTOR-RB-R9-INTEGRATED-REVIEW']
assert registered['sha256']==r['sha256']
assert (TASKDIR/registered['path']).read_bytes()==(ROOT/r['path']).read_bytes()
print(json.dumps({'revision':state()['revision'],'artifact':'G5-PROJECTOR-RB-R9-INTEGRATED-REVIEW','inspection':ir}),flush=True)
