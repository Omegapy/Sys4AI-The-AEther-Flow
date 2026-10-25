from team import *
from track_progress import *
s=state();v=s['orchestration']['subtasks']['PROJECTOR']['verified'][-1]
assert v['result_id']=='G5-RESULT-PROJECTOR-R5' and v['round']==5
p=call(['show',PLAN])['data']['canonical'];t=next(x for x in p['tasks'] if x['task_id']=='TASK-009');assert t['status']=='in_progress'
assert len(t['acceptance_criteria'])==len(v['criteria'])==3
assert [x['criterion'] for x in v['criteria']]==t['acceptance_criteria']
for c,step in zip(v['criteria'],t['verification_steps']):
 progress('record-evidence','TASK-009',{'evidence_type':'inspection','result_status':'passed','description':'Criterion: '+c['criterion']+' Planned verification: '+step,'locator_or_command':'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-final-manager-inspection-round5.json; Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-PROJECTOR-IMPL/round5/terminal-handoff.json','observed_result':c['evidence']+' Current R5 originalteam and actual pure validators substantiate retained R4 native/scientific evidence; no new formal native campaign claimed.','verification_level':'runtime_observed','observation_source':'agent','summary':'Record current exact original009 applicability with actual three-validator outcomes, retained genuine native/reviewer history and all original criterion duties.'})
progress('update-task','TASK-009',{'patch':{'status':'completed','blocker_reason':None},'summary':'Current original009 verified through genuine same six-role round5 and distinct implementation: positivecurrent, both intended errors, exact originalrestores/all12resources; source/math/R7/R8unchanged and no native rerun. All original criteria retained; later012/013/ninepapers remain.'})
progress('update-task','TASK-012',{'patch':{'status':'in_progress','blocker_reason':None},'summary':'Original shared APA defect genuinely corrected by current publication owner; delivery applicability and original009 now current. Resume same preserved pilot owner for affected source/correspondence/draft then original013gate, without adding scientific work or waiving sixcriteria.'})
