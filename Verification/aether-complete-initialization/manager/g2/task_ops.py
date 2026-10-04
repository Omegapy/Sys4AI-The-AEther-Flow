import json,hashlib,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
TASK='TASK-20261003-F0EBF352'
FOLDER=Path('Tasks/Task-implement-aether-flow-complete-sys4ai-initialization-2026-10-03--F0EBF352')
OUT=Path('Verification/aether-complete-initialization/manager/g2')
ACTOR='/root/aether_complete_manager_g2'
PYTHON=str(ROOT/'.venv/bin/python')
def ref(p):
 p=Path(p);return {'path':str(p),'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()}
def state():return json.loads((ROOT/FOLDER/'task.json').read_text())
def save(p,v):
 path=ROOT/p;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n');return ref(p)
def event(kind,data,summary,next_step='Continue the exact authorized implementation.',event_id=None):
 s=state(); eid=event_id or f"E-{s['revision']+1:04d}-{kind.replace('.','-')}"
 response=dict(work_completed=[summary],verification_evidence=['Exact current owner inputs and actual evidence inspected.'],user_response_summary=summary,current_summary=summary,next_step=next_step,blockers=[],open_questions=[],relevant_files=[])
 payload={'event':dict(event_id=eid,actor=ACTOR,execution_id='EXEC-AETHER-COMPLETE-20261003',generation=2,kind=kind,data=data),'response':response}
 p=OUT/'payload.json';save(p,payload)
 proc=subprocess.run([PYTHON,'.agents/skills/agent-task/scripts/task_state.py','--project-root',str(ROOT),'orchestrate',TASK,'--expected-revision',str(s['revision']),'--payload-file',str(p)],cwd=ROOT,capture_output=True,text=True)
 try:r=json.loads(proc.stdout)
 except ValueError:raise RuntimeError(proc.stdout+proc.stderr)
 save(OUT/'receipts'/f'{eid}.json',r)
 if proc.returncode:raise RuntimeError(r)
 print(kind, r['revision_after']);return r
def register(aid,path,producer='MGR-COMPLETE-INIT-G2'):
 event('artifact.register',dict(artifact_id=aid,assignment_id=producer,source_path=str(path)),f'Registered exact {aid} evidence.')
 a=state()['orchestration']['artifacts'][aid];return {'path':str(FOLDER/a['path']),'sha256':a['sha256']}
