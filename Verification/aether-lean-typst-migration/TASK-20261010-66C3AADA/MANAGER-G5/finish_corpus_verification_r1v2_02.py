from operate import *
import time,copy
assert state()['revision']==883
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/r1v2'
def rr(p):return ref(str(p.relative_to(ROOT)))
def keep(name,data):
 p=BASE/name
 with p.open('x') as f:json.dump(data,f,indent=2);f.write('\n')
 return rr(p)
h=json.loads((W/'implementation-handoff.json').read_text());ir=rr(BASE/'corpus-manager-IMPL-r1v2-inspection.json');term=rr(BASE/'corpus-IMPL-r1v2-terminal-observation.json');a=state()['orchestration']['assignments']['G5-CORPUS-IMPL'];inspection=json.loads((ROOT/ir['path']).read_text());sw=rr(BASE/'corpus-manager-IMPL-r1v2-snapshot.json')
failed=rr(BASE/'corpus-manager-IMPL-r1v2-assessment.json');fr=json.loads((ROOT/failed['path']).read_text());assert fr['returncode']!=0 and json.loads(fr['stdout'])['error']=='COLLAB_DECISION'
failure=keep('corpus-manager-assessment-kind-disposition.json',{'failed_actual_assessment':failed,'canonical_boundary':883,'installed_decision_source':rr(ROOT/'.agents/skills/collaborate/scripts/collaboration_decisions.py'),'finding':'The installed decision_current supports synthesis, acceptance, review and verification; result is not a permitted decision kind.','disposition':'Use the actual current accepted synthesis decision G5-ACCEPTANCE-CORPUS-R1-V2 with new performed implementation evidence. Preserve the failed read-only assessment. No future verification, invented decision or Task mutation is claimed.'})
payload=json.loads((BASE/'corpus-manager-IMPL-r1v2-assessment-payload.json').read_text())
for x in payload['assessments']:x['decision_kind']='acceptance';x['decision_id']='G5-ACCEPTANCE-CORPUS-R1-V2'
p=keep('corpus-manager-IMPL-r1v2-assessment-payload02.json',payload);argv=fr['argv'][:-1]+[p['path']];t=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True);assessment=keep('corpus-manager-IMPL-r1v2-assessment02.json',{'argv':argv,'returncode':r.returncode,'duration_seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr});assert r.returncode==0,(r.stdout,r.stderr);v=json.loads(r.stdout);assert v['eligible'] and not v['pending'];print(json.dumps({'assessment':assessment,'eligible':True,'targets':7}),flush=True)
data={'subtask_id':'CORPUS-INVENTORY','baseline':a['baseline'],'round':a['round'],'result_id':'G5-RESULT-CORPUS-R1-V2','acceptance_id':h['acceptance_id'],'artifacts':['G5-CORPUS-IMPL-R1V2-RESULT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']+' Direct manager inspection '+ir['sha256']+'.'} for x in inspection['criteria']],'inspection':[ir,term,rr(W/'implementation-handoff.json'),rr(ROOT/'Research/lean-migration-map.json'),rr(W/'post-publication-validation.json'),assessment,sw,failure,rr(BASE/'corpus-manager-integration-envelope-disposition.json')]}
p=keep('corpus-verify-CORPUS-r1v2-request.json',{'label':'verify-CORPUS-r1v2','kind':'subtask.verify','data':data,'summary':'Verified all three original014 corpus inventory criteria from actual separate implementation and the complete retained current review chain.','evidence':[ir['path']+' SHA256 '+ir['sha256'],'407 exact inspected references; all nine original document rows and sources preserved; no new proof or PDF claim.'],'next_step':'Track original014 completion and original015 activation through the plan owner, retaining full scope.'})
r=subprocess.run([PYTHON,'-B','-u',str(BASE/'corpus_event.py'),p['path']],capture_output=True,text=True);print(r.stdout,r.stderr,flush=True);assert r.returncode==0
