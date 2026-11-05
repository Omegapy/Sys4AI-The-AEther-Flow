"""Two serial owner events for actual stopped positive evidence; no acceptance."""
from operate import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();initial_revision=s['revision'];assert s['status']=='open' and s['orchestration']['stage']=='active' and s['orchestration']['writer']=='/root/migration_manager_g5'
assert s['orchestration']['subtasks']['PROJECTOR']['round']==9
assert owner.acceptance_current(s['orchestration'],'G5-ACCEPTANCE-PROJECTOR-R9',s,ROOT,TASKDIR)['round']==9
ir=ref(BASE/'projector-positive-reader-r9-manager-inspection.json');i=json.loads((ROOT/ir['path']).read_bytes())
assert i['status']=='passed_first_stage_handoff_only' and i['task']==ref(TASKDIR/'task.json')
t=i['terminal_handoff'];assert ref(t['path'])==t
nr=i['actual_native_terminal'];assert ref(nr['path'])==nr
n=json.loads((ROOT/nr['path']).read_bytes());receipt=n['receipt'];assert receipt['tool']=='collaboration.list_agents'
entry=next(x for x in receipt['result']['agents'] if x['agent_name']=='/root/migration_manager_g5/projector_impl')
assert set(entry['agent_status'])=={'completed'} and n['actual_final_writer']['exit_code']==0
assert s['orchestration']['assignments']['G5-PROJECTOR-IMPL']['state']=='active'
steps=[('terminal','assignment.observe',{'assignment_id':'G5-PROJECTOR-IMPL','receipt':receipt,'changes':[t]}),('artifact','artifact.register',{'artifact_id':'G5-PROJECTOR-IMPL-R9-POSITIVE','assignment_id':'G5-PROJECTOR-IMPL','source_path':t['path']})]
for offset,(suffix,kind,data) in enumerate(steps,1):
 assert ref(t['path'])==t
 owner.validate_event_data(kind,data)
 label='projector-IMPL-positive-reader-r9-'+suffix
 request={'label':label,'kind':kind,'data':data,'summary':'Record exact stopped R9 integrated positive evidence: '+suffix+'.','evidence':[t['path']+' SHA256 '+t['sha256'],ir['path']+' SHA256 '+ir['sha256']],'current_summary':'Original TASK-009 current positive native/typed stage passed and is stopped. Genuine final RB scientific/nonvacuity review, final formal/causal-negative/restoration/resource acceptance remain. All 33 requirements, 34 units and nine papers remain.','next_step':'Same RB material input-before-wake, required current reads/admission/checkpoints and NEW release, then separate same IMPL final acceptance stage.'}
 p=BASE/(label+'-request.json')
 with p.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
 r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(p)])
 assert r.returncode==0 and state()['revision']==initial_revision+offset
registered=state()['orchestration']['artifacts']['G5-PROJECTOR-IMPL-R9-POSITIVE']
assert registered['sha256']==t['sha256']
assert (TASKDIR/registered['path']).read_bytes()==(ROOT/t['path']).read_bytes()
print(json.dumps({'revision':state()['revision'],'artifact':'G5-PROJECTOR-IMPL-R9-POSITIVE','inspection':ir}),flush=True)
