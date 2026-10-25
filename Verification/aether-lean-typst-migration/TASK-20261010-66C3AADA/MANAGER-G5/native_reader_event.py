"""One serial public owner event with complete raw process evidence."""
from operate import *
import time
source=pathlib.Path(sys.argv[1]);spec=json.loads(source.read_bytes());s=state();label=spec['label']
payload={'event':{'event_id':'G5-'+str(s['revision']+1),'actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'kind':spec['kind'],'data':spec['data']},'response':{'work_completed':[spec['summary']],'verification_evidence':spec['evidence'],'user_response_summary':spec['summary'],'current_summary':spec.get('current_summary','Original unit 008 reader correction and affected current-owner evidence refresh are in progress; Foundations waits on current prerequisites. All 33 requirements, 34 units and nine papers remain in scope.'),'next_step':spec['next_step'],'blockers':[],'open_questions':[],'relevant_files':[]}}
p=BASE/('native-reader-stage-'+label+'-payload.json')
with p.open('x') as f:json.dump(payload,f,indent=2);f.write('\n')
argv=[PYTHON,'-B','.agents/skills/agent-task/scripts/task_state.py','--project-root',str(ROOT),'--format','json','orchestrate',TASK,'--expected-revision',str(s['revision']),'--payload-file',str(p.relative_to(ROOT))]
t=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True);out=BASE/('native-reader-stage-'+label+'-execution.json')
with out.open('x') as f:json.dump({'argv':argv,'returncode':r.returncode,'duration_seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr},f,indent=2);f.write('\n')
v=json.loads(r.stdout);print(json.dumps({k:v.get(k) for k in ['status','revision_before','revision_after','errors','warnings','recovery_required']}));print(json.dumps({'execution':ref(str(out.relative_to(ROOT))),'guard_seconds':v.get('ontology_guard',{}).get('evaluation_seconds')}),flush=True)
raise SystemExit(r.returncode)
