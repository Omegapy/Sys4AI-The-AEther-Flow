from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
def read(r):
 assert ref(r['path'])==r
 return json.loads((ROOT/r['path']).read_bytes())
s=state();assert s['revision']==1462 and s['status']=='open';o=s['orchestration'];a=o['assignments']['G5-DELIVERY-CHECK'];assert a['state']=='active' and a['round']==7
W=BASE.parent/'work/G5-DELIVERY-CHECK/reader-r7';rr=ref(W/'result.json');r=read(rr)
ir=ref(BASE/'consumer-reader-r7-final-manager-inspection.json');assert ir['sha256']=='95d34e2e156559908698f84f336c161c656bf9508df4b2c782adae5955c1253c';i=read(ir)
assert i['status']=='passed_current_engineering_scope' and i['all_three_original_criteria_supported'] and i['result']==rr and i['baseline']==a['baseline'] and not i['mismatches']
assert (ROOT/i['task_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
n=read(i['native_observation']);assert n['actual_native_completed'] and n['writes_stopped'] and not n['remaining_handles'] and n['receipt_writer']['exit_code']==0
assert n['receipt']['result']['agents'][0]['agent_name']==a['native_id'] and set(n['receipt']['result']['agents'][0]['agent_status'])=={'completed'}
criteria=read(r['criteria']);assert [x['criterion'] for x in criteria['criteria']]==o['subtasks']['DELIVERY-CHECK']['baseline']['criteria'] and criteria['all_three_supported']
snapshot=read(ref(BASE/'consumer-reader-r7-manager-snapshot-return.json'));assert ref(snapshot['path'])==snapshot
aggregate=read(ref(BASE/'consumer-reader-r7-manager-final-digest.json'));items=aggregate['items'];assert len(items)==6 and aggregate['remaining']==0
assert [x for p in aggregate['actual_pages'] for x in read(p)['items']]==items
reasons={
'engineeringdelivery01':'Original engineering delivery remains attributable to its own native build/page/promotion observations. Current R7 independent admission/nonoverlap and public freshness preserve current selected R6 edition; no old guard/source target is relabeled as its present bytes.',
'consumer_four_module_r6_observed_handoff':'Exact original R6 three native operations, sole-page review, promotion and source/terminal evidence remain unchanged and current-applicable through the real R7 public freshness call. Current R7 lease is separate from R6 producer provenance; the earlier pending COMPLETE-export wording remains historical.',
'consumer_r2_observed_handoff':'Original R2 actual qualified engineering delivery retains history and source punctuation limits. Current selected edition is R6 and current observation R7, with exact present runtime and independent grant; no old runtime qualification counted anew.',
'consumer_r3_observed_handoff':'Original bibliography-correction applicability and zero-native reader observation remain history. R7 independently inspects its own complete R6 edition and excludes no scientific shared edition by analogy; current source/pointer checks are explicit.',
'consumer_runtime_r5_observed_handoff':'Original R5 current-runtime build and all-page observation remain their actual predecessor scope. R7 retains exact current R6 native/profile/source/page evidence and public currentness, not an inferred new build or pilot calibration.',
'consumer_reader_r7_observed_handoff':'Current same distinct owner passed genuine1462 admission,60 trusted path exclusions, actual runtime and one public freshness call with no native attempt. Complete engineering edition has no scientific sibling. All3criteria and preservation verified; source/profile/caps unchanged and all scientific/full-plan duties remain.'}
rows=[]
for x in items:
 mid=x['message']['message_id'];assert read(x['source'])['payload']==x['message']
 for target in x['message']['targets'] or [None]:rows.append({'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'DELIVERY-CHECK','evidence':[ir],'reason':reasons[mid.split('.')[-1]]})
assert len(rows)==13;assess={'subtask':'DELIVERY-CHECK','assessments':rows};assert len((json.dumps(assess,indent=2)+'\n').encode())<32768
ar=keep('consumer-reader-r7-assessment-payload.json',assess)
dr=keep('consumer-reader-r7-material-dispositions.json',{'messages':6,'targets':13,'current_assessments':ar,'snapshot':snapshot,'manager_notice':ref(BASE/'boards/DELIVERY-CHECK/collaboration/messages/consumer_reader_r7_observed_handoff.json'),'notification_attempt':ref(BASE/'consumer-reader-r7-manager-notice-attempt-return.json'),'scope':'Five historical exact versions plus attributable current manager handoff; actual new native send was non-waking and empty return not treated as confirmed reading. No unresolved scientific decision or target waiver.'})
changes=[i['leaf']];checks=[ir,rr,i['terminal'],i['native_observation'],r['criteria'],r['current_admission'],r['qualification_separation'],r['qualified_runtime'],r['public_freshness'],r['source_applicability'],r['preservation'],r['operation_terminals'],r['returned_current_record_capture'],snapshot,dr]
for x in changes+checks:assert set(x)=={'path','sha256'} and ref(x['path'])==x and (ROOT/x['path']).stat().st_size<=250000
events=[
('stop','assignment.observe',{'assignment_id':'G5-DELIVERY-CHECK','receipt':n['receipt'],'changes':changes}),
('artifact','artifact.register',{'artifact_id':'G5-DELIVERY-CHECK-R7-RESULT','assignment_id':'G5-DELIVERY-CHECK','source_path':i['leaf']['path']}),
('snapshot','artifact.register',{'artifact_id':'G5-DELIVERY-CHECK-R7-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':snapshot['path']}),
('result','result.record',{'result_id':'G5-RESULT-DELIVERY-CHECK-R7','assignment_id':'G5-DELIVERY-CHECK','baseline':a['baseline'],'round':7,'acceptance_id':None,'artifact_ids':['G5-DELIVERY-CHECK-R7-RESULT'],'changes':changes,'checks':checks,'limitations':r['known_limitations']}),
('verify','subtask.verify',{'subtask_id':'DELIVERY-CHECK','baseline':a['baseline'],'round':7,'result_id':'G5-RESULT-DELIVERY-CHECK-R7','acceptance_id':None,'artifacts':['G5-DELIVERY-CHECK-R7-RESULT','G5-DELIVERY-CHECK-R7-SNAPSHOT'],'criteria':[{'criterion':x['criterion'],'evidence':x['explanation']+' Manager inspected417 exact references/current call/actual owner and writer terminals; R6 native and all-page observations retain original attribution.13 current target dispositions; no scientific acceptance.'} for x in criteria['criteria']],'inspection':[ir,rr,i['native_observation'],snapshot,dr]})]
for label,kind,data in events:owner.validate_event_data(kind,data)
for k,(label,kind,data) in enumerate(events):
 assert state()['revision']==1462+k
 req=keep('consumer-reader-r7-'+label+'-request.json',{'label':'consumer-reader-r7-'+label,'kind':kind,'data':data,'summary':'Record exact same independent consumer R7 '+label+' under original three criteria.','evidence':[ir['path']+' SHA256 '+ir['sha256'],dr['path']+' SHA256 '+dr['sha256']],'current_summary':'Independent engineering delivery currentness passed with exact retained actual R6 native/page evidence. Scientific target/public/Research renewals and original015/full33/34/ninepapers remain.','next_step':'Finish current consumer verification/attributable material assessment, then same independent projector target renewal and original scientific team under normal current-input gates.'})
 run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),req['path']],capture_output=True,text=True)
 er=keep('consumer-reader-r7-'+label+'-outer-return.json',{'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr,'revision_before':1462+k,'revision_after':state()['revision']});print(json.dumps({'event':kind,'returncode':run.returncode,'revision':state()['revision'],'outcome':er}),flush=True)
 assert run.returncode==0 and state()['revision']==1463+k
s=state();v=owner.verified_current(s['orchestration'],'DELIVERY-CHECK',s,ROOT,TASKDIR);assert v['round']==7 and v['result_id']=='G5-RESULT-DELIVERY-CHECK-R7'
canonical=artifact_ref('G5-DELIVERY-CHECK-R7-RESULT');assert canonical['sha256']==i['leaf']['sha256'] and (ROOT/canonical['path']).read_bytes()==(ROOT/i['leaf']['path']).read_bytes()
policy=artifact_ref('G5-POLICY-DELIVERY-CHECK');argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'assess','--payload-file',ar['path']]
run=subprocess.run(argv,capture_output=True,text=True);er=keep('consumer-reader-r7-assessment-execution.json',{'argv':argv,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr});assert run.returncode==0,er
answer=json.loads(run.stdout);assert answer['eligible'] and answer['pending']==[] and answer['assessments']==rows
answerref=keep('consumer-reader-r7-current-assessment.json',answer)
out=keep('consumer-reader-r7-integration.json',{'status':'verified_current_independent_engineering','revision':state()['revision'],'round':7,'result_id':v['result_id'],'canonical_leaf':canonical,'inspection':ir,'material_dispositions':dr,'assessment':answerref,'assessment_execution':er,'current_accepted_record':r['accepted_record'],'current_pointer':r['current_pointer'],'current_scientific_acceptance':False,'full_plan_complete':False})
print(json.dumps({'integration':out,'task_revision':state()['revision'],'targets':13}),flush=True)
