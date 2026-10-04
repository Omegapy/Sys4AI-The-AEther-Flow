from pathlib import Path
import json,subprocess,sys
ROOT=Path('/Volumes/P-SSD/AngryOwl/Sys4AI');E=Path(__file__).resolve().parent
BASE=[str(ROOT/'.venv/bin/python'),'-B',str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(ROOT),'--task-path','Tasks/Task-implement-aether-flow-initialization-plan-2026-10-02--501D818B/task.json','--assignment','AETHER-CAPACITY','--actor','/root/aether_manager_g2/task_capacity','--execution','EXEC-AETHER-20261002','--generation','2','--policy-path','Tasks/Task-implement-aether-flow-initialization-plan-2026-10-02--501D818B/artifacts/orchestration/CAPACITY-POLICY.json','--policy-sha256','88805f7773a1e511ffc0eb3168328f4fae05daa0d4a2bdc012f3860ed37ab317']
name=sys.argv[1];extra=['list','--unread','--items','20'] if len(sys.argv)==2 else ['post','--payload-file',str((E/sys.argv[2]).relative_to(ROOT))]
run=subprocess.run(BASE+extra,capture_output=True,text=True);value={'exit_code':run.returncode,'stdout':json.loads(run.stdout),'stderr':run.stderr};out=E/(name+'.json');assert not out.exists();out.write_text(json.dumps(value,indent=2)+'\n');print(run.stdout);sys.exit(run.returncode)
