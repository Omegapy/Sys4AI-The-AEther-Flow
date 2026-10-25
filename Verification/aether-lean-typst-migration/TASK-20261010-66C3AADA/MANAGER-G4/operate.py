import json,hashlib,pathlib,subprocess,sys
ROOT=pathlib.Path(__file__).resolve().parents[4]
BASE=pathlib.Path(__file__).resolve().parent
TASK='TASK-20261010-66C3AADA'
TASKDIR=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA'
PYTHON=str(ROOT/'.venv/bin/python')
def ref(path):
 p=ROOT/path
 return {'path':str(p.relative_to(ROOT)), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(name,data):
 p=BASE/name
 p.write_text(json.dumps(data,indent=2)+'\n')
 return str(p.relative_to(ROOT))
def state():return json.loads((TASKDIR/'task.json').read_text())
def event(kind,data,event_id=None,evidence=None):
 s=state();assert s['orchestration']['writer']=='/root/migration_manager_g4' and s['orchestration']['generation']==4;summary=kind+' '+str(data.get('subtask_id',data.get('assignment_id',data.get('artifact_id',''))))
 p={'event':{'event_id':event_id or ('G4-'+str(s['revision']+1)),'actor':'/root/migration_manager_g4','execution_id':'EXEC-LEAN-TYPST-20261010','generation':4,'kind':kind,'data':data},'response':{'work_completed':[summary],'verification_evidence':evidence or ['Exact current inputs inspected; owner helper enforces event gates.'],'user_response_summary':summary,'current_summary':'Full Lean/Typst migration in progress: '+summary,'next_step':'Continue current verified dependency sequence.','blockers':[],'open_questions':[],'relevant_files':[]}}
 r=subprocess.run([PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','orchestrate',TASK,'--expected-revision',str(s['revision'])],input=json.dumps(p),capture_output=True,text=True)
 d=json.loads(r.stdout);print(json.dumps({k:d.get(k) for k in ['status','revision_after','errors','warnings','recovery_required']}))
 if r.returncode:raise RuntimeError(r.stdout+r.stderr)
 return d
if __name__=='__main__':
 p=json.load(sys.stdin);event(p['kind'],p['data'])
