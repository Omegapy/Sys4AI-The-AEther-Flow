from operate import *
from track_progress import CMD,PLAN,AUTH
import time
assert state()['revision']==884
ir=ref(str((BASE/'corpus-manager-IMPL-r1v2-inspection.json').relative_to(ROOT)));inspection=json.loads((ROOT/ir['path']).read_text());h=inspection['handoff']
P=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
def own(args,payload=None,label=None):
 argv=CMD+args;t=time.monotonic();r=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
 if label:
  with (BASE/('corpus-plan-'+label+'-execution.json')).open('x') as f:json.dump({'argv':argv,'payload':payload,'returncode':r.returncode,'duration_seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr},f,indent=2);f.write('\n')
 if r.returncode:raise RuntimeError(r.stdout+r.stderr)
 d=json.loads(r.stdout);assert d['status']=='ok';return d
p=json.loads(P.read_text());assert p['revision']==253
t=next(t for t in p['tasks'] if t['task_id']=='TASK-014');assert t['status']=='in_progress' and t['acceptance_criteria']==[x['criterion'] for x in inspection['criteria']]
def progress(command,target,data):
 current=json.loads(P.read_text());rev=current['revision'];digest=hashlib.sha256(P.read_bytes()).hexdigest()
 payload={**data,'authority_basis':AUTH};d=own([command,PLAN,target,'--expect-revision',str(rev),'--expect-sha256',digest,'--input','-'],payload,str(rev+1)+'-'+command)
 checked=own(['validate',PLAN],label=str(rev+1)+'-validate');print(json.dumps({'revision':json.loads(P.read_text())['revision'],'command':command,'target':target,'validation':checked.get('plan',{}).get('validation_status',checked.get('status'))}),flush=True)
for i,x in enumerate(inspection['criteria']):
 progress('record-evidence','TASK-014',{'evidence_type':'inspection','result_status':'passed','description':'Criterion: '+x['criterion']+' Planned verification step: '+t['verification_steps'][i],'locator_or_command':h['path']+' SHA256 '+h['sha256']+'; '+ir['path']+' SHA256 '+ir['sha256'],'observed_result':x['evidence']+' Complete originating candidate/review/senior chain remains attributable; actual distinct implementer installed exact current map.','verification_level':'static_checks_passed','observation_source':'agent','summary':'Record original014 criterion '+str(i+1)+' from actual inspected inventory installation.'})
progress('update-task','TASK-014',{'patch':{'status':'completed'},'summary':'All three original014 criteria passed with complete source inventory, individual obligations, current mapped reviews/senior acceptance and actual separate implementation. No future scientific proof or paper publication credit.'})
progress('update-task','TASK-015',{'patch':{'status':'in_progress'},'summary':'Continue original Foundations unit after current corpus inventory verification, preserving all33 requirements/34 units/nine papers and every accepted claim obligation and owner boundary.'})
p=json.loads(P.read_text());print(json.dumps({'task_revision':state()['revision'],'plan_revision':p['revision'],'plan_sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'counts':{status:sum(x['status']==status for x in p['tasks']) for status in ['completed','in_progress','planned']}}),flush=True)
