from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
def read(r):
 assert ref(r['path'])==r
 return json.loads((ROOT/r['path']).read_bytes())
s=state();assert s['revision']==1454 and s['status']=='open';o=s['orchestration'];a=o['assignments']['G5-NATIVE-DELIVERY'];assert a['state']=='active' and a['round']==10
W=BASE.parent/'work/G5-NATIVE-DELIVERY/reader-r10';rr=ref(W/'result.json');r=read(rr)
ir=ref(BASE/'delivery-reader-r10-final-manager-inspection.json');assert ir['sha256']=='f1fc2c478432b3582f19a760047e6f7b498dfa3f7442032a9e7c21001838e340';i=read(ir)
assert i['status']=='passed_current_engineering_scope' and i['all_four_original_criteria_supported'] and i['result']==rr and i['baseline']==a['baseline'] and not i['mismatches']
assert (ROOT/i['task_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
n=read(i['native_observation']);assert n['actual_native_completed'] and n['writes_stopped'] and not n['remaining_handles'] and n['receipt_writer']['exit_code']==0
assert n['receipt']['result']['agents'][0]['agent_name']==a['native_id'] and set(n['receipt']['result']['agents'][0]['agent_status'])=={'completed'}
snapshot=read(ref(BASE/'delivery-reader-r10-manager-snapshot-return.json'));assert ref(snapshot['path'])==snapshot
aggregate=read(ref(BASE/'delivery-reader-r10-manager-digest.json'));items=aggregate['items'];assert len(items)==10 and aggregate['remaining']==0
assert [x for p in aggregate['actual_pages'] for x in read(p)['items']]==items
reasons={
'formal_reader_applicability_r10':'Exact current R13 adapter transition inspected. R10 public qualification/runtime and retained engineering-record freshness passed with zero native calls. Original R9 profiles and page/source evidence remain exact; new runtime wording means unchanged delivery-r9 only. Distinct current consumer and scientific shared-edition renewals remain separate.',
'four_module_pdf_round9':'Original R9 four-case qualification and actual PDF/all-page observations retain exact profile/runtime/source/terminal applicability. R10 reopens public readers without relabeling those operations; no new profile, runtime or independent consumer result.',
'native_delivery_dependency_round4':'Historical dependency adoption remains attributable. Current isolated adapter change is covered by the R10 finite fingerprint and real public-reader evidence; no old handoff is relabeled as a new native execution.',
'native_delivery_round2':'Original v2 lifecycle and family boundaries remain exact with retained19-case source/test evidence. R10 preserves last-good and no-fallback behavior while renewing only current affected reading.',
'owner_traversal_round3':'Historical measured traversal and adopted owner correction remain evidence with their limits. Current actual admitted1454 reader call completed; no guard/deadline change or repeated timing campaign.',
'pdf_qualification_round5':'Older four-case qualification remains history under its original profile. Current operative R9 qualification was reopened by its public reader in R10; no older profile is treated as current.',
'publication_applicability_round6':'Original publication source correction retains provenance. Current Publication R7 remains verified and unchanged; R10 only reopens exact engineering delivery, with scientific shared editions still affected by formal-record renewal.',
'runtime_pdf_round8':'Original R8 runtime/PDF source binding remains historical. Unchanged current R9 runtime/profile and all104 files are exact under R10 inspection and public reading; no R8-to-R10 native success invented.',
'supervisor_extraction_proposal':'Historical supervisor proposal and adopted implementation remain attributable. Exact delivery/runner/PDF source identities and retained actual terminals support unchanged mechanism applicability; no refactor or fresh qualification requested.',
'delivery_pilot_timing_round3':'Historical pilot deadline finding retains its prior bounded owner disposition. Current35.928-second pure engineering invocation is separate from whole scientific-pilot timing; no new deadline or scientific currentness inference.'}
rows=[]
for x in items:
 mid=x['message']['message_id'];assert read(x['source'])['payload']==x['message']
 for target in x['message']['targets'] or [None]:rows.append({'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'NATIVE-DELIVERY','evidence':[ir],'reason':reasons[mid.split('.')[-1]]})
assert len(rows)==29
assessment={'subtask':'NATIVE-DELIVERY','assessments':rows};assert len((json.dumps(assessment,indent=2)+'\n').encode())<32768
ar=keep('delivery-reader-r10-assessment-payload.json',assessment)
dr=keep('delivery-reader-r10-material-dispositions.json',{'messages':10,'targets':29,'current_assessments':ar,'snapshot':snapshot,'historical_detail':ref(BASE/'delivery-four-module-r9-assessment-payload.json'),'scope':'Nine exact historical source/payloads and one actual R10 notice; original uncertainty and current reader versus native/consumer/science attribution preserved.'})
changes=[i['leaf']];checks=[ir,rr,i['native_observation'],i['terminal'],r['current_inspection'],r['current_invocation'],r['operations'],r['guide'],r['admission'],r['release'],snapshot,dr]
for x in changes+checks:assert set(x)=={'path','sha256'} and ref(x['path'])==x and (ROOT/x['path']).stat().st_size<=250000
assert [x['text'] for x in r['four_criteria']]==o['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
events=[
('stop','assignment.observe',{'assignment_id':'G5-NATIVE-DELIVERY','receipt':n['receipt'],'changes':changes}),
('artifact','artifact.register',{'artifact_id':'G5-NATIVE-DELIVERY-R10-RESULT','assignment_id':'G5-NATIVE-DELIVERY','source_path':i['leaf']['path']}),
('snapshot','artifact.register',{'artifact_id':'G5-NATIVE-DELIVERY-R10-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':snapshot['path']}),
('result','result.record',{'result_id':'G5-RESULT-NATIVE-DELIVERY-R10','assignment_id':'G5-NATIVE-DELIVERY','baseline':a['baseline'],'round':10,'acceptance_id':None,'artifact_ids':['G5-NATIVE-DELIVERY-R10-RESULT'],'changes':changes,'checks':checks,'limitations':r['scope_limits']+[r['attribution'],'Only current own-root evidence changed. No native/render/profile/source/promotion operation; full33/34/ninepaper scope remains.']}),
('verify','subtask.verify',{'subtask_id':'NATIVE-DELIVERY','baseline':a['baseline'],'round':10,'result_id':'G5-RESULT-NATIVE-DELIVERY-R10','acceptance_id':None,'artifacts':['G5-NATIVE-DELIVERY-R10-RESULT','G5-NATIVE-DELIVERY-R10-SNAPSHOT'],'criteria':[{'criterion':x['text'],'evidence':x['evidence_scope']+' Manager exact final inspection307refs/0mismatches, actual original-owner completion and29-target dispositions; no scientific acceptance.'} for x in r['four_criteria']],'inspection':[ir,rr,i['native_observation'],snapshot,dr]})]
for label,kind,data in events:owner.validate_event_data(kind,data)
for k,(label,kind,data) in enumerate(events):
 assert state()['revision']==1454+k
 req=keep('delivery-reader-r10-'+label+'-request.json',{'label':'delivery-reader-r10-'+label,'kind':kind,'data':data,'summary':'Record exact stopped R10 delivery-reader engineering '+label+'.','evidence':[ir['path']+' SHA256 '+ir['sha256'],dr['path']+' SHA256 '+dr['sha256']],'current_summary':'Current engineering reader applicability passed with unchanged native/PDF evidence. Distinct current consumer and original target/scientific/Research renewals remain; original015/full33/34/ninepapers continue.','next_step':'Finish serial current verification and actual material assessment, then same distinct consumer current-input/admission route; preserve unaffected successful evidence.'})
 run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),req['path']],capture_output=True,text=True)
 er=keep('delivery-reader-r10-'+label+'-outer-return.json',{'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr,'revision_before':1454+k,'revision_after':state()['revision']});print(json.dumps({'event':kind,'returncode':run.returncode,'revision':state()['revision'],'outcome':er}),flush=True)
 assert run.returncode==0 and state()['revision']==1455+k
s=state();v=owner.verified_current(s['orchestration'],'NATIVE-DELIVERY',s,ROOT,TASKDIR);assert v['round']==10 and v['result_id']=='G5-RESULT-NATIVE-DELIVERY-R10'
canonical=artifact_ref('G5-NATIVE-DELIVERY-R10-RESULT');assert canonical['sha256']==i['leaf']['sha256'] and (ROOT/canonical['path']).read_bytes()==(ROOT/i['leaf']['path']).read_bytes()
policy=artifact_ref('G5-POLICY-NATIVE-DELIVERY');argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'assess','--payload-file',ar['path']]
run=subprocess.run(argv,capture_output=True,text=True);er=keep('delivery-reader-r10-assessment-execution.json',{'argv':argv,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr});assert run.returncode==0,er
answer=json.loads(run.stdout);assert answer['eligible'] and answer['pending']==[] and answer['assessments']==rows
answerref=keep('delivery-reader-r10-current-assessment.json',answer)
out=keep('delivery-reader-r10-integration.json',{'status':'verified_current_engineering','revision':state()['revision'],'round':10,'result_id':v['result_id'],'canonical_leaf':canonical,'inspection':ir,'material_dispositions':dr,'assessment':answerref,'assessment_execution':er,'current_independent_consumer':False,'current_scientific_acceptance':False,'full_plan_complete':False})
print(json.dumps({'integration':out,'task_revision':state()['revision'],'targets':29}),flush=True)
