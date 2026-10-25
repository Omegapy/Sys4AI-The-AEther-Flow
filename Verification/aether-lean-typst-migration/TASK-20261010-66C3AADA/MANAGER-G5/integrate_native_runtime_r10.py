"""Current original native-owner result, with serial observed public events."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
assert state()['revision']==1071
W=BASE.parent/'work/G5-NATIVE/round10';r=json.loads((W/'result.json').read_bytes())
assert ref(W/'result.json')['sha256']=='abf7128a1f78be806a6b8b8de4040735eec45cc3c9d53462d84b5f98474057ef'
inspection=ref(BASE/'native-runtime-r10-final-manager-inspection.json');assert inspection['sha256']=='341fa285c4bc4879896333f1eaf8166ffefd365b2b4cd748b5c39e9a7d6231d3'
terminal=json.loads((BASE/'native-runtime-r10-final-native-observation.json').read_bytes());assert terminal['actual_native_completed'] and terminal['receipt_writer']['exit_code']==0
snapshot=json.loads((BASE/'native-runtime-r10-manager-snapshot-return.json').read_bytes());assert ref(snapshot['path'])==snapshot
pages=json.loads((BASE/'native-runtime-r10-manager-final-digest.json').read_bytes());items=[x for p in pages for x in p['items']];assert len(items)==32 and not pages[-1]['remaining']
changes=[r['source_postimage'],r['profile'],ref(W/'result-leaf.json')]
checks=[inspection,ref(W/'result.json'),ref(W/'final-outer-terminal.json'),r['boundary_qualification'],r['import_qualification'],r['current_reader'],r['trusted_closure'],r['protection'],snapshot]
limits=[
 'Actual eight boundary observations and four qualification import phases are current under the new exact profile. Qualification-only export is not proof and the owner did not consume its writable qualification independently.',
 'All 20 old profiles remain preserved and stale for current execution. Complete unchanged implementation supports prior component attribution, not current proof acceptance.',
 'Typst DNS failure is offline-attempt evidence; actual Lean socket EPERM supports the shared policy. Sampled resource/process limits and bounded Lake ownership remain explicit.',
 'Two caller-preparation failures are preserved; only their exact caller/separator defects were corrected. No production failure, limit increase or reader bypass.',
 'Original publication inputs, PDF/combined qualification, independent target/proof team, pilot/corpus links and all Foundations/later work remain. Full 33 requirements, 34 units and nine papers retained.',
]
criteria=[dict(criterion=x['criterion'],evidence=x['evidence_scope']+' Manager inspected the complete exact result/guide and actual native/pure/terminal evidence, rehashed 318 references with zero mismatch, preserved all original limits and observed the same native completed. This verifies the original engineering mechanism at its assigned boundary; downstream scientific acceptance remains explicit.') for x in r['six_criteria']]
events=[
 ('native-r10-stop','assignment.observe',dict(assignment_id='G5-NATIVE',receipt=terminal['receipt'],changes=changes)),
 ('native-r10-artifact','artifact.register',dict(artifact_id='G5-NATIVE-R10-RESULT',assignment_id='G5-NATIVE',source_path=str((W/'result-leaf.json').relative_to(ROOT)))),
 ('native-r10-snapshot','artifact.register',dict(artifact_id='G5-NATIVE-R10-REVIEW-SNAPSHOT',assignment_id='MANAGER-G5',source_path=snapshot['path'])),
 ('native-r10-result','result.record',dict(result_id='G5-RESULT-NATIVE-R10',assignment_id='G5-NATIVE',acceptance_id=None,baseline=r['baseline']['sha256'],round=10,artifact_ids=['G5-NATIVE-R10-RESULT'],changes=changes,checks=checks,limitations=limits)),
 ('native-r10-verify','subtask.verify',dict(subtask_id='NATIVE-TRUST',baseline=r['baseline']['sha256'],round=10,result_id='G5-RESULT-NATIVE-R10',acceptance_id=None,artifacts=['G5-NATIVE-R10-RESULT','G5-NATIVE-R10-REVIEW-SNAPSHOT'],criteria=criteria,inspection=[inspection,snapshot,ref(W/'result.json'),ref(BASE/'native-runtime-r10-final-native-observation.json')]))]
for label,kind,data in events:owner.validate_event_data(kind,data)
for x in changes+checks:assert (ROOT/x['path']).stat().st_size<=250000
for label,kind,data in events:
    before=state()['revision'];request=keep(label+'-request.json',dict(label=label,kind=kind,data=data,summary='Record the stopped original native owner and current six-criterion engineering qualification.',evidence=[inspection['path']+' SHA256 '+inspection['sha256'],'Actual exact runner-only selection change, single current profile, eight boundary observations and four import phases; current pure readers and preserved history.'],current_summary='Original runtime successor is complete. Native R10 engineering qualification is being integrated; current publication/PDF and scientific owners remain required. Full 33 requirements, 34 units and nine papers preserved.',next_step='After actual integration terminal, track original007/008 engineering completion and activate original010 for its same originating publication-input owner.'))
    p=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),request['path']],capture_output=True,text=True)
    out=keep(label+'-wrapper-return.json',dict(returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,revision_before=before,revision_after=state()['revision']))
    print(json.dumps(dict(event=kind,returncode=p.returncode,revision=state()['revision'],outcome=out)),flush=True)
    assert p.returncode==0,(p.stdout,p.stderr)
    assert state()['revision']==before+1
s=state();v=owner.verified_current(s['orchestration'],'NATIVE-TRUST',s,ROOT,TASKDIR);assert v['result_id']=='G5-RESULT-NATIVE-R10'
rows=[]
for item in items:
    for target in item['message']['targets'] or [None]:
        rows.append(dict(message_id=item['message']['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='NATIVE-TRUST',evidence=[inspection,snapshot],
          reason='Current R10 engineering verification retains the exact 31 historical message versions and their previously inspected component corrections, and adds the current runtime-successor notice. Only the selected runner reference changed; actual new boundary/import/pure evidence supports its affected scope. Old runtime-bound scientific outcomes remain history, with target, delivery, proof, pilot and corpus refresh required. No historical target hash is represented as current installed bytes.'))
assessment=collab('G5-POLICY-NATIVE-TRUST','assess',dict(subtask='NATIVE-TRUST',assessments=rows));ar=keep('native-runtime-r10-manager-assessment.json',assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps(dict(status='verified_native_round10',revision=state()['revision'],assessment=ar,messages=len(items),targets=len(rows))),flush=True)
