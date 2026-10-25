"""Record the actual stopped R11 engineering result through serial public owner events."""
from team import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

assert state()['revision']==1211 and state()['orchestration']['assignments']['G5-NATIVE']['state']=='completed'
W=BASE.parent/'work/G5-NATIVE/round11';r=json.loads((W/'result.json').read_bytes())
assert ref(W/'result.json')['sha256']=='8873f79fe1d10c4aad85a8f4da543163e102c4433de743d077d08cc3f86a034a'
inspection=ref(BASE/'native-output-r11-final-manager-inspection.json');assert inspection['sha256']=='6fd337da453512979aa2c5e8c1e7f97e18ed39eeed3928add298e74a515165b1'
terminal=json.loads((BASE/'native-output-r11-final-native-observation.json').read_bytes());assert terminal['actual_native_completed'] and terminal['receipt_writer']['exit_code']==0
ready=json.loads((BASE/'native-output-r11-board-integration-readiness.json').read_bytes());snapshot=ready['snapshot'];assert ref(snapshot['path'])==snapshot and ready['messages']==33 and ready['targets']==40
changes=[*r['installed_sources'],r['profile'],ref(W/'result-leaf.json')]
checks=[inspection,ref(W/'result.json'),ref(W/'final-outer-terminal.json'),r['boundary_qualification'],r['import_qualification'],r['current_reader'],r['trusted_closure'],r['protection'],r['focused_tests']['result'],r['human_authority'],snapshot]
limits=[
 'Exact human-authorized decimal2000000000 ceiling is installed and engineering-qualified; all other defaults, numerical protections, exporter/formal semantics remain unchanged.',
 'The original-consumer representative previously blocked COMPLETE export is still pending. Eighteen isolated tests and the qualification-selected probe do not substitute for it or for scientific acceptance.',
 'All21 prior profiles and prior successful/failed records remain exact history. Genuine current reader rejects the R10 profile; actual dependency checks determine later applicability, without stale-evidence relabeling.',
 'Eight boundary observations and four import phases are actual current-profile evidence. Typst DNS is offline-attempt evidence; sampled bounds and host-enforced per-file limit remain distinct.',
 'Read-only manager limits-field and pending-transport caller assumptions were corrected with original failures preserved. No worker/native rerun, new limit or guard recovery authority was used.',
 'Separate four-module runtime repair, actual affected delivery/target/proof/results/corpus consumers and full33requirements/34units/ninepapers remain; Foundations partials stay sealed.',
 'Current R11 native notice was recipient-observed/read. Historical unconfirmed manager transport remains pending and distinct from exact content reading and current40target owner dispositions.'
]
criteria=[dict(criterion=x['criterion'],evidence=x['evidence_scope']+' Manager inspected exact result/guide/source delta/actual terminals and320references, with all21oldprofiles preserved and same native completed. This verifies the assigned engineering mechanism only; representative full export and independent scientific gates remain explicit.') for x in r['six_criteria']]
events=[
 ('native-output-r11-stop','assignment.observe',dict(assignment_id='G5-NATIVE',receipt=terminal['receipt'],changes=changes)),
 ('native-output-r11-artifact','artifact.register',dict(artifact_id='G5-NATIVE-R11-RESULT',assignment_id='G5-NATIVE',source_path=str((W/'result-leaf.json').relative_to(ROOT)))),
 ('native-output-r11-snapshot','artifact.register',dict(artifact_id='G5-NATIVE-R11-REVIEW-SNAPSHOT',assignment_id='MANAGER-G5',source_path=snapshot['path'])),
 ('native-output-r11-result','result.record',dict(result_id='G5-RESULT-NATIVE-R11',assignment_id='G5-NATIVE',acceptance_id=None,baseline=r['baseline']['sha256'],round=11,artifact_ids=['G5-NATIVE-R11-RESULT'],changes=changes,checks=checks,limitations=limits)),
 ('native-output-r11-verify','subtask.verify',dict(subtask_id='NATIVE-TRUST',baseline=r['baseline']['sha256'],round=11,result_id='G5-RESULT-NATIVE-R11',acceptance_id=None,artifacts=['G5-NATIVE-R11-RESULT','G5-NATIVE-R11-REVIEW-SNAPSHOT'],criteria=criteria,inspection=[inspection,snapshot,ref(W/'result.json'),ref(BASE/'native-output-r11-final-native-observation.json')]))]
for _,kind,data in events:owner.validate_event_data(kind,data)
for x in changes+checks:assert ref(x['path'])==x and (ROOT/x['path']).stat().st_size<=250000
# Actual uncommitted-stop retry66647 reachedff574e exit0/Task1211; do not replay it.
events=events[1:]
for label,kind,data in events:
    before=state()['revision']
    req=keep(label+'-request.json',dict(label=label,kind=kind,data=data,summary='Record original native owner stopped and exact human-authorized2b engineering result.',evidence=[inspection['path']+' SHA256 '+inspection['sha256'],'Actual exact2file/newprofile change,18focused passes,8boundary+4import operations and current pure/closure evidence; original-consumer COMPLETE export remains pending.'],current_summary='Native2b ceiling is installed and engineering-qualified. Separate four observed runtime-object gaps precede final affected scientific renewals; full33/34/ninepapers and sealed Foundations retained.',next_step='After actual serial integration/assessment terminal, supported plan007 dependency hold and006 activation, then same original runtime owner exact four-module material handoff. Preserve2b and all other limits.'))
    p=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),req['path']],capture_output=True,text=True)
    out=keep(label+'-wrapper-return.json',dict(returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,revision_before=before,revision_after=state()['revision']))
    print(json.dumps(dict(event=kind,returncode=p.returncode,revision=state()['revision'],outcome=out)),flush=True)
    assert p.returncode==0,(p.stdout,p.stderr)
    assert state()['revision']==before+1
s=state();v=owner.verified_current(s['orchestration'],'NATIVE-TRUST',s,ROOT,TASKDIR);assert v['result_id']=='G5-RESULT-NATIVE-R11'
policy=artifact_ref('G5-POLICY-NATIVE-TRUST');payload=BASE/'native-output-r11-assessment-payload.json'
argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'assess','--payload-file',str(payload.relative_to(ROOT))]
start=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
process=keep('native-output-r11-assessment-execution.json',dict(argv=argv,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,seconds=time.monotonic()-start))
assert p.returncode==0,(p.stdout,p.stderr)
assessment=json.loads(p.stdout);assert assessment['eligible'] and not assessment['pending'] and len(assessment['assessments'])==40
ar=keep('native-output-r11-manager-assessment.json',assessment)
print(json.dumps(dict(status='verified_native_round11_engineering',revision=state()['revision'],assessment=ar,assessment_process=process,representative_complete_export='pending_original_consumer')),flush=True)
