"""One reviewable public-owner integration step per invocation; no blind replay."""
from team import *
import importlib.util,time
component,step=sys.argv[1:]
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work'
config={
 'target':('PROJECTOR-TARGETS','G5-PROJECTOR-TARGETS',8,w/'G5-PROJECTOR-TARGETS/reader-refresh-r8','result.json','result-leaf.json','target-reader-r8-integration-inspection-oct18.json','target_reader_r8_review','limits'),
 'consumer':('DELIVERY-CHECK','G5-DELIVERY-CHECK',4,w/'G5-DELIVERY-CHECK/round4/oct18','result.json','result-leaf.json','consumer-r4-manager-inspection-oct18.json','consumer_reader_r4_review','limitations'),
 'delivery':('NATIVE-DELIVERY','G5-NATIVE-DELIVERY',7,w/'G5-NATIVE-DELIVERY/round7','result-oct18.json','result-leaf-oct18.json','native-delivery-r7-integration-inspection-oct18-v2.json','delivery_reader_r7_review','limitations')}
sid,aid,rd,folder,rname,lname,iname,label,limits_key=config[component]
result=json.loads((folder/rname).read_bytes());s=state();st=s['orchestration']['subtasks'][sid]
assert st['round']==rd and s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['stage']=='active'
leaf=ref(folder/lname);artifact=aid+'-R'+str(rd)+'-RESULT';snapshot_id=aid+'-R'+str(rd)+'-SNAPSHOT';rid='G5-RESULT-'+sid+'-R'+str(rd)
snapshot=ref(BASE/'boards'/sid/'collaboration/snapshots'/(label+'.json'))

def keep(n,d):
 p=BASE/n
 with p.open('x') as f:json.dump(d,f,indent=2);f.write('\n')
 return ref(p)
def event_step(kind,data):
 spec={'label':'integrate-'+component+'-r'+str(rd)+'-'+step+'-oct18','kind':kind,'data':data,'summary':'Record '+sid+' '+step+' from exact current owner handoff and direct manager inspection.','evidence':['All original criteria and exact current/historical evidence inspected; actual native terminal status observed. No duplicate scientific/native/fixture validation.'],'current_summary':'Current target, delivery and distinct consumer refresh integration is in progress. Original proof-team, pilot and corpus current-binding gates remain; all 33 requirements, 34 units and nine papers are preserved.','next_step':'Finish exact current component verification and board dispositions, then resume the originating proof team against current inputs.'}
 source=keep('reader-integration-'+component+'-'+step+'-request-oct18.json',spec)
 p=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/source['path'])]);raise SystemExit(p.returncode)

if step=='observe':
 assert component=='consumer'
 terminal=json.loads((BASE/'consumer-r4-terminal-observation-oct18.json').read_bytes())
 event_step('assignment.observe',{'assignment_id':aid,'receipt':terminal['receipt'],'changes':terminal['changes']})
if step=='prepare-integration':
 assert component=='delivery'
 path=ROOT/'.agents/skills/agent-task/scripts/task_state.py';sys.path.insert(0,str(path.parent));spec=importlib.util.spec_from_file_location('reader_integration_owner',path);owner=importlib.util.module_from_spec(spec);sys.modules[spec.name]=owner;spec.loader.exec_module(owner)
 v=owner.orch.verified_current(s['orchestration'],'DELIVERY-CHECK',s,ROOT,TASKDIR);assert v['result_id']=='G5-RESULT-DELIVERY-CHECK-R4'
 ni=ref(BASE/'native-delivery-r7-manager-inspection-oct18.json');ci=ref(BASE/'consumer-r4-manager-inspection-oct18.json')
 record={'status':'passed','native_owner_inspection':ni,'consumer_inspection':ci,'consumer_result':artifact_ref('G5-DELIVERY-CHECK-R4-RESULT'),'consumer_verification_revision':s['revision'],'native_result':ref(folder/rname),'criteria':[{'criterion':x['requirement'],'evidence':x['disposition']+' Genuine distinct current consumer round4 is now canonically verified with exact runtime binding, write separation and public freshness. Original native/page observations remain historical.'} for x in result['criteria']],'integration':'Original delivery owner and distinct current consumer both passed current pure readers without native production. All four original criteria retain exact implementation/lifecycle/last-good/family gates and original attribution. No scientific pilot or nine-paper acceptance inferred.','limits':result['limitations']}
 print(json.dumps({'integration':keep(iname,record)}),flush=True);raise SystemExit(0)
assert s['orchestration']['assignments'][aid]['state']=='completed'
ir=ref(BASE/iname);inspection=json.loads((ROOT/ir['path']).read_bytes())
if step=='register-result':event_step('artifact.register',{'artifact_id':artifact,'assignment_id':aid,'source_path':leaf['path']})
if step=='register-snapshot':event_step('artifact.register',{'artifact_id':snapshot_id,'assignment_id':'MANAGER-G5','source_path':snapshot['path']})
assert artifact_ref(artifact)['sha256']==leaf['sha256'] and artifact_ref(snapshot_id)['sha256']==snapshot['sha256']
if component=='target':checks=[ir,result['checks'],result['operative_evidence'],ref(BASE/'projector-target-adoption-reader-r8.json')];changes=result['changes']
elif component=='consumer':checks=[ir,result['current_pure_checks'],result['qualification_separation'],result['source_applicability'],result['criterion_record'],result['changed_adapter_relationship']];changes=[leaf]
else:checks=[ir,ref(BASE/'native-delivery-r7-manager-inspection-oct18.json'),result['current_pure_check'],result['preservation'],result['execution']];changes=[leaf]
if step=='record':event_step('result.record',{'result_id':rid,'assignment_id':aid,'acceptance_id':None,'baseline':st['digest'],'round':rd,'artifact_ids':[artifact],'changes':changes,'checks':checks,'limitations':result[limits_key]+['New owned immutable evidence is the performed change; no new native operation or scientific acceptance is claimed.']})
if step=='verify':event_step('subtask.verify',{'subtask_id':sid,'baseline':st['digest'],'round':rd,'result_id':rid,'acceptance_id':None,'artifacts':[artifact,snapshot_id],'criteria':inspection['criteria'],'inspection':[ir]})
assert step=='assess'
d=json.loads((BASE/(label+'-manager-digest.json')).read_bytes());assert d['remaining']==0
rows=[{'message_id':x['message']['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':sid,'evidence':[ir],'reason':'Exact historical finding and remediation preserved; current owner evidence verified. Remaining science and future grants stay separate.'} for x in d['items'] for target in (x['message']['targets'] or [None])]
payload={'subtask':sid,'assessments':rows};inputref=keep('reader-integration-'+component+'-assessment-input-oct18.json',payload);policy=artifact_ref('G5-POLICY-'+sid)
argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'assess','--payload-file',inputref['path']]
p=subprocess.run(argv,capture_output=True,text=True);keep('reader-integration-'+component+'-assessment-execution-oct18.json',{'argv':argv,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr});assert p.returncode==0,(p.stdout,p.stderr)
v=json.loads(p.stdout);assert v['eligible'] and not v['pending'];print(json.dumps({'assessment':keep('reader-integration-'+component+'-assessment-oct18.json',v),'rows':len(rows),'eligible':v['eligible']}),flush=True)
