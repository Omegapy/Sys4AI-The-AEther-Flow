import json,hashlib,subprocess,os
from pathlib import Path
ROOT=Path('/Volumes/P-SSD/AngryOwl/Sys4AI')
TARGET=ROOT/'Projects/Sys4AI-The-AEther-Flow'
OUT=TARGET/'Verification/aether-initialization/final-publication'
E=ROOT/'Verification/aether-initialization/manager-g2'
PLAN='PLAN-20261002-D5C7F0CB'
PACKET=json.loads((E/'final-closeout-inputs.json').read_text())
OP=json.loads((E/'final-plan-closeout-operation.json').read_text())
POLICY=next(x for x in PACKET['context'] if x['path'].endswith('/FINAL-CLOSEOUT-POLICY.json'))
AUTH='Direct human "I approve it all" approved the exact named to-implementation-plan closeout proposal c948cdd9e0920a027327f18c3e302c2ffed24c09c98a658c08b118e9fc27a16b, relayed through current parent218 assignment. Record actual implementation only; completion confirmation remains separate.'
BASE=[str(ROOT/'.venv/bin/python'),str(TARGET/'.agents/skills/to-implementation-plan/scripts/plan_state.py'),'--project-root',str(TARGET)]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ref(p):return {'path':str(p.relative_to(ROOT)),'sha256':sha(p)}
def dump(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def call(args,payload=None):
 r=subprocess.run(BASE+args,input=None if payload is None else json.dumps(payload),text=True,capture_output=True)
 try:j=json.loads(r.stdout)
 except Exception:raise RuntimeError((r.returncode,r.stdout,r.stderr))
 if r.returncode!=0 or j['status'] not in ('ok','no_op'):
  dump(OUT/'owner-refusal.json',{'args':args,'returncode':r.returncode,'result':j,'stderr':r.stderr});raise RuntimeError(j)
 return j

def mutate(label,args,payload=None):
 pre=call(['show',PLAN]); pr=pre['plan']; assert pr['plan_status'] in ('ready','in_progress')
 full=args+['--expect-revision',str(pr['revision']),'--expect-sha256',pr['sha256']]
 if payload is not None:full+=['--input','-']
 receipt=call(full,payload)
 dump(OUT/f'owner-{pr["revision"]+1:03d}-{label}.json',{'precondition':pr,'arguments':full,'payload':payload,'receipt':receipt})
 post=call(['show',PLAN]);validation=call(['validate',PLAN])
 assert post['plan']['sha256']==receipt['plan']['sha256']
 assert validation['plan']['validation_status']=='pass',validation
 dump(OUT/f'owner-{post["plan"]["revision"]:03d}-{label}-checked.json',{'post':post['plan'],'validation':validation})
 print(label,post['plan']['revision'],post['plan']['sha256'],flush=True)
 return post

def checkpoint(number,label):
 cmd=[str(ROOT/'.venv/bin/python'),str(ROOT/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(ROOT),'--task-path','Tasks/Task-implement-aether-flow-initialization-plan-2026-10-02--501D818B/task.json','--assignment','AETHER-FINAL-PUBLICATION','--actor','/root/aether_manager_g2/final_publication','--execution','EXEC-AETHER-20261002','--generation','2','--policy-path',POLICY['path'],'--policy-sha256',POLICY['sha256'],'digest','--unread','--items','20']
 r=subprocess.run(cmd,text=True,capture_output=True);assert r.returncode==0,(r.stdout,r.stderr);j=json.loads(r.stdout);dump(OUT/f'closeout-checkpoint-{number}-{label}.json',j);assert j['remaining']==0
 return j
