import json,hashlib,subprocess
from pathlib import Path
ROOT=Path('/Volumes/P-SSD/AngryOwl/Sys4AI'); TARGET=ROOT/'Projects/Sys4AI-The-AEther-Flow';OUT=TARGET/'Verification/aether-initialization/final-publication';E=ROOT/'Verification/aether-initialization/manager-g2';PLAN='PLAN-20261002-D5C7F0CB'
PACKET=json.loads((E/'approved-completion-inputs.json').read_text());OP=json.loads((E/'approved-plan-completion-operation.json').read_text());POLICY=next(x for x in PACKET['context'] if x['path'].endswith('/FINAL-COMPLETION-POLICY.json'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ref(p):return {'path':str(p.relative_to(ROOT)),'sha256':sha(p)}
def dump(p,v):
 assert not p.exists(),str(p)
 p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def owner(args):
 cmd=[str(ROOT/'.venv/bin/python'),str(TARGET/'.agents/skills/to-implementation-plan/scripts/plan_state.py'),'--project-root',str(TARGET)]+args
 r=subprocess.run(cmd,capture_output=True,text=True);j=json.loads(r.stdout)
 if r.returncode or j['status'] not in ('ok','no_op'):
  dump(OUT/'completion-owner-refusal.json',{'args':args,'exit':r.returncode,'output':j,'stderr':r.stderr});raise RuntimeError(j)
 return j

def board(args):
 cmd=[str(ROOT/'.venv/bin/python'),str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(ROOT),'--task-path','Tasks/Task-implement-aether-flow-initialization-plan-2026-10-02--501D818B/task.json','--assignment','AETHER-FINAL-PUBLICATION','--actor','/root/aether_manager_g2/final_publication','--execution','EXEC-AETHER-20261002','--generation','2','--policy-path',POLICY['path'],'--policy-sha256',POLICY['sha256']]+args
 r=subprocess.run(cmd,capture_output=True,text=True);return {'returncode':r.returncode,'output':json.loads(r.stdout),'stderr':r.stderr}
def checkpoint(n,label):
 j=board(['digest','--unread','--items','20']);dump(OUT/f'completion-checkpoint-{n}-{label}.json',j);assert j['returncode']==0,j;assert j['output']['remaining']==0;return j
if __name__=='__main__':
 assert sha(E/'approved-completion-inputs.json')=='3193d9cd1e78945f048f0e61f9af722ffd4ba88bb15f06e9e1391a8fbe24c9d5'
 for x in PACKET['context']:assert sha(ROOT/x['path'])==x['sha256'],x['path']
 for name,field in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert sha(ROOT/PACKET['role'][name])==PACKET['role'][field]
 task=json.loads((ROOT/'Tasks/Task-implement-aether-flow-initialization-plan-2026-10-02--501D818B/task.json').read_text());a=task['orchestration']['assignments']['AETHER-FINAL-PUBLICATION'];assert task['revision']>=229 and a['baseline']==PACKET['baseline'] and a['round']==3 and a['state']=='active' and a['native_id']==PACKET['native_id']
 snap=json.loads((E/'approved-completion-plan102-manifest.json').read_text())['snapshot'];assert sha(ROOT/snap['path'])==snap['sha256']
 for x in OP['accepted_reports']+[OP['accepted_previous_result']]:assert sha(ROOT/x['path'])==x['sha256']
 checkpoint(1,'start');checkpoint(2,'interface')
 s=owner(['show',PLAN]);pr=s['plan'];assert pr['revision']==102 and pr['sha256']==OP['initial_target']['sha256'] and pr['plan_status']=='in_progress'
 dump(OUT/'completion-precondition.json',pr)
 reason='The user explicitly approved completion of PLAN-20261002-D5C7F0CB revision102 at SHA256450100efda19be2544b54dfd8c028743872c3f94f726ed5ae1a19f48d7f656a2 after reviewing its evidence, coverage and preservation. Retain every stated limit and the separate parent Task authority.'
 receipt=owner(['set-status',PLAN,'--expect-revision',str(pr['revision']),'--expect-sha256',pr['sha256'],'--status','completed','--reason',reason,'--confirmed']);dump(OUT/'completion-transition-receipt.json',receipt)
 post=owner(['show',PLAN]);validation=owner(['validate',PLAN]);dump(OUT/'completion-show-receipt.json',{k:v for k,v in post.items() if k!='data'});dump(OUT/'completion-validation.json',validation)
 assert post['plan']['plan_status']=='completed' and post['plan']['revision']==103 and post['plan']['validation_status']=='pass'
 assert post['plan']['projection_status']=='current' and post['plan']['index_status']=='current'
 print(json.dumps(post['plan'],indent=2))
