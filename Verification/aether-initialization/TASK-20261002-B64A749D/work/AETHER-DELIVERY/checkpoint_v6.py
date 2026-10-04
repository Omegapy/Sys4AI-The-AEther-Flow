from pathlib import Path
import hashlib,json,subprocess,sys
ROOT=Path.cwd();WORK=ROOT/'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-DELIVERY'
args=['/Volumes/P-SSD/AngryOwl/Sys4AI/.venv/bin/python','-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path','Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json','--assignment','AETHER-DELIVERY','--actor','/root/aether_manager_g2/qualification/delivery','--execution','EXEC-AETHER-QUALIFICATION-20261002','--generation','1','--policy-path','Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/artifacts/orchestration/DELIVERY-POLICY.json','--policy-sha256','33a3d24df78a40c101839184ff8b769d0ad72ee9da139af125c06fd654a52cbc','digest','--unread','--items','20']
r=subprocess.run(args,capture_output=True,text=True)
data={'purpose':sys.argv[1],'command':args,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr,'observed':json.loads(r.stdout) if r.returncode==0 else None}
p=WORK/('checkpoint-v6-'+sys.argv[1]+'.json')
with p.open('x') as f:f.write(json.dumps(data,indent=2)+'\n')
print(json.dumps({'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'result':data['observed']}))
raise SystemExit(r.returncode)
