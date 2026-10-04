from pathlib import Path
import json,hashlib,subprocess,sys
R=Path('/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow')
M=R/'Verification/aether-initialization/qualification-manager/closeout'
T=R/'Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json'
PY='/Volumes/P-SSD/AngryOwl/Sys4AI/.venv/bin/python'
ACTOR='/root/aether_manager_g2/qualification'
TASK='TASK-20261002-B64A749D';EXEC='EXEC-AETHER-QUALIFICATION-20261002';MANAGER='AETHER-QUALIFICATION-MANAGER'
def state():return json.loads(T.read_bytes())
def ref(p):
 p=Path(p);p=p if p.is_absolute() else R/p
 return {'path':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(name,value):
 p=M/name;p.write_text(json.dumps(value,indent=2)+'\n');return ref(p)
def event(kind,data,summary):
 s=state();n=s['revision']+1
 payload={'event':{'event_id':f'QUAL-CLOSE-{n:04d}','actor':ACTOR,'execution_id':EXEC,'generation':1,'kind':kind,'data':data},'response':{'work_completed':[summary],'verification_evidence':['Exact current owner gates and attributed version evidence.'],'user_response_summary':summary,'current_summary':summary,'next_step':'Complete authorized administrative revalidation and current child closeout.','blockers':[],'open_questions':[],'relevant_files':[]}}
 save(f'event-{n:04d}-request.json',payload)
 cp=subprocess.run([PY,'-B',str(R/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(R),'--format','json','orchestrate',TASK,'--expected-revision',str(s['revision'])],input=json.dumps(payload),capture_output=True,text=True)
 (M/f'event-{n:04d}.json').write_text(cp.stdout)
 out=json.loads(cp.stdout);print(json.dumps({'event':kind,'status':out['status'],'revision':out.get('revision_after'),'errors':out['errors'],'bytes':T.stat().st_size}))
 if cp.returncode:raise RuntimeError(cp.stdout+cp.stderr)
 return out
def board(policy_id,name):
 ar=state()['orchestration']['artifacts'][policy_id]
 cmd=[PY,'-B',str(R/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(R),'--task-path',str(T.relative_to(R)),'--assignment',MANAGER,'--actor',ACTOR,'--execution',EXEC,'--generation','1','--policy-path',str(T.parent.relative_to(R)/ar['path']),'--policy-sha256',ar['sha256'],'list','--unread','--items','20']
 cp=subprocess.run(cmd,capture_output=True,text=True);(M/name).write_text(cp.stdout)
 d=json.loads(cp.stdout);print(json.dumps({'board':policy_id,'exit':cp.returncode,'result':d}))
 if cp.returncode:raise RuntimeError(cp.stdout+cp.stderr)
 return d
def prepare(aid,revise=False):
 import copy
 s=state();o=s['orchestration'];a=o['assignments'][aid];sid=a['subtask_id'];b=copy.deepcopy(o['subtasks'][sid]['baseline'])
 plan='Implementation_Plans/Plan_aether-flow-initialization-minimal-testing_2026-10-02_D5C7F0CB/plan.json'
 frozen=ref(M/'approved-plan-revision3.json');contract=ref(M/'contract.md');capacity=ref('Verification/aether-initialization/task-capacity-maintenance/result.json')
 if revise:
  b['inputs']=[frozen if x['path']==plan else x for x in b['inputs']]
  if aid=='APP-SESSION':b['inputs']=[ref(x['path']) if x['path']=='.agents/skills/ontology/explorer/assets/manifest.json' else x for x in b['inputs']]
  for x in [frozen,contract,capacity,ref(M/'accepted-historical-repair-context.json')]:
   if x not in b['inputs']:b['inputs'].append(x)
  if aid in ['AETHER-PREPARATION','APP-SESSION']:
   for p in ['Verification/aether-initialization/parent-app-completion/result.json','.agents/skills/ontology/explorer/assets/manifest.json']:
    rr=ref(p)
    if rr not in b['inputs']:b['inputs'].append(rr)
  for p in [str(M.relative_to(R)),'Verification/aether-initialization/task-capacity-maintenance','Verification/aether-initialization/parent-app-completion']:
   if p not in b['reads']:b['reads'].append(p)
  b['authority']+=' Administrative closeout now permits evidence-only revalidation of unchanged scientific work and attributed accepted parent app evidence under the frozen approved plan; no new scientific/runtime work.'
  event('subtask.revise',{'subtask_id':sid,'baseline':b,'reason':'Freeze byte-identical approved plan3 separately from parent-owned live plan bookkeeping; refresh only administrative dependency/provider/package evidence.'},'Revised '+sid+' for evidence-only closeout; scientific criteria and original results retained.')
 s=state();o=s['orchestration'];st=o['subtasks'][sid]
 cat=M/(aid+'-catalog.json');cp=subprocess.run([PY,'-B',str(R/'.agents/skills/manage-subagent-roles/scripts/role_catalog.py'),'--repo-root',str(R),'list','--format','json'],capture_output=True,text=True);cat.write_text(cp.stdout)
 if cp.returncode:raise RuntimeError(cp.stdout+cp.stderr)
 catalog=json.loads(cp.stdout);role=copy.deepcopy(a['role']);rr=next(x for x in catalog['valid_roles'] if x['name']==role['name'])
 for k,q in [('agents_sha256','agents_sha256'),('role_sha256','role_sha256')]:assert rr[q]==role[k]
 role['catalog']=ref(cat)
 context=[x for x in a['context'] if x['path']!=plan and '/baseline_' not in x['path']]
 if aid=='APP-SESSION':context=[ref(x['path']) if x['path']=='.agents/skills/ontology/explorer/assets/manifest.json' else x for x in context]
 base=ref(T.parent/('artifacts/orchestration/baseline_'+st['digest']+'.json'))
 for x in [base,*st['baseline']['inputs']]:
  if x not in context:context.append(x)
 # Reviewer/senior/implementer current dependencies added by caller after canonical decisions.
 fit=copy.deepcopy(a['fit']);work=[p for p in fit['writes'] if '/work/'+aid in p];assert len(work)==1
 fit['writes']=work;fit['objective']='Revalidate original '+sid+' evidence under administrative closeout without repeating scientific or runtime work.'
 fit['deliverable']=work[0]+'/closeout-revalidation.json with exact original evidence, current inputs, attribution and four checkpoints.'
 fit['stop']='Return bounded current attestation or exact defect, then stop.'
 fit['authority']='Evidence-only original-owner revalidation under current approved closeout; no source/code/Task/plan/build/session/install changes.'
 for p in st['baseline']['reads']:
  if p not in fit['reads']:fit['reads'].append(p)
 runtime=copy.deepcopy(a['runtime']);runtime['available_slots']=1
 runtime['evidence']=[ref('Verification/aether-initialization/qualification-bootstrap/native-capability.json'),ref(M/('event-'+str(next(e['revision'] for e in reversed(o['events']) if e['kind']=='assignment.observe')).zfill(4)+'-request.json'))]
 payload={'assignment_id':aid,'role':role,'fit':fit,'runtime':runtime,'context':context,'receipt':{'tool':'collaboration.send_message','native_id':a['native_id'],'artifact_sha256s':sorted({x['sha256'] for x in context}),'evidence':'Exact closeout packet path/hash and complete current context digest set sent nonwaking to the same original native handle before assignment.inputs.'},'reason':'Current original-owner administrative revalidation; original science unchanged.'}
 p=save(aid+'-inputs.json',payload)
 print(json.dumps({'prepared':aid,'input_packet':p,'baseline':st['digest'],'round':st['round'],'native_id':a['native_id'],'write_scope':work}))
 return p
def board_op(policy_id,op,payload,stem):
 ar=state()['orchestration']['artifacts'][policy_id];p=save(stem+'-payload.json',payload)
 cmd=[PY,'-B',str(R/'.agents/skills/collaborate/scripts/collaborate.py'),'--project-root',str(R),'--task-path',str(T.relative_to(R)),'--assignment',MANAGER,'--actor',ACTOR,'--execution',EXEC,'--generation','1','--policy-path',str(T.parent.relative_to(R)/ar['path']),'--policy-sha256',ar['sha256'],op,'--payload-file',p['path']]
 cp=subprocess.run(cmd,capture_output=True,text=True);(M/(stem+'.json')).write_text(cp.stdout);out=json.loads(cp.stdout)
 print(json.dumps({'board':op,'exit':cp.returncode,'result':out}))
 if cp.returncode:raise RuntimeError(cp.stdout+cp.stderr)
 return out
