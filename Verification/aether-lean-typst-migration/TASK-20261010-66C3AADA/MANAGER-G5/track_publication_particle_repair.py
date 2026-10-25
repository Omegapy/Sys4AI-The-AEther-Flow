"""Track only the observed shared-citation repair and affected current bindings."""
from track_progress import *
p=call(['show',PLAN]);assert p['plan']['revision']==217
reason='Actual pilot native APA output omits the non-dropping van surname particle. Same shared-input owner is correcting exact bibliography/pins/README; dependent current input/verification bindings must refresh through existing owners. Retained formal sources, real positive/negative checks and R8/R7/R5 qualifications are unchanged evidence, not invalidated scientific claims.'
progress('update-task','TASK-012',dict(patch=dict(status='blocked',blocker_reason=reason),summary='Preserve source/correspondence/three-page partial; promotion awaits the observed shared citation correction and current dependency handoff.'))
for tid in ['TASK-009','TASK-011']:
 progress('update-task',tid,dict(patch=dict(status='in_progress'),confirmed=True,summary='Reopen only current dependency applicability for observed shared citation correction; preserve every prior performed scientific/native criterion and original team.'))
 progress('update-task',tid,dict(patch=dict(status='blocked',blocker_reason=reason),summary='Hold current dependent delivery while original shared-input owner repairs exact citation encoding; no source or qualification change requested.'))
progress('update-task','TASK-010',dict(patch=dict(status='in_progress'),confirmed=True,summary='Original source-preservation owner addresses actual native APA particle defect under unchanged threecriteria and bounded exact three-file scope.'))
