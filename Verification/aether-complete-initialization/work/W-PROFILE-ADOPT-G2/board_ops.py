from pathlib import Path
import json,subprocess
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
BASE=[str(ROOT/'.venv/bin/python'),'-B',str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(ROOT),'--task-path','Tasks/Task-implement-aether-flow-complete-sys4ai-initialization-2026-10-03--F0EBF352/task.json','--assignment','W-PROFILE-ADOPT-G2','--actor','/root/aether_complete_manager_g2/profile_adoption','--execution','EXEC-AETHER-COMPLETE-20261003','--generation','2','--policy-path','Tasks/Task-implement-aether-flow-complete-sys4ai-initialization-2026-10-03--F0EBF352/artifacts/orchestration/POL-PROFILE-ADOPT-G2.json','--policy-sha256','8aa4db147a1e829cf1a00c3374b51b39d0baf40980f11ad564c6f934b7c568c7']
def board(command,name,payload=None):
    args=[]
    if payload is not None:
        path=OUT/(name+'-payload.json');path.write_text(json.dumps(payload,indent=2)+'\n');args=['--payload-file',str(path.relative_to(ROOT))]
    else:args=['--unread','--items','20']
    p=subprocess.run(BASE+[command]+args,capture_output=True,text=True);assert p.returncode==0,(p.stdout,p.stderr)
    (OUT/(name+'.json')).write_text(p.stdout);return json.loads(p.stdout)
