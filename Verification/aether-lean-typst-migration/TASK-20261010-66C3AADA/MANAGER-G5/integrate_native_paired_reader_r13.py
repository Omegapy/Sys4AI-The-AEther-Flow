"""Five serial original-owner events, then current exact material assessment."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
def keep(name,x):
    p=BASE/name
    with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
    return ref(p)
s=state();assert s['revision']==1446 and s['status']=='open'
o=s['orchestration'];a=o['assignments']['G5-NATIVE'];assert a['state']=='active' and a['round']==13
W=BASE.parent/'work/G5-NATIVE/paired-reader-install-r13'
rr=ref(W/'result.json');assert rr['sha256']=='588835eadb20132b803f2a6158a35a91c0b1d14cc664489f117f220f57813e8c'
r=json.loads((ROOT/rr['path']).read_bytes())
ir=ref(BASE/'native-paired-reader-install-r13-final-manager-inspection.json');assert ir['sha256']=='1159d0139c1e2486e5555bbd38dd663f059852863aa34a504e0f76ae9b650cd6'
ins=json.loads((ROOT/ir['path']).read_bytes());assert ins['status']=='passed_current_installed_engineering_scope' and ins['all_six_original_engineering_criteria_supported']
assert (ROOT/ins['task_snapshot']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
nr=ref(BASE/'native-paired-reader-install-r13-final-native-observation.json');n=json.loads((ROOT/nr['path']).read_bytes());assert n['actual_native_completed'] and n['receipt_writer']['exit_code']==0 and not n['remaining_handles'] and n['writes_stopped']
assert n['receipt']['result']['agents'][0]['agent_name']==a['native_id'] and set(n['receipt']['result']['agents'][0]['agent_status'])=={'completed'}
snapshot=json.loads((BASE/'native-paired-reader-install-r13-manager-snapshot-return.json').read_bytes());assert ref(snapshot['path'])==snapshot
dispositions=ref(BASE/'native-paired-reader-install-r13-material-dispositions.json');d=json.loads((ROOT/dispositions['path']).read_bytes());assert d['messages']==37 and d['exact_targets']==45
assessment=json.loads((ROOT/d['current_assessments']['path']).read_bytes());assert len(assessment['assessments'])==45
items=[x for p in json.loads((BASE/'native-paired-reader-install-r13-manager-final-digest.json').read_bytes()) for x in p['items']]
key=lambda mid,target:(mid,None,None) if target is None else (mid,target['path'],target['sha256'])
assert {key(x['message_id'],x['target']) for x in assessment['assessments']}=={key(x['message']['message_id'],t) for x in items for t in x['message']['targets'] or [None]}
assert [x['text'] for x in r['criteria']]==o['subtasks']['NATIVE-TRUST']['baseline']['criteria']
changes=[r['installed'],ref(W/'result-leaf.json')]
checks=[ir,rr,ref(W/'final-terminal.json'),r['tests'],r['tests_observation'],r['install'],r['install_observation'],r['preservation'],r['retained_applicability'],r['operation'],r['release'],snapshot,dispositions,ref(BASE/'native-paired-reader-install-r13-operation-inspection.json')]
for x in changes+checks:
    assert set(x)=={'path','sha256'} and ref(x['path'])==x and (ROOT/x['path']).stat().st_size<=250000
limits=[
    'One exact installed formal reader file changed; all23 profiles, runner/exporter/runtime, source/test/schema bytes and original numeric limits are preserved. R12 boundary/import observations retain exact source applicability, not a fabricated R13 native rerun or whole old-handoff currency.',
    'Actual guarded installation and14 installed tests passed;12 semantic outcomes equal retained staged candidate. Complete staged Logic/Decomposition pairs are attributable same-byte evidence, not repeated installed public acceptance. Full public-record runtime remains unobserved.',
    'Old environment correctly fails changed_reference at the strict exact-reference gate. Original Foundations/projector target, manager trust/approval, separate implementer/reviewer and public consumer renewals remain necessary.',
    'Scientific pilot and canonical Research bind the affected formal record; the incomplete-note shares its scientific edition. Retain unchanged source/native/render evidence honestly and renew only actually affected consumers through original owners.',
    'All prior failures, preliminary installer and narrow corrections are preserved. No rollback, new native/profile, cap/guard change, Git or external publication. Original33requirements/34units/ninepapers and full Foundations/later scope remain.',
]
criteria=[{'criterion':x['text'],'evidence':x['engineering_disposition']+' Manager inspected exact result/applicability/source/test/terminal evidence and238 exact references, observed actual native completion, and prepared37-message/45-target dispositions. This is the original engineering mechanism boundary; independent mathematical/current public acceptance remains separate.'} for x in r['criteria']]
events=[
    ('native-paired-reader-r13-stop','assignment.observe',{'assignment_id':'G5-NATIVE','receipt':n['receipt'],'changes':changes}),
    ('native-paired-reader-r13-artifact','artifact.register',{'artifact_id':'G5-NATIVE-R13-RESULT','assignment_id':'G5-NATIVE','source_path':str((W/'result-leaf.json').relative_to(ROOT))}),
    ('native-paired-reader-r13-snapshot','artifact.register',{'artifact_id':'G5-NATIVE-R13-REVIEW-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':snapshot['path']}),
    ('native-paired-reader-r13-result','result.record',{'result_id':'G5-RESULT-NATIVE-R13','assignment_id':'G5-NATIVE','acceptance_id':None,'baseline':r['baseline']['sha256'],'round':13,'artifact_ids':['G5-NATIVE-R13-RESULT'],'changes':changes,'checks':checks,'limitations':limits}),
    ('native-paired-reader-r13-verify','subtask.verify',{'subtask_id':'NATIVE-TRUST','baseline':r['baseline']['sha256'],'round':13,'result_id':'G5-RESULT-NATIVE-R13','acceptance_id':None,'artifacts':['G5-NATIVE-R13-RESULT','G5-NATIVE-R13-REVIEW-SNAPSHOT'],'criteria':criteria,'inspection':[ir,snapshot,rr,nr,dispositions]})]
for label,kind,data in events:owner.validate_event_data(kind,data)
for index,(label,kind,data) in enumerate(events):
    assert state()['revision']==1446+index
    req=keep(label+'-request.json',{'label':label,'kind':kind,'data':data,'summary':'Record exact stopped R13 installed reader and original six-criterion engineering verification.','evidence':[ir['path']+' SHA256 '+ir['sha256'],dispositions['path']+' SHA256 '+dispositions['sha256']],'current_summary':'Exact compact reader installed;14 tests and retained complete pairs support bounded engineering acceptance. Current target/review/public/Research renewals and full33/34/ninepaper scope remain.','next_step':'After actual current R13 verification and material assessment, resume affected original owners in dependency order with current-round evidence, preserving unchanged successful native/source/render work.'})
    run=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),str(ROOT/req['path'])],capture_output=True,text=True)
    record=keep(label+'-wrapper-return.json',{'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr,'revision_before':1446+index,'revision_after':state()['revision']})
    print(json.dumps({'event':kind,'returncode':run.returncode,'revision':state()['revision'],'outcome':record}),flush=True)
    assert run.returncode==0 and state()['revision']==1447+index
s=state();v=owner.verified_current(s['orchestration'],'NATIVE-TRUST',s,ROOT,TASKDIR);assert v['result_id']=='G5-RESULT-NATIVE-R13' and v['round']==13
assert artifact_ref('G5-NATIVE-R13-RESULT')['sha256']==ref(W/'result-leaf.json')['sha256']
policy=artifact_ref('G5-POLICY-NATIVE-TRUST');argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'assess','--payload-file',d['current_assessments']['path']]
run=subprocess.run(argv,capture_output=True,text=True)
execution=keep('native-paired-reader-install-r13-assessment-execution.json',{'argv':argv,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
assert run.returncode==0,execution
result=json.loads(run.stdout);assert result['eligible'] and not result['pending'] and result['assessments']==assessment['assessments']
ar=keep('native-paired-reader-install-r13-current-assessment.json',result)
record=keep('native-paired-reader-install-r13-integration.json',{'status':'verified_current_installed_engineering','revision':state()['revision'],'result_id':v['result_id'],'round':13,'canonical_leaf':artifact_ref('G5-NATIVE-R13-RESULT'),'assessment':ar,'assessment_execution':execution,'inspection':ir,'material_dispositions':dispositions,'installed':r['installed'],'current_scientific_acceptance':False,'full_plan_complete':False})
print(json.dumps({'integration':record,'revision':state()['revision'],'targets':45}),flush=True)
