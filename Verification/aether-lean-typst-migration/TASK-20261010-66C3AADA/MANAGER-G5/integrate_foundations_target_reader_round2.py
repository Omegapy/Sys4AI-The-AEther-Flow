"""Current finite R2 registration, after actual stop and manager adoption."""
from operate import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

def load(r):
    assert ref(r['path'])==r,r
    return json.loads((ROOT/r['path']).read_bytes())

s=state();assert s['revision']==1590 and s['status']=='open'
o=s['orchestration'];assert o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
a=o['assignments']['G5-FOUNDATIONS-TARGETS'];assert a['state']=='completed' and a['round']==2
assert a['native_id']=='/root/migration_manager_g5/foundations_targets'
ir=ref(BASE/'foundations-target-reader-round2-final-manager-inspection.json')
assert ir['sha256']=='b8469816059902be3953f16c3358aeb2c5f9cb5aa6dbb079c19d30a755b29889'
i=load(ir);assert i['status']=='passed_exact_target_preparation_pending_manager_adoption'
ar=ref(BASE/'foundations-target-reader-r2-manager-adoption.json')
assert ar['sha256']=='62f49cb8c276c423b09ab59c48a5ffdfece09edd3ab5eeb3add669f1b64687dd'
ad=load(ar);assert ad['task_revision']==1590 and ad['manager_inspection']==ir and ad['native_calls']==0
assert [(x['component'],x['declaration_kind']) for x in ad['decisions']]==[('logic','theorem'),('logic','mixed_statement'),('decomposition','theorem')]
atr=ref(BASE/'foundations-target-reader-r2-manager-adoption-terminal.json')
assert atr['sha256']=='8ca961adc7a2e8987cd5d10911197170aa94015cce07d6d91913072252ea7d99'
at=load(atr);assert at['adoption']==ar and at['actual_outer']=={'session_id':74167,'launch_chunk':'f52bfc','terminal_chunk':'af7e2c','exit_code':0}
r=load(i['result']);baseline=a['baseline'];assert baseline==i['assignment_baseline']==o['subtasks']['FOUNDATIONS-TARGETS']['digest']
owner.current_subtask(o,'FOUNDATIONS-TARGETS',s,ROOT,TASKDIR)
policy=TASKDIR/'artifacts/orchestration/G5-POLICY-FOUNDATIONS-TARGETS.json'
prefix=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',str(policy.relative_to(ROOT)),'--policy-sha256',ref(policy)['sha256']]
def board(label,argv):
    start=time.monotonic();p=subprocess.run(prefix+argv,capture_output=True,text=True)
    rr=keep('foundations-target-reader-r2-manager-'+label+'-execution.json',{'argv':p.args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'seconds':time.monotonic()-start})
    assert p.returncode==0 and not p.stderr,rr
    return rr,json.loads(p.stdout)

pages=[];items=[];offset=0
while True:
    pr,v=board('digest-'+str(offset),['digest','--subtask','FOUNDATIONS-TARGETS','--items','20','--offset',str(offset)])
    pages.append(pr);items.extend(v['items'])
    if not v['remaining']:break
    assert v['returned']>0;offset+=v['returned']
assert len(items)==v['total'] and items==[], 'Nonempty current discussion requires actual attributable disposition.'
dr=keep('foundations-target-reader-r2-manager-final-digest.json',dict(v,items=items,returned=len(items),remaining=0,offset=0,pages=pages))
pp=keep('foundations-target-reader-r2-manager-pending-payload.json',{'recipient':'MANAGER-G5'})
pr,pending=board('pending',['pending','--payload-file',pp['path']]);assert not pending['requests'] and pending['remaining']==0
sp=keep('foundations-target-reader-r2-manager-snapshot-payload.json',{'operation_id':'foundations_target_reader_r2_verified_preparation','selected_ids':[]})
sr,snapshot=board('snapshot',['snapshot','--payload-file',sp['path']])
assert set(snapshot)=={'path','sha256'} and ref(snapshot['path'])==snapshot
assert snapshot['path'].endswith('/snapshots/foundations_target_reader_r2_verified_preparation.json')
disposition=keep('foundations-target-reader-r2-manager-final-board-disposition.json',{
    'task_revision':1590,'digest':dr,'pending_process':pr,'snapshot_process':sr,'snapshot':snapshot,
    'current_material_threads':[],'inspection':ir,'adoption':ar,'registry_addendum':i['registry_addendum'],
    'source_dispositions':['Actual R2 reader/native outcomes preserve distinct template, independent support and scientific acceptance boundaries.','Exact manager addendum resolves only the model-identity generic prose; Logic remains its actual sole predecessor.','Signature raw-line refusal and Arena memory refusal remain individual obligations; no new cap or mathematical impossibility.'],
    'limits':'Empty board does not erase scientific obligations, prior failures, historical incidents or the full 33/34/nine-paper scope.'})
assert state()['revision']==1590
checks=[ir,i['terminal'],r['assembly_validation'],r['operation_terminals'],r['preservation'],ar,atr,disposition,i['registry_addendum']]
for rr in checks:load(rr);assert (ROOT/rr['path']).stat().st_size<=250000
criteria=[{'criterion':x['criterion'],'evidence':x['disposition']+' Exact manager final inspection, actual stopped owner, genuine current R2 target/trust adoption and final full prescribed/current candidate write exclusions are bound. This is finite preparation, not integrated theorem acceptance or original015 completion.'} for x in r['criteria']]
limits=ad['limitations']+['Manager applicability addendum corrects only the model-identity generic status paragraph; current Logic acceptance and actual later source-write exclusion remain pending.']
events=[
 ('artifact','artifact.register',{'artifact_id':'G5-FOUNDATIONS-TARGETS-R2-RESULT','assignment_id':'G5-FOUNDATIONS-TARGETS','source_path':i['result']['path']}),
 ('snapshot','artifact.register',{'artifact_id':'G5-FOUNDATIONS-TARGETS-R2-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':snapshot['path']}),
 ('adoption','artifact.register',{'artifact_id':'G5-FOUNDATIONS-TARGETS-R2-ADOPTION','assignment_id':'MANAGER-G5','source_path':ar['path']}),
 ('result','result.record',{'result_id':'G5-RESULT-FOUNDATIONS-TARGETS-R2','assignment_id':'G5-FOUNDATIONS-TARGETS','baseline':baseline,'round':2,'acceptance_id':None,'artifact_ids':['G5-FOUNDATIONS-TARGETS-R2-RESULT'],'changes':[r['registry'],r['assembly'],r['canonical_logic_support']],'checks':checks,'limitations':limits}),
 ('verify','subtask.verify',{'subtask_id':'FOUNDATIONS-TARGETS','baseline':baseline,'round':2,'result_id':'G5-RESULT-FOUNDATIONS-TARGETS-R2','acceptance_id':None,'artifacts':['G5-FOUNDATIONS-TARGETS-R2-RESULT','G5-FOUNDATIONS-TARGETS-R2-SNAPSHOT','G5-FOUNDATIONS-TARGETS-R2-ADOPTION'],'criteria':criteria,'inspection':[ir,ar,atr,snapshot,disposition,r['assembly_validation'],r['operation_terminals'],i['registry_addendum']]})]
for _,kind,data in events:owner.validate_event_data(kind,data)
committed=[]
for label,kind,data in events:
    before=state()['revision'];assert before==1590+len(committed)
    if kind=='artifact.register':
        expected={'artifact':i['result'],'snapshot':snapshot,'adoption':ar}[label]
        assert ref(data['source_path'])==expected
    spec={'label':'foundations-target-reader-r2-'+label,'kind':kind,'data':data,
          'summary':'Record current independent Foundations target R2 '+label+' after actual inspection, stop and scoped manager adoption.',
          'evidence':[ir['path']+' SHA256 '+ir['sha256'],ar['path']+' SHA256 '+ar['sha256']],
          'current_summary':'Original015 remains active. Current independent target preparation is being registered; originating scientific acceptance and all remaining 33 requirements, 34 units and nine papers remain.',
          'next_step':'Complete only missing target preparation events; then reconcile the original six-function Foundations current round with retained exact scientific/native history.'}
    request=keep('foundations-target-reader-r2-'+label+'-request.json',spec)
    start=time.monotonic();p=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),request['path']],capture_output=True,text=True)
    rr=keep('foundations-target-reader-r2-'+label+'-outer-return.json',{'argv':p.args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'seconds':time.monotonic()-start})
    print(json.dumps({'operation':label,'returncode':p.returncode,'return_evidence':rr,'task_revision':state()['revision']}),flush=True)
    assert p.returncode==0 and state()['revision']==before+1,rr
    committed.append({'operation':label,'revision':before+1,'return':rr})
current=state();owner.verified_current(current['orchestration'],'FOUNDATIONS-TARGETS',current,ROOT,TASKDIR)
for identity,source in [('G5-FOUNDATIONS-TARGETS-R2-RESULT',i['result']),('G5-FOUNDATIONS-TARGETS-R2-ADOPTION',ar)]:
    canonical=TASKDIR/current['orchestration']['artifacts'][identity]['path']
    assert ref(canonical)['sha256']==source['sha256'] and canonical.read_bytes()==(ROOT/source['path']).read_bytes()
ap=keep('foundations-target-reader-r2-manager-assessment-payload.json',{'subtask':'FOUNDATIONS-TARGETS','assessments':[]})
apr,av=board('assessment',['assess','--payload-file',ap['path']]);assert av['eligible'] and not av['pending']
outcome=keep('foundations-target-reader-r2-canonical-integration.json',{'task_revision':current['revision'],'events':committed,'inspection':ir,'adoption':ar,'snapshot':snapshot,'board_disposition':disposition,'assessment_process':apr,'assessment':av,'verified_current':True,'scope':'Independent preparation only; original015 remains active.'})
print(json.dumps({'outcome':outcome,'task_revision':current['revision']}),flush=True)
