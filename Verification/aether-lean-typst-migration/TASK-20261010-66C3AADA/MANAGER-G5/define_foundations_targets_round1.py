"""Two serial owner events for the first bounded Foundations target function."""
from team import *
prepared_ref=ref(BASE/'foundations-target-definition-prepared-round1.json')
assert prepared_ref['sha256']=='7f8efc858516e43390508340b675ff375c1253fb4759126e9c04b809efd45456'
p=json.loads((ROOT/prepared_ref['path']).read_bytes());assert state()['revision']==1404
def keep(n,v):
 q=BASE/n
 with q.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(q)
scope=p['baseline']['writes'][0]
argv=[PYTHON,'-B','.agents/skills/agent-task/scripts/task_state.py','--project-root',str(ROOT),'--format','json','curator-awareness','--scope',scope]
run=subprocess.run(argv,capture_output=True,text=True)
aw=keep('foundations-target-r1-awareness.json',{'argv':argv,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
assert run.returncode==0 and json.loads(run.stdout)['curator_awareness']['state']=='clear'
def issue(label,kind,data):
 before=state()['revision']
 spec={'label':'foundations-target-r1-'+label,'kind':kind,'data':data,'summary':'Prepare independent Foundations target ownership under the exact accepted finite R3 contract.',
 'evidence':[prepared_ref['path']+' SHA256 '+prepared_ref['sha256'],aw['path']+' SHA256 '+aw['sha256']],
 'current_summary':'Original015 remains active with the six original functions; all33requirements/34units/ninepapers and original projector evidence retained.',
 'next_step':'Fresh role/settings/capacity and exact reservation precede first independent target-owner launch; reads/admission/checkpoints/NEW release precede any substantive work.'}
 req=keep('foundations-target-r1-'+label+'-request.json',spec)
 r=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),req['path']],capture_output=True,text=True)
 keep('foundations-target-r1-'+label+'-wrapper.json',{'argv':r.args,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
 print(r.stdout,r.stderr,flush=True);assert r.returncode==0 and state()['revision']==before+1
assert ref(p['policy']['path'])==p['policy']
issue('policy','artifact.register',{'artifact_id':'G5-POLICY-FOUNDATIONS-TARGETS','assignment_id':'MANAGER-G5','source_path':p['policy']['path']})
bl=copy.deepcopy(p['baseline']);bl['inputs'][0]=artifact_ref('G5-POLICY-FOUNDATIONS-TARGETS')
definition=keep('foundations-target-definition-current-round1.json',{'baseline':bl,'prepared':prepared_ref,'only_change':'Policy reference now uses the exact registered immutable artifact copy.'})
issue('define','subtask.define',{'subtask_id':'FOUNDATIONS-TARGETS','baseline':bl})
assert state()['orchestration']['subtasks']['FOUNDATIONS']['digest']==p['original_foundations_digest']
assert state()['orchestration']['subtasks']['PROJECTOR-TARGETS']['digest']==p['original_projector_target_digest']
print(json.dumps({'revision':state()['revision'],'definition':definition,'baseline':baseline_ref('FOUNDATIONS-TARGETS'),'native_dispatches':0}),flush=True)
