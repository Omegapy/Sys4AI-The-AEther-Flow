"""Register and verify exact current target preparation after native settlement."""
from team import *
s=state();assert s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state']=='completed'
assert s['orchestration']['assignments']['G5-DELIVERY-CHECK']['state']=='completed'
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS';r=json.loads((w/'result-round7.json').read_bytes())
ir=ref(str((BASE/'projector-targets-final-inspection-round7.json').relative_to(ROOT)));ar=ref(str((BASE/'projector-target-adoption-round7.json').relative_to(ROOT)));adoption=json.loads((ROOT/ar['path']).read_bytes())
assert ir['sha256']=='86c3c5c3684894dbd7e22a985a2744df70331e7bc40e14d854380e49704df20b' and ar['sha256']=='82962641694b434ac784c014fe47de795e3d2f94b8667e2eaf8f21a7233f4666'
assert adoption['status']=='approved_exact_current_targets_and_supported_witness' and adoption['trusted_closure_refs']==205
pages=json.loads((BASE/'projector-targets-round7-digest-pages.json').read_bytes());items=[x for p in pages for x in p['items']];assert len(items)==10 and pages[-1]['remaining']==0
sp=str((BASE/'boards/PROJECTOR-TARGETS/collaboration/snapshots/target_final_review07.json').relative_to(ROOT));assert ref(sp)['sha256']=='56390cd6e9653c9ad517109edb63f81844655ff6d726c77c6caf2e69eb8b317d'
baseline=s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['baseline'];assert baseline=='a6aaa750598be5e03ba7c7d661f08b8fd24f8076003a7bdb048c3bb326aad4cd'
def record(kind,data):
 d=event(kind,data,evidence=['Exact R7 source/type/witness/native evidence and complete current manager approval graph inspected; no scientific acceptance.']);save('projector-targets-round7-'+str(state()['revision'])+'-receipt.json',d)
record('artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R7-RESULT',assignment_id='G5-PROJECTOR-TARGETS',source_path=str((w/'result-round7.json').relative_to(ROOT))))
record('artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R7-REVIEW-SNAPSHOT',assignment_id='MANAGER-G5',source_path=sp))
record('artifact.register',dict(artifact_id='G5-PROJECTOR-TARGETS-R7-ADOPTION',assignment_id='MANAGER-G5',source_path=ar['path']))
record('result.record',dict(result_id='G5-RESULT-PROJECTOR-TARGETS-R7',assignment_id='G5-PROJECTOR-TARGETS',acceptance_id=None,baseline=baseline,round=7,artifact_ids=['G5-PROJECTOR-TARGETS-R7-RESULT'],changes=[r['new_source'],*r['typed_leaves'].values()],checks=[r['checks'],r['actual_native_evidence'],r['preservation'],ir,ar],limitations=r['limits']))
criteria=[dict(criterion=c['criterion'],evidence=c['observation']+' Manager independently inspected510 exact refs, complete selected Expr/universe equality, exact supplied source derivation and six fresh qualified operations. Genuine manager admission676 binds current review/policy/target/approval with205 actual graph refs, all excluded from actual A/B full roots and planned implementation/canonical destinations. Actual future IMPL and final rebound grants still require inspection. Construction support does not replace independent scientific/nonvacuity review, integrated proof, both restored-between negatives or final calibration.') for c in r['criteria']]
record('subtask.verify',dict(subtask_id='PROJECTOR-TARGETS',baseline=baseline,round=7,result_id='G5-RESULT-PROJECTOR-TARGETS-R7',acceptance_id=None,artifacts=['G5-PROJECTOR-TARGETS-R7-RESULT','G5-PROJECTOR-TARGETS-R7-REVIEW-SNAPSHOT','G5-PROJECTOR-TARGETS-R7-ADOPTION'],criteria=criteria,inspection=[ir,ar,ref(sp),r['checks'],r['actual_native_evidence']]))
reasons={'target_preparation':'Exact template02 statements retained; fresh R8 compilation/export authenticates current types. Initial unavailable-import failure preserved.',
 'shared_namespace':'Current authenticated readonly object view passes genuinely new shared/template/witness operations; historical lookup failure remains.',
 'exporter_output_bound':'Complete222336422-byte template export passes qualified R8 selected256MiB bound;128MiB failure preserved, final scientific calibration pending.',
 'target_metadata_refresh':'Earlier adapter-only applicability retained as history; current qualified R7 target graph replaces affected execution references.',
 'target_native_context':'Six fresh qualified operations, exact independent witness support and205-reference manager-approved current graph verified; independent science and actual final calibration remain.'}
rows=[]
for x in items:
 m=x['message']
 for target in m['targets'] or [None]:rows.append(dict(message_id=m['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='PROJECTOR-TARGETS',evidence=[ar],reason=reasons[m['thread_id']]))
a=collab('G5-POLICY-PROJECTOR-TARGETS','assess',dict(subtask='PROJECTOR-TARGETS',assessments=rows));save('projector-targets-round7-manager-assessment.json',a);assert a['eligible'] and not a['pending']
print(json.dumps({'revision':state()['revision'],'messages':len(items),'targets':len(rows),'eligible':True}),flush=True)
