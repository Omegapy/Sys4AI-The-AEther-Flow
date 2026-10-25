"""Serial public owner events for the genuinely stopped runtime successor."""
from team import *

def keep(name, value):
    p=BASE/name
    with p.open('x') as f: json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

assert state()['revision']==1063
W=BASE.parent/'work/G5-RUNTIME/dependency-runtime-v5'
r=json.loads((W/'result.json').read_bytes())
inspection=ref(BASE/'runtime-dependency-round6-final-manager-inspection.json')
assert inspection['sha256']=='7a896c954103563bf7c2c8af563405cc6bdcf80979ec6ea0302824b79707ab15'
terminal=json.loads((BASE/'runtime-dependency-round6-final-native-observation.json').read_bytes())
assert terminal['actual_native_completed'] and terminal['owner_final_writer_observation']['exit_code']==0
snapshot=ref(BASE/'boards/RUNTIME/collaboration/snapshots/runtime_round6_final.json')
assert snapshot['sha256']=='e380f4212e506eb0f8aa0b15be3416bbc0bbe2e8aa69d826fc800ecc4ea8978b'
pages=json.loads((BASE/'runtime-dependency-round6-manager-final-digest.json').read_bytes())
assert len(pages)==1 and pages[0]['remaining']==0 and pages[0]['items']==[]
baseline=state()['orchestration']['subtasks']['RUNTIME']['digest']
assert baseline=='34749adbeaf7c9b4be40a43bc23c9d289e8948b88db90357acd9cd3e817b45f8'
changes=[ref(W/'installed-change-manifest.json'),ref(W/'result-leaf.json')]
checks=[inspection,ref(BASE/'runtime-dependency-round6-final-native-observation.json'),ref(W/'final-terminal-preservation-receipt.json'),
        ref(W/'result.json'),r['actual_adoption'],r['actual_adoption_terminal'],r['actual_compatibility'],r['actual_compatibility_terminal'],r['current_applicability'],snapshot]
assert all((ROOT/x['path']).stat().st_size<=250000 for x in changes+checks)
criteria=[dict(criterion=x['criterion'],evidence=x['disposition']+' Manager reopened the complete selected result and inspected its substantive sources/operations; exact final closure checked 311 references with zero mismatches and observed actual owner/native completion. Large inventories are linked by bounded evidence; genuine installed and compatibility observations retain their own scope.') for x in r['criteria']]
limits=[
 'Runtime provisioning and the two actual offline imports are verified. Native confinement/import qualification and PDF/delivery consumer qualification are pending their original owners.',
 'Prepared selection historical pending strings remain immutable; the actual adoption/compatibility receipts provide current runtime evidence externally. No old native pass is relabeled.',
 'The manager rehashed bounded final evidence and stage references, not the entire installed cache or all library files again. Genuine publisher and compatibility integrity observations remain attributable.',
 'Original scientific target/proof-team/pilot/corpus refresh and Foundations six-role work remain mandatory. All 33 requirements, 34 units and nine papers remain in scope.',
 'Child learning proposals are retained for scoped manager completion review; no shared/global memory publication occurred.',
]
events=[
 ('runtime-r6-stop','assignment.observe',dict(assignment_id='G5-RUNTIME',receipt=terminal['receipt'],changes=changes)),
 ('runtime-r6-artifact','artifact.register',dict(artifact_id='G5-RUNTIME-R6-RESULT',assignment_id='G5-RUNTIME',source_path=str((W/'result-leaf.json').relative_to(ROOT)))),
 ('runtime-r6-snapshot','artifact.register',dict(artifact_id='G5-RUNTIME-R6-REVIEW-SNAPSHOT',assignment_id='MANAGER-G5',source_path=snapshot['path'])),
 ('runtime-r6-result','result.record',dict(result_id='G5-RESULT-RUNTIME-R6',assignment_id='G5-RUNTIME',acceptance_id=None,baseline=baseline,round=6,artifact_ids=['G5-RUNTIME-R6-RESULT'],changes=changes,checks=checks,limitations=limits)),
 ('runtime-r6-verify','subtask.verify',dict(subtask_id='RUNTIME',baseline=baseline,round=6,result_id='G5-RESULT-RUNTIME-R6',acceptance_id=None,artifacts=['G5-RUNTIME-R6-RESULT','G5-RUNTIME-R6-REVIEW-SNAPSHOT'],criteria=criteria,inspection=[inspection,snapshot,ref(W/'result.json'),ref(W/'final-terminal-preservation-receipt.json')]))]
receipts=[]
for label,kind,data in events:
    before=state()['revision']
    request=keep(label+'-request.json',dict(label=label,kind=kind,data=data,
      summary='Record the actual stopped runtime successor and current three-criterion verification through the original owner.',
      evidence=[inspection['path']+' SHA256 '+inspection['sha256'],'Exact installed closure and both required offline imports passed; original version/provenance, exclusions and Python preservation criteria remain complete at the runtime boundary.'],
      current_summary='Original runtime unit 006 successor is installed and verified at its runtime boundary. Affected native/PDF qualification and scientific consumers remain pending. Full 33 requirements, 34 units and nine papers are preserved.',
      next_step='After actual integration terminal, complete original006 plan tracking and activate original007 for the same native qualification owner.'))
    proc=subprocess.run([PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),request['path']],capture_output=True,text=True)
    outcome=keep(label+'-wrapper-return.json',dict(returncode=proc.returncode,stdout=proc.stdout,stderr=proc.stderr,revision_before=before,revision_after=state()['revision']))
    print(json.dumps(dict(event=kind,returncode=proc.returncode,revision=state()['revision'],outcome=outcome)),flush=True)
    assert proc.returncode==0,(proc.stdout,proc.stderr)
    assert state()['revision']==before+1
    receipts.append(outcome)
print(json.dumps({'status':'verified_runtime_round6','revision':state()['revision'],'receipts':receipts}),flush=True)
