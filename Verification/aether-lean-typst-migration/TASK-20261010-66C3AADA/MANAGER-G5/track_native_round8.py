"""Project exact current Native engineering evidence onto original007/008."""
from track_progress import *
s=state();v=s['orchestration']['subtasks']['NATIVE-TRUST']['verified'][-1];assert v['result_id']=='G5-RESULT-NATIVE-R8'
r=json.loads((ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE/round8/result.json').read_bytes())
for sid,rows in [('TASK-007',r['criteria'][:3]),('TASK-008',r['criteria'][3:])]:
 t=next(x for x in call(['show',PLAN])['data']['canonical']['tasks'] if x['task_id']==sid)
 if t['status']=='blocked':progress('update-task',sid,dict(patch=dict(status='in_progress',blocker_reason=None),summary='Current Native engineering prerequisites and affected qualification are verified; record original framework criteria.'))
 assert [x['requirement'] for x in rows]==t['acceptance_criteria']
 for c,step in zip(rows,t['verification_steps']):
  progress('record-evidence',sid,dict(evidence_type='inspection',result_status='passed',description='Criterion: '+c['requirement']+' Planned verification step: '+step,locator_or_command='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/native-round8-inspection.json; Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE/round8/result.json',observed_result=c['observation']+' Manager verified656 after128 exact refs and30-message/33-target assessment. This restores current framework engineering; original009 real positive/negative/scientific calibration and Delivery remain required.',verification_level='runtime_observed',observation_source='agent',summary='Record actual R8 qualification and exact unchanged implementation applicability.'))
 progress('update-task',sid,dict(patch=dict(status='completed'),summary='Original framework engineering criteria current under genuine R8 qualification; original009 full scientific/negative gates remain separately pending.'))
progress('update-task','TASK-010',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Predecessor phase restored; revalidate unchanged shared publication inputs against current exact FORMAT/RUNTIME context.'))
