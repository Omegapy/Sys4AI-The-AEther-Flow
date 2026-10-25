from team import *
import time
assert state()['revision']==1022
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round2'
def rr(p):return ref(str(p.relative_to(ROOT)))
def load(p):return json.loads(p.read_bytes())
def keep(name,v):
 p=BASE/name
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return rr(p)
failure=load(BASE/'corpus-manager-IMPL-round2-final-assessment.json');assert failure['returncode']==2 and json.loads(failure['stdout'])=={'error':'COLLAB_DECISION'}
old=load(BASE/'corpus-manager-IMPL-round2-final-assessment-payload.json');new=copy.deepcopy(old)
for a in new['assessments']:
 assert a['decision_kind']=='result' and a['decision_id']=='G5-RESULT-CORPUS-R2'
 a['decision_kind']='acceptance';a['decision_id']='G5-ACCEPTANCE-CORPUS-R2'
 a['reason']=a['reason'].replace('current manager result disposition','current manager acceptance disposition supported by the installed result')
p=keep('corpus-manager-IMPL-round2-final-assessment-payload02.json',new)
argv=failure['argv'][:-1]+[p['path']];t=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True)
assessment=keep('corpus-manager-IMPL-round2-final-assessment02.json',{'argv':argv,'returncode':r.returncode,'seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr,'preserved_rejection':rr(BASE/'corpus-manager-IMPL-round2-final-assessment.json')})
assert r.returncode==0,assessment;v=json.loads(r.stdout);assert v['eligible'] and not v['pending']
ir=rr(BASE/'corpus-manager-IMPL-round2-inspection.json');inspection=load(ROOT/ir['path']);term=rr(BASE/'corpus-IMPL-round2-terminal-observation.json');sw=rr(BASE/'corpus-manager-IMPL-round2-final-snapshot.json');h=load(W/'implementation-handoff.json');a=state()['orchestration']['assignments']['G5-CORPUS-IMPL']
assert a['state']=='completed' and state()['orchestration']['results']['G5-RESULT-CORPUS-R2']['acceptance_id']==h['acceptance_id']
spec=keep('corpus-verify-CORPUS-round2-request.json',{'label':'verify-CORPUS-round2','kind':'subtask.verify','data':{'subtask_id':'CORPUS-INVENTORY','baseline':a['baseline'],'round':a['round'],'result_id':'G5-RESULT-CORPUS-R2','acceptance_id':h['acceptance_id'],'artifacts':['G5-CORPUS-IMPL-R2-RESULT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']+' Direct manager inspection '+ir['sha256']+'.'} for x in inspection['criteria']],'inspection':[ir,term,rr(W/'implementation-handoff.json'),rr(ROOT/'Research/lean-migration-map.json'),rr(W/'post-publication-validation.json'),assessment,sw]},'summary':'Verified all three original014 criteria from the actual accepted round2 map installation, exact current sources and complete retained team history; preserved the unsupported board decision-kind attempt and applied only the current acceptance-bound assessment.','evidence':[ir['path']+' SHA256 '+ir['sha256'],'470 references / 42,652,159 bytes, zero mismatches; no repeated native or scientific validation.'],'next_step':'Observe final helper terminal, then record current Plan original014 completion and original015 activation through supported serial operations.'})
argv=[PYTHON,'-B','-u',str(BASE/'corpus_event.py'),spec['path']];t=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True)
out=keep('corpus-verify-CORPUS-round2-wrapper.json',{'argv':argv,'returncode':r.returncode,'seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr});print(r.stdout,r.stderr,flush=True);assert r.returncode==0,out;assert state()['revision']==1023
print(json.dumps({'task_revision':1023,'assessment':assessment,'verification':out}),flush=True)
