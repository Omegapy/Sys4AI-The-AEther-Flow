from pathlib import Path
import json, hashlib, subprocess
ROOT=Path('/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow')
E=ROOT/'Verification/aether-initialization/qualification-manager'
T=ROOT/'Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json'
PYTHON='/Volumes/P-SSD/AngryOwl/Sys4AI/.venv/bin/python'
ACTOR='/root/aether_manager_g2/qualification'
TASK='TASK-20261002-B64A749D'
EXECUTION='EXEC-AETHER-QUALIFICATION-20261002'
MANAGER='AETHER-QUALIFICATION-MANAGER'
def ref(path):
    p=Path(path); p=p if p.is_absolute() else ROOT/p
    return {'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def event(kind,data,summary,next_step='Continue authorized qualification in plan dependency order.'):
    d=json.loads(T.read_text()); rev=d['revision']; payload={'event':{'event_id':f'QUAL-E{rev+1:04d}','actor':ACTOR,'execution_id':EXECUTION,'generation':1,'kind':kind,'data':data},'response':{'work_completed':[summary],'verification_evidence':['Current exact owner event and referenced evidence inspected.'],'user_response_summary':summary,'current_summary':summary,'next_step':next_step,'blockers':d['blockers'],'open_questions':[],'relevant_files':[]}}
    out=subprocess.run([PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','orchestrate',TASK,'--expected-revision',str(rev)],input=json.dumps(payload),text=True,capture_output=True)
    (E/f'event-{rev+1:04d}.json').write_text(out.stdout)
    receipt=json.loads(out.stdout); print(json.dumps({k:receipt.get(k) for k in ('status','revision_after','errors','warnings','recovery_required')}))
    if out.returncode: raise RuntimeError(out.stdout+out.stderr)
    return receipt
