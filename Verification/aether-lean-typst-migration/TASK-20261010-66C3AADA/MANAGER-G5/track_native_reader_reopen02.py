from operate import *
from track_progress import CMD,PLAN,AUTH
import time
P=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
p=json.loads(P.read_text());assert p['revision']==258 and next(t for t in p['tasks'] if t['task_id']=='TASK-008')['status']=='completed'
payload={'patch':{'status':'in_progress'},'summary':'Reopen only affected formal-adapter engineering acceptance for the exact reviewed per-validation parsed-export reuse correction. Preserve earlier passed evidence as history; all six original Native criteria and current scientific/dependency refresh remain required before later formal inputs.','authority_basis':AUTH,'confirmed':True}
args=CMD+['update-task',PLAN,'TASK-008','--expect-revision','258','--expect-sha256',hashlib.sha256(P.read_bytes()).hexdigest(),'--input','-'];t=time.monotonic();r=subprocess.run(args,input=json.dumps(payload),capture_output=True,text=True)
with (BASE/'native-reader-r9-plan-reopen-execution02.json').open('x') as f:json.dump({'argv':args,'payload':payload,'returncode':r.returncode,'duration_seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr},f,indent=2);f.write('\n')
assert r.returncode==0,(r.stdout,r.stderr);v=json.loads(r.stdout);assert v['status']=='ok'
args=CMD+['validate',PLAN];r=subprocess.run(args,capture_output=True,text=True)
with (BASE/'native-reader-r9-plan-validation02.json').open('x') as f:json.dump({'argv':args,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr},f,indent=2);f.write('\n')
assert r.returncode==0;print(json.dumps({'plan_revision':json.loads(P.read_text())['revision'],'plan_sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'reopened':'TASK-008','original015':'in_progress, scientific dispatch held until genuine current prerequisites'}),flush=True)
