"""Record current source-only original010 applicability through the plan owner."""
from track_progress import *
s=state();v=s['orchestration']['subtasks']['PUBLICATION-INPUTS']['verified'][-1]
assert v['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R2'
r=json.loads((ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-PUBLICATION-INPUTS/round2/result.json').read_bytes())
t=next(x for x in call(['show',PLAN])['data']['canonical']['tasks'] if x['task_id']=='TASK-010')
assert t['status']=='in_progress' and [x['criterion'] for x in r['criteria']]==t['acceptance_criteria']
for c,step in zip(r['criteria'],t['verification_steps']):
 progress('record-evidence','TASK-010',dict(evidence_type='inspection',result_status='passed',description='Criterion: '+c['criterion']+' Planned verification step: '+step,locator_or_command='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/publication-inputs-r2-inspection.json; Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-PUBLICATION-INPUTS/round2/result.json',observed_result=c['disposition']+' Manager verified664 after full result/script review and97 exact reference checks. Source-input applicability only; actual native parsing, APA punctuation, blank-author and all-page pilot checks remain original013.',verification_level='static_checks_passed',observation_source='agent',summary='Record current exact unchanged publication inputs and attributable preservation checks.'))
progress('update-task','TASK-010',dict(patch=dict(status='completed'),summary='All three original source-input criteria verified under current FORMAT/RUNTIME context; native delivery and accepted pilot remain separate.'))
progress('update-task','TASK-011',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Current source/runtime prerequisites verified; refresh affected PDF qualification and delivery context without readopting installed sources.'))
