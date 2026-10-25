from operate import *
import copy,time
assert state()['revision']==880
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/r1v2'
def rr(p):return ref(str(p.relative_to(ROOT)))
def keep(name,data):
 p=BASE/name
 with p.open('x') as f:json.dump(data,f,indent=2);f.write('\n')
 return rr(p)
h=json.loads((W/'implementation-handoff.json').read_text());ir=rr(BASE/'corpus-manager-IMPL-r1v2-inspection.json');term=rr(BASE/'corpus-IMPL-r1v2-terminal-observation.json');receipt=json.loads((ROOT/term['path']).read_text())['receipt'];a=state()['orchestration']['assignments']['G5-CORPUS-IMPL'];criteria=json.loads((ROOT/ir['path']).read_text())['criteria']
args=json.loads((BASE/'corpus-manager-SEN-r1v2-final-checkpoint.json').read_text())['argv'];prefix=args[:args.index('digest')]
def collab(label,more):
 argv=prefix+more;t=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True);refout=keep('corpus-manager-IMPL-r1v2-'+label+'.json',{'argv':argv,'returncode':r.returncode,'duration_seconds':time.monotonic()-t,'stdout':r.stdout,'stderr':r.stderr});assert r.returncode==0,(r.stdout,r.stderr);return json.loads(r.stdout),refout
v,checkpoint=collab('final-checkpoint',['digest','--subtask','CORPUS-INVENTORY','--unread','--items','20']);assert v['remaining']==0 and [i['message']['message_id'] for i in v['items']]==['G5-CORPUS-IMPL.impl_d02_status_r1']
p=keep('corpus-manager-IMPL-r1v2-snapshot-payload.json',{'operation_id':'corpus_implementation_r1v2_manager','selected_ids':['G5-CORPUS-IMPL.impl_d02_status_r1']})
snapshot,sw=collab('snapshot',['snapshot','--payload-file',p['path']])
def event(label,kind,data,summary):
 p=keep('corpus-'+label+'-request.json',{'label':label,'kind':kind,'data':data,'summary':summary,'evidence':[ir['path']+' SHA256 '+ir['sha256'],'Actual current map a1a65a95, all nine old document records retained, 407 exact inspected refs / 27,382,902 bytes.','All three original criteria retained, actual distinct implementer completed, no new proof/native/PDF claim.'],'next_step':'Complete original014 current verification and plan transition, then continue all remaining original units with proper current owner admission.'})
 r=subprocess.run([PYTHON,'-B','-u',str(BASE/'corpus_event.py'),p['path']],capture_output=True,text=True);print(r.stdout,r.stderr,flush=True);assert r.returncode==0
source=str((W/'implementation-handoff.json').relative_to(ROOT))
event('observe-IMPL-r1v2','assignment.observe',{'assignment_id':'G5-CORPUS-IMPL','receipt':receipt,'changes':[rr(W/'implementation-handoff.json'),rr(ROOT/'Research/lean-migration-map.json'),ir,term]},'Observed the actual implementer completed after exact map replacement and preserved terminal evidence.')
event('artifact-IMPL-r1v2','artifact.register',{'artifact_id':'G5-CORPUS-IMPL-R1V2-RESULT','assignment_id':'G5-CORPUS-IMPL','source_path':source},'Registered the exact current implementation handoff without changing accepted scientific leaves.')
checks=[ir,term,rr(W/'post-publication-validation.json'),rr(W/'publication-execution.json'),rr(W/'publication-reopen.json'),rr(W/'final-preservation-observation.json'),checkpoint,sw]
assert all((ROOT/r['path']).stat().st_size<=250000 for r in checks)
event('result-IMPL-r1v2','result.record',{'result_id':'G5-RESULT-CORPUS-R1-V2','assignment_id':'G5-CORPUS-IMPL','acceptance_id':h['acceptance_id'],'baseline':a['baseline'],'round':a['round'],'artifact_ids':['G5-CORPUS-IMPL-R1V2-RESULT'],'changes':[rr(ROOT/'Research/lean-migration-map.json')],'checks':checks,'limitations':[h['read_limits'],'Inventory installation does not establish future theorem proofs, manuscripts, source recovery or nine-paper publication. All original015-034 duties remain required.']},'Recorded actual accepted inventory integration, all scoped checks and preserved failures.')
assert state()['revision']==883
notice=json.loads((ROOT/h['original_notice']['path']).read_text());assessments=[{'message_id':notice['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'result','decision_id':'G5-RESULT-CORPUS-R1-V2','evidence':[ir,rr(W/'implementation-handoff.json'),rr(W/'post-publication-validation.json'),rr(ROOT/'Research/lean-migration-map.json')],'reason':'The genuine same-senior successor corrected exactly six stale mirrors; current accepted implementation independently verified all452 tuples and installed exact reviewed index. Original seven targets and held return remain preserved. This is current manager disposition, not participant reported reading or new proof credit.'} for target in notice['targets']]
p=keep('corpus-manager-IMPL-r1v2-assessment-payload.json',{'subtask':'CORPUS-INVENTORY','assessments':assessments});v,assessment=collab('assessment',['assess','--payload-file',p['path']]);assert v['eligible'] and not v['pending'];print(json.dumps({'current_board_eligible':True,'targets':7}),flush=True)
event('verify-CORPUS-r1v2','subtask.verify',{'subtask_id':'CORPUS-INVENTORY','baseline':a['baseline'],'round':a['round'],'result_id':'G5-RESULT-CORPUS-R1-V2','acceptance_id':h['acceptance_id'],'artifacts':['G5-CORPUS-IMPL-R1V2-RESULT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']+' Direct manager inspection '+ir['sha256']+'.'} for x in criteria],'inspection':[ir,term,rr(W/'implementation-handoff.json'),rr(ROOT/'Research/lean-migration-map.json'),rr(W/'post-publication-validation.json'),assessment,sw]},'Verified all three original014 corpus inventory criteria from the current distinct implementation and complete preserved review chain.')
print(json.dumps({'task_revision':state()['revision'],'verified':'CORPUS-INVENTORY','result':'G5-RESULT-CORPUS-R1-V2'}),flush=True)
