"""Apply the human-approved exact amendment through fresh guarded plan operations."""
import track_progress as tp
from track_progress import *
import copy
approval=ref(str((BASE/'sequencing-human-approval.json').relative_to(ROOT)));auth=json.loads((ROOT/approval['path']).read_text());assert auth['human_response']=='Approve and continue'
proposal=json.loads((BASE/'sequencing-proposal-r83/proposal.json').read_text());assert ref(str((BASE/'sequencing-proposal-r83/proposal.json').relative_to(ROOT)))['sha256']=='53daa2fda77d800618fc1d7a540aad22545224431d8e2260c649254ffef35859'
tp.AUTH='Human explicitly answered Approve and continue to the exact reviewed15-field amendment, supported lifecycle prefix, matching plan activation and continued original scope; approval '+approval['path']+' SHA'+approval['sha256']+'.'
initial=call(['show',PLAN]);assert initial['plan']['revision']==83 and initial['plan']['sha256']=='21e54f9d0818e6656063c660eb48ea9a887f1ce582a04c6f07fb951aafcf07c9';old=initial['data']['canonical']
progress('update-task','TASK-009',{'patch':{'status':'blocked','blocker_reason':'Approved sequencing correction places the required native candidate/review PDF owner before projector handoff.'},'summary':'Hold009 while applying the explicitly approved native delivery prerequisite ordering.'})
for tid in ('TASK-008','TASK-007','TASK-006'):
 progress('update-task',tid,{'patch':{'status':'in_progress'},'confirmed':True,'summary':'Approved tracking-only reopen for changed phase context; current technical verification remains retained.'})
 progress('update-task',tid,{'patch':{'status':'blocked','blocker_reason':'Approved phase context changes tracking digest; restore applicability from retained current evidence after plan activation.'},'summary':'Hold tracking applicability before the approved material baseline update; no technical redo.'})
show=call(['show',PLAN]);current=show['data']['canonical'];assert show['plan']['revision']==90
new=copy.deepcopy(current)
for change in proposal['changes']:
 key='phase_id' if change['collection']=='phases' else 'task_id';row=next(x for x in new[change['collection']] if x[key]==change['id']);assert row[change['field']]==change['before'];row[change['field']]=change['after']
payload={'patch':{'phases':new['phases'],'tasks':new['tasks']},'material_change':True,'summary':'Apply the exact human-approved sequence: native publication inputs/lifecycle in phase3, projector proof in phase4 with011 prerequisite; all original requirements and criteria retained.','authority_basis':tp.AUTH}
save('plan-before-90-approved-sequencing.json',show);save('approved-sequencing-live-update.json',payload)
d=call(['update',PLAN,'--expect-revision',str(show['plan']['revision']),'--expect-sha256',show['plan']['sha256'],'--input','-'],payload);save('plan-receipt-91-approved-sequencing.json',d)
after=call(['show',PLAN]);save('plan-after-91.json',after);save('plan-validation-91.json',call(['validate',PLAN]));assert after['plan']['revision']==91 and after['plan']['plan_status']=='draft'
actual=after['data']['canonical'];actual_changes=[]
for collection,key in [('phases','phase_id'),('tasks','task_id')]:
 for before,row in zip(old[collection],actual[collection]):
  excluded={'status'} if collection=='phases' else {'status','blocker_reason','pause_reason','completed_at'}
  for field in before:
   if field not in excluded and before[field]!=row[field]:actual_changes.append({'collection':collection,'id':before[key],'field':field,'before':before[field],'after':row[field]})
assert actual_changes==proposal['changes'] and old['requirements']==actual['requirements'] and old['coverage']==actual['coverage']
for status in ('ready','in_progress'):
 show=call(['show',PLAN]);rev=show['plan']['revision'];save('plan-before-'+str(rev)+'-approved-'+status+'.json',show)
 reason='Human Approve and continue explicitly approves and activates the exact reviewed amendment53daa2fd/7627b225; actual15-field match verified at91. '+('Record readiness of this matching approved baseline.' if status=='ready' else 'Continue original33 requirements/34 units under the approved sequence.')
 d=call(['set-status',PLAN,'--expect-revision',str(rev),'--expect-sha256',show['plan']['sha256'],'--status',status,'--reason',reason,'--confirmed']);save('plan-receipt-'+str(rev+1)+'-approved-'+status+'.json',d)
 after=call(['show',PLAN]);save('plan-after-'+str(rev+1)+'.json',after);save('plan-validation-'+str(rev+1)+'.json',call(['validate',PLAN]));print(json.dumps({'revision':after['plan']['revision'],'status':after['plan']['plan_status'],'validation':after['plan']['validation_status']}),flush=True)
record={'status':'applied_and_activated','approval':approval,'proposal':auth['approved_proposal'],'diff':auth['approved_diff'],'original_revision':83,'material_update_revision':91,'activated_revision':after['plan']['revision'],'activated_sha256':after['plan']['sha256'],'actual_changes':actual_changes,'requirements_preserved':33,'units_preserved':34,'criteria_actions_artifacts_evidence_preserved':True,'checks':'Every guarded mutation used fresh show revision/hash, followed by show/validate. Exact semantic delta equals all15 reviewed fields.','next':'Reappend only current tracking applicability006→007→008, then execute original010 and011; no unchanged native reruns.'}
p=save('approved-sequencing-adoption.json',record);print(json.dumps({'adoption':ref(p),'revision':after['plan']['revision'],'plan_status':after['plan']['plan_status']}))
