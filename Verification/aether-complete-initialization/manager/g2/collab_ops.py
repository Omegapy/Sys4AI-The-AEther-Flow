from task_ops import *
def board(policy_id, command, payload=None, extra=()):
 a=state()['orchestration']['artifacts'][policy_id]
 args=[PYTHON,'.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str(FOLDER/'task.json'),'--assignment','MGR-COMPLETE-INIT-G2','--actor',ACTOR,'--execution','EXEC-AETHER-COMPLETE-20261003','--generation','2','--policy-path',str(FOLDER/a['path']),'--policy-sha256',a['sha256'],command]
 if payload is not None:
  p=OUT/'collab-payload.json';save(p,payload);args+=['--payload-file',str(p)]
 args+=list(extra)
 cp=subprocess.run(args,cwd=ROOT,capture_output=True,text=True);r=json.loads(cp.stdout)
 if cp.returncode:raise RuntimeError(r)
 print(json.dumps(r,ensure_ascii=False)[:12000]);return r
if __name__=='__main__':
 board(sys.argv[1],sys.argv[2],json.loads(sys.argv[3]) if len(sys.argv)>3 else None)
