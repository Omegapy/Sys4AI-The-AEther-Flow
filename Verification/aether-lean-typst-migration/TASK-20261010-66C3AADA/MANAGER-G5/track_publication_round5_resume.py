"""Track original010 with exact corrected source and real bounded probe evidence."""
from track_progress import *
s=state();v=s['orchestration']['subtasks']['PUBLICATION-INPUTS']['verified'][-1]
assert v['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R5'
r=json.loads((ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-PUBLICATION-INPUTS/round5/result.json').read_bytes())
t=next(x for x in call(['show',PLAN])['data']['canonical']['tasks'] if x['task_id']=='TASK-010')
assert t['status']=='in_progress' and [x['criterion'] for x in r['criteria']]==t['acceptance_criteria']
assert len(t['verification_steps'])==len(r['criteria'])==3
for c,step in list(zip(r['criteria'],t['verification_steps']))[2:]:
 progress('record-evidence','TASK-010',dict(evidence_type='inspection',result_status='passed',description='Criterion: '+c['criterion']+' Planned verification step: '+step,locator_or_command='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/publication-inputs-r5-final-inspection.json; Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-PUBLICATION-INPUTS/round5/result.json',observed_result=c['evidence']+' Exact current3postimages and preserved originals reviewed; one qualified full16-reference probe and entire actual PDF-derived page inspected. This is source/input engineering acceptance; current scientific pilot and all-nine corpus delivery remain later.',verification_level='runtime_observed',observation_source='agent',summary='Record exact corrected publication inputs and bounded current native/visual preservation evidence.'))
progress('update-task','TASK-010',dict(patch=dict(status='completed'),summary='All3original010criteria verified with source-backed representation correction and actual full-reference probe; original history/current downstream and scientific gates preserved.'))
progress('update-task','TASK-011',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Restore current original011 applicability through existing delivery/consumer owners; unchanged runtime/native evidence retained subject to current pure reader checks.'))
