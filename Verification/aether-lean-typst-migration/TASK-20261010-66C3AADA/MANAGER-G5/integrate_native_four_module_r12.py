"""Current original native-owner result, with serial observed public events."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
assert state()['revision']==1238
W=BASE.parent/'work/G5-NATIVE/round12';r=json.loads((W/'result.json').read_bytes())
assert ref(W/'result.json')['sha256']=='cfb89258c2a589da5c9579d8e09220b061253de655cd9035ca3275ec7e7b0f3c'
inspection=ref(BASE/'native-four-module-r12-final-manager-inspection.json');assert inspection['sha256']=='c3c8c9adda3841dfc16bd2dd9d9cb5f00ec669238a5b762b81105a9a8c546271'
terminal=json.loads((BASE/'native-four-module-r12-final-native-observation.json').read_bytes());assert terminal['actual_native_completed'] and terminal['receipt_writer']['exit_code']==0
snapshot=json.loads((BASE/'native-four-module-r12-manager-snapshot-return.json').read_bytes());assert ref(snapshot['path'])==snapshot
pages=json.loads((BASE/'native-four-module-r12-manager-final-digest-with-notice.json').read_bytes());items=[x for p in pages for x in p['items']];assert len(items)==34 and not pages[-1]['remaining']
changes=[r['installed_runner'],r['profile'],ref(W/'result-leaf.json')]
checks=[inspection,ref(W/'result.json'),ref(W/'final-outer-terminal.json'),r['boundary_qualification'],r['import_qualification'],r['current_reader'],r['trusted_closure'],r['protection'],snapshot]
limits=[
 'Actual eight boundary observations and four qualification import phases are current under the new exact profile. Qualification-only export is not proof and the owner did not consume its writable qualification independently.',
 'All 22 old profiles remain preserved as exact history; current reader rejects R11 at native_runtime_selection. The human-authorized decimal 2000000000 ceiling and all other protections remain unchanged. Original-consumer complete export remains pending.',
 'Typst DNS failure is offline-attempt evidence; actual Lean socket EPERM supports the shared policy. Sampled resource/process limits and bounded Lake ownership remain explicit.',
 'The manager historical-source reference assertion and exact correction are preserved. The one R11 runner edge is checked through its exact preimage; all current references remain live checks. No worker rerun, limit change or reader bypass.',
 'Original publication inputs, PDF/combined qualification, independent target/proof team, pilot/corpus links and all Foundations/later work remain. Full 33 requirements, 34 units and nine papers retained.',
]
criteria=[dict(criterion=x['criterion'],evidence=x['evidence_scope']+' Manager inspected the complete exact result/guide and actual native/pure/terminal evidence, rehashed 344 references with zero mismatch, preserved all original limits and observed the same native completed. This verifies the original engineering mechanism at its assigned boundary; downstream scientific acceptance remains explicit.') for x in r['six_criteria']]
events=[
 ('native-r12-stop','assignment.observe',dict(assignment_id='G5-NATIVE',receipt=terminal['receipt'],changes=changes)),
 ('native-r12-artifact','artifact.register',dict(artifact_id='G5-NATIVE-R12-RESULT',assignment_id='G5-NATIVE',source_path=str((W/'result-leaf.json').relative_to(ROOT)))),
 ('native-r12-snapshot','artifact.register',dict(artifact_id='G5-NATIVE-R12-REVIEW-SNAPSHOT',assignment_id='MANAGER-G5',source_path=snapshot['path'])),
 ('native-r12-result','result.record',dict(result_id='G5-RESULT-NATIVE-R12',assignment_id='G5-NATIVE',acceptance_id=None,baseline=r['baseline']['sha256'],round=12,artifact_ids=['G5-NATIVE-R12-RESULT'],changes=changes,checks=checks,limitations=limits)),
 ('native-r12-verify','subtask.verify',dict(subtask_id='NATIVE-TRUST',baseline=r['baseline']['sha256'],round=12,result_id='G5-RESULT-NATIVE-R12',acceptance_id=None,artifacts=['G5-NATIVE-R12-RESULT','G5-NATIVE-R12-REVIEW-SNAPSHOT'],criteria=criteria,inspection=[inspection,snapshot,ref(W/'result.json'),ref(BASE/'native-four-module-r12-final-native-observation.json')]))]
for label,kind,data in events:owner.validate_event_data(kind,data)
for x in changes+checks:assert set(x)=={'path','sha256'} and ref(x['path'])==x and (ROOT/x['path']).stat().st_size<=250000
for label,kind,data in events:
    before=state()['revision'];request=keep(label+'-request.json',dict(label=label,kind=kind,data=data,summary='Record the stopped original native owner and current six-criterion engineering qualification.',evidence=[inspection['path']+' SHA256 '+inspection['sha256'],'Actual exact runner-only selection change, single current profile, eight boundary observations and four import phases; current pure readers and preserved history.'],current_summary='Original runtime successor is complete. Native R12 engineering qualification is being integrated; current publication/PDF and scientific owners remain required. Full 33 requirements, 34 units and nine papers preserved.',next_step='After actual integration terminal, track original007/008 engineering completion and activate original010 for its same originating publication-input owner.'))
    p=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),request['path']],capture_output=True,text=True)
    out=keep(label+'-wrapper-return.json',dict(returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,revision_before=before,revision_after=state()['revision']))
    print(json.dumps(dict(event=kind,returncode=p.returncode,revision=state()['revision'],outcome=out)),flush=True)
    assert p.returncode==0,(p.stdout,p.stderr)
    assert state()['revision']==before+1
s=state();v=owner.verified_current(s['orchestration'],'NATIVE-TRUST',s,ROOT,TASKDIR);assert v['result_id']=='G5-RESULT-NATIVE-R12'
import time
payload=BASE/'native-four-module-r12-assessment-payload02.json'
policy=artifact_ref('G5-POLICY-NATIVE-TRUST')
argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'assess','--payload-file',str(payload.relative_to(ROOT))]
started=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
process=keep('native-four-module-r12-assessment-execution.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-started,stdout=p.stdout,stderr=p.stderr))
assert p.returncode==0,process
assessment=json.loads(p.stdout);assert assessment['eligible'] and not assessment['pending'] and len(assessment['assessments'])==42
assert assessment['assessments']==json.loads(payload.read_bytes())['assessments']
ar=keep('native-four-module-r12-manager-assessment.json',assessment)
print(json.dumps(dict(status='verified_native_round12',revision=state()['revision'],assessment=ar,messages=len(items),targets=42,process=process)),flush=True)
