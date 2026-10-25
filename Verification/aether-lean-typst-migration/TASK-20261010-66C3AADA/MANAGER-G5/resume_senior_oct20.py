"""Unchanged-input continuation of one exact existing reader-refresh owner."""
from operate import *
import importlib.util

def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)

aid,expected,slots,observation_name=sys.argv[1:]
s=state();assert s['revision']==int(expected) and s['status']=='open' and s['orchestration']['stage']=='active'
a=s['orchestration']['assignments'][aid];assert a['state']=='completed' and a['generation']==5
assert aid in ['G5-PROJECTOR-SEN']
cat=ref(BASE/'catalog-resume-r958.json');assert cat['sha256']==a['role']['catalog']['sha256']
for k,h in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert ref(a['role'][k])['sha256']==a['role'][h]
for v in a['context']:assert ref(v['path'])==v
obs=ref(BASE/observation_name);roster=json.loads((ROOT/obs['path']).read_bytes());agents=roster['result']['agents']
assert next(x for x in agents if x['agent_name']=='/root/migration_manager_g5')['agent_status']=='running'
subject=next(x for x in agents if x['agent_name']==a['native_id'])['agent_status']
assert subject=='completed' or isinstance(subject,dict) and 'completed' in subject
assert 4-sum(x['agent_status']=='running' for x in agents)==int(slots)
path=ROOT/'.agents/skills/agent-task/scripts/task_state.py';sys.path.insert(0,str(path.parent));spec=importlib.util.spec_from_file_location('resumed_reader_owner',path);owner=importlib.util.module_from_spec(spec);sys.modules[spec.name]=owner;spec.loader.exec_module(owner)
actual,errors,_=owner.validate_task_folder(TASKDIR);assert not errors and actual==s
owner.orch.role(a['role'],ROOT);owner.orch.current_subtask(s['orchestration'],a['subtask_id'],s,ROOT,TASKDIR);owner.orch.require_input_packet(s['orchestration'],a,s,ROOT,TASKDIR)
label='resume-oct20-'+aid.lower()
evidence=keep(label+'-inspection.json',{'task_revision':s['revision'],'task':ref(TASKDIR/'task.json'),'assignment_id':aid,'native_id':a['native_id'],'role':a['role'],'catalog':cat,'context':a['context'],'fit':a['fit'],'baseline':a['baseline'],'round':a['round'],'settings':a['settings'],'current_role_input_and_dependency_checks':'passed through installed public provider; no scientific/native reader invoked','actual_native':obs,'available_slots':int(slots),'settings_preflight':ref(BASE/'resume-r958-read-only-preflight.json'),'scope':'Same exact senior, role, current context, original criteria and fixed namespace. Fresh acknowledgement and participant checkpoints precede new release. Preserve successful draft build and pages; old senior release remains superseded.'})
runtime={**a['runtime'],'available_slots':int(slots),'evidence':[evidence]}
request={'label':label,'kind':'assignment.resume','data':{'assignment_id':aid,'runtime':runtime,'reason':'Explicit Oct20 human continuation with unchanged exact context, role, grant, generation, native identity and inherited settings. Resume only fresh read/checkpoint stage; a new manager release is required before substantive work.'},'summary':'Resume same '+aid+' for unchanged senior synthesis continuation after actual paused-owner reconciliation.','evidence':[evidence['path']+' SHA256 '+evidence['sha256']],'current_summary':'Original unit009 senior synthesis is resuming with current mapped passes and saved five-page draft. NativeR9/TargetR8/DeliveryR7/ConsumerR4 are already verified; full 33 requirements, 34 units and nine papers remain.','next_step':'Wake the same native owner for fresh input acknowledgement and participant checkpoints, then issue a new substantive release after stable admission.'}
requestref=keep(label+'-request.json',request)
out=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/requestref['path'])]);raise SystemExit(out.returncode)
