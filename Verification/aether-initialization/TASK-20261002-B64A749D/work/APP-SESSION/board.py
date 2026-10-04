import json, subprocess
from pathlib import Path
ROOT=Path('/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow')
W=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/APP-SESSION'
TASK='Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json'
def board(operation, name, payload=None):
 cmd=['/Volumes/P-SSD/AngryOwl/Sys4AI/.venv/bin/python','-B',str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(ROOT),'--task-path',TASK,'--assignment','APP-SESSION','--actor','/root/aether_manager_g2/qualification/app_session','--execution','EXEC-AETHER-QUALIFICATION-20261002','--generation','1','--policy-path',TASK.rsplit('/',1)[0]+'/artifacts/orchestration/APP-SESSION-POLICY-V1.json','--policy-sha256','4c4db9dae68f1dc7355251da6de0d853c12b0c235cd584084b281c325c05b832',operation]
 if payload is None:cmd+=['--unread','--items','20']
 else:
  p=W/(name+'-request.json');p.write_text(json.dumps(payload,indent=2)+'\n');cmd+=['--payload-file',str(p.relative_to(ROOT))]
 p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True);(W/(name+'.json')).write_text(p.stdout);assert p.returncode==0,p.stderr;return json.loads(p.stdout)
