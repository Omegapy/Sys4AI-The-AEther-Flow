from team import *
import time
assert state()['revision']==1023
P=BASE/'foundations-definition-prepared-round1.json';assert ref(str(P.relative_to(ROOT)))['sha256']=='70642a22e303765190ac6e020baee767003d165147f46c1901fe75e875a6e60f'
p=json.loads(P.read_bytes());bl=copy.deepcopy(p['baseline'])
def keep(name,v):
 path=BASE/name
 with path.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(str(path.relative_to(ROOT)))
aw=[]
for scope in ['aether-flow-ontology/lean/AEtherFlow','aether-flow-ontology/publication',str((TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-A').relative_to(ROOT)),str((TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-B').relative_to(ROOT))]:
 argv=[PYTHON,'-B','.agents/skills/agent-task/scripts/task_state.py','--project-root',str(ROOT),'--format','json','curator-awareness','--scope',scope];r=subprocess.run(argv,capture_output=True,text=True)
 aw.append({'argv':argv,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr});assert r.returncode==0
 v=json.loads(r.stdout);assert v.get('status')=='ok' and v['curator_awareness']['state']=='clear',v
ar=keep('foundations-scoped-awareness-round1.json',aw)
def event(label,kind,data,summary):
 before=state()['revision'];spec=keep('foundations-'+label+'-request.json',{'label':'foundations-'+label,'kind':kind,'data':data,'summary':summary,'current_summary':'Original014 is current and completed. Original015 Foundations is active with full mathematical/source/native-content workload; all33requirements34units9papers remain.','evidence':[str(P.relative_to(ROOT))+' SHA256 '+ref(str(P.relative_to(ROOT)))['sha256'],ar['path']+' SHA256 '+ar['sha256']],'next_step':'Reserve the distinct full Foundations team through fresh role fit/settings/capacity and native receipt/read/checkpoint gates; no substantive release from this event alone.'})
 argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),spec['path']];t=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True)
 keep('foundations-'+label+'-wrapper.json',{'argv':argv,'returncode':r.returncode,'seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr});print(r.stdout,r.stderr,flush=True);assert r.returncode==0;assert state()['revision']==before+1
for key,aid in [('memory','G5-FOUNDATIONS-MEMORY'),('policy','G5-POLICY-FOUNDATIONS')]:
 assert ref(p[key]['path'])==p[key]
 event('register-'+key,'artifact.register',{'artifact_id':aid,'assignment_id':'MANAGER-G5','source_path':p[key]['path']},'Registered the identical frozen Foundations '+key+' for its complete independent team; no native launch or scientific result.')
bl['inputs'][0]=artifact_ref('G5-POLICY-FOUNDATIONS');bl['inputs'][2]=artifact_ref('G5-FOUNDATIONS-MEMORY')
keep('foundations-definition-current-round1.json',{'baseline':bl,'prepared':ref(str(P.relative_to(ROOT))),'only_prepared_changes':'Policy and memory references now use their exact registered immutable artifact copies.'})
event('define','subtask.define',{'subtask_id':'FOUNDATIONS','baseline':bl},'Defined original015 Foundations as extra-complex with two complete independent solvers, mapped distinct reviewers, a distinct senior and separate accepted implementer; all three original criteria and63/41/21workload retained.')
print(json.dumps({'task_revision':state()['revision'],'baseline':baseline_ref('FOUNDATIONS'),'packet':p['packet'],'native_dispatches':0}),flush=True)
