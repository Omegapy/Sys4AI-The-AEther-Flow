from team import *
import time
assert state()['revision']==1019
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round2'
def rr(p):return ref(str(p.relative_to(ROOT)))
def load(p):return json.loads(p.read_bytes())
def keep(name,v):
 p=BASE/name
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return rr(p)
ir=rr(BASE/'corpus-manager-IMPL-round2-inspection.json');assert ir['sha256']=='5ac2010a3483073a2cba6628f0e3bc5b94ca5289a752c9228efe02815b2d5f56'
inspection=load(ROOT/ir['path']);assert inspection['status']=='passed'
h=load(W/'implementation-handoff.json');term=rr(BASE/'corpus-IMPL-round2-terminal-observation.json');receipt=load(ROOT/term['path'])['receipt']
a=state()['orchestration']['assignments']['G5-CORPUS-IMPL'];assert a['acceptance_id']==h['acceptance_id']=='G5-ACCEPTANCE-CORPUS-R2'
policy=artifact_ref('G5-POLICY-CORPUS-INVENTORY')
prefix=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256']]
def board(label,args):
 argv=prefix+args;t=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
 r=keep('corpus-manager-IMPL-round2-final-'+label+'.json',{'argv':argv,'returncode':p.returncode,'seconds':time.monotonic()-t,'stdout':p.stdout,'stderr':p.stderr})
 assert p.returncode==0,r
 return json.loads(p.stdout),r
v,digest=board('digest',['digest','--subtask','CORPUS-INVENTORY','--items','20']);assert v['remaining']==0 and len(v['items'])==1
notice=v['items'][0]['message'];assert notice['message_id']=='G5-CORPUS-IMPL.impl_d02_status_r1' and notice['version']==1
assert v['items'][0]['source']['sha256']=='49b03e1f2337ebfe1f1fb3bebad95bbd1bd4e84c44dc8e037079e4100041f2ac'
p=keep('corpus-manager-IMPL-round2-final-snapshot-payload.json',{'operation_id':'corpus_impl_round2_final','selected_ids':[notice['message_id']]})
snapshot,sw=board('snapshot',['snapshot','--payload-file',p['path']])
def event(label,kind,data,summary):
 before=state()['revision'];p=keep('corpus-'+label+'-request.json',{'label':label,'kind':kind,'data':data,'summary':summary,'evidence':[ir['path']+' SHA256 '+ir['sha256'],'Manager directly inspected installed map and accepted finite delta; 470 exact references / 42,652,159 bytes, zero mismatches.','All three original criteria, distinct actual completed implementer, both exposure incidents, preserved history and later scientific obligations retained.'],'next_step':'Finish current original014 verification and serial plan transition, then admit the full original015 Foundations workload.'})
 argv=[PYTHON,'-B','-u',str(BASE/'corpus_event.py'),p['path']];t=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True)
 saved=keep('corpus-'+label+'-wrapper.json',{'argv':argv,'returncode':r.returncode,'seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr})
 print(r.stdout,r.stderr,flush=True);assert r.returncode==0,saved;assert state()['revision']==before+1
source=str((W/'implementation-handoff.json').relative_to(ROOT))
event('observe-IMPL-round2','assignment.observe',{'assignment_id':'G5-CORPUS-IMPL','receipt':receipt,'changes':[rr(W/'implementation-handoff.json'),rr(ROOT/'Research/lean-migration-map.json'),ir,term]},'Observed the same implementer actually completed with installed map, successful publication/post-write evidence and all owned processes and writes stopped; separate serializer exit is not fabricated.')
event('artifact-IMPL-round2','artifact.register',{'artifact_id':'G5-CORPUS-IMPL-R2-RESULT','assignment_id':'G5-CORPUS-IMPL','source_path':source},'Registered the exact round2 implementation handoff and its preserved source/provenance limits.')
checks=[ir,term,rr(W/'post-publication-validation.json'),rr(W/'publication-execution.json'),rr(W/'publication-reopen.json'),rr(W/'final-preservation.json'),digest,sw]
assert all((ROOT/r['path']).stat().st_size<=250000 for r in checks)
event('result-IMPL-round2','result.record',{'result_id':'G5-RESULT-CORPUS-R2','assignment_id':'G5-CORPUS-IMPL','acceptance_id':h['acceptance_id'],'baseline':a['baseline'],'round':a['round'],'artifact_ids':['G5-CORPUS-IMPL-R2-RESULT'],'changes':[rr(ROOT/'Research/lean-migration-map.json')],'checks':checks,'limitations':[h['verification']['scope'],h['remaining_scope'],'Raw Task byte capture and public collaboration owner checks are distinctly attributed. Final serializer separate tool exit is unprovided; actual native completed and stopped-write observation retained.']},'Recorded the current exact accepted map integration with all three original inventory criteria and unchanged later mathematical duties.')
assessments=[{'message_id':notice['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'result','decision_id':'G5-RESULT-CORPUS-R2','evidence':[ir,rr(W/'implementation-handoff.json'),rr(W/'post-publication-validation.json'),rr(ROOT/'Research/lean-migration-map.json')],'reason':'Current accepted round2 inventory and actual separate installation preserve the corrected D02 requires_specification disposition in all six historical affected mirrors and check all452 current mirrors plus16 additional consumers. Original seven notice targets and prior correction remain history. This is current manager result disposition, not participant reported reading or new scientific proof.'} for target in notice['targets']]
p=keep('corpus-manager-IMPL-round2-final-assessment-payload.json',{'subtask':'CORPUS-INVENTORY','assessments':assessments});v,assessment=board('assessment',['assess','--payload-file',p['path']]);assert v['eligible'] and not v['pending']
event('verify-CORPUS-round2','subtask.verify',{'subtask_id':'CORPUS-INVENTORY','baseline':a['baseline'],'round':a['round'],'result_id':'G5-RESULT-CORPUS-R2','acceptance_id':h['acceptance_id'],'artifacts':['G5-CORPUS-IMPL-R2-RESULT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']+' Direct manager inspection '+ir['sha256']+'.'} for x in inspection['criteria']],'inspection':[ir,term,rr(W/'implementation-handoff.json'),rr(ROOT/'Research/lean-migration-map.json'),rr(W/'post-publication-validation.json'),assessment,sw]},'Verified every original014 criterion from exact current candidate/review/synthesis acceptance, separate installed map, current source bindings, preserved obligations and attributable manager inspection.')
assert state()['revision']==1023
print(json.dumps({'task_revision':state()['revision'],'verified':'CORPUS-INVENTORY','result':'G5-RESULT-CORPUS-R2'}),flush=True)
