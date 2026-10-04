from pathlib import Path
import json,subprocess,sys
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
BASE=[str(ROOT/'.venv/bin/python'),'-B',str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(ROOT),'--task-path','Tasks/Task-implement-aether-flow-complete-sys4ai-initialization-2026-10-03--F0EBF352/task.json','--assignment','W-SEMANTIC-SIZE-G2','--actor','/root/aether_complete_manager_g2/semantic_index_size','--execution','EXEC-AETHER-COMPLETE-20261003','--generation','2','--policy-path','Tasks/Task-implement-aether-flow-complete-sys4ai-initialization-2026-10-03--F0EBF352/artifacts/orchestration/POL-SEMANTIC-SIZE-G2.json','--policy-sha256','e4eab35e2b31c624a097d6184bb39c753f553e5d8bce17e14339724a4aa1dfd9']
def run(name,args):
    result=subprocess.run(BASE+args,capture_output=True,text=True,cwd=ROOT)
    (OUT/(name+'.json')).write_text(result.stdout)
    if result.stderr:(OUT/(name+'.stderr')).write_text(result.stderr)
    print(result.stdout)
    if result.returncode:raise SystemExit(result.returncode)
if __name__=='__main__':run(sys.argv[1],sys.argv[2:])
