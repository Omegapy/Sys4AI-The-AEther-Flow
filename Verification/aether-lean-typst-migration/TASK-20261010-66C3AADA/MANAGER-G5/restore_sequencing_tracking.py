from track_progress import *
import track_progress as tp
assert call(['show',PLAN])['plan']['revision']==93
app=ref(str((BASE/'sequencing-current-applicability.json').relative_to(ROOT)));a=json.loads((ROOT/app['path']).read_text());assert a['status']=='current_applicability_confirmed' and a['native_calls']==0
tp.AUTH='Human Approve and continue authorizes this exact adopted sequencing amendment and tracking applicability refresh without unchanged runtime reruns; '+str((BASE/'sequencing-human-approval.json').relative_to(ROOT))+'.'
s=state();runtime=s['orchestration']['subtasks']['RUNTIME']['verified'][-1]
outcomes={'TASK-006':['Retained canonical verification358 established: '+x['evidence']+' The current applicability inspection reopens that owner verification and exact runtime declarations. No new provisioning, compilation, replay or whole prepared-tree rehash is claimed.' for x in runtime['criteria']],
'TASK-007':[
 'Current retained native boundary and qualifications preserve default-deny exact reads/writes/network/exec and candidate-independent trusted inputs. The qualified runner/profile bytes are unchanged by sequencing; current owner verification421 and exact source/profile/193-reference closure pins pass applicability checks.',
 'Previously qualified actual denial/cancellation/terminal observations retain their original scope. Lean socket EPERM is OS denial evidence; Typst DNS/download failure is only an attempted offline package observation. PID identity, inventory-independent direct-child cleanup and unknown unseen Lake-child dispositions remain exact. No host probe was rerun for this plan change.',
 'Native default output remains128MiB; the explicit initial_qualification profile selects256MiB after measured complete target export, with readonly object-copy cap128MiB and other limits unchanged. The real009 proof still must establish final production calibration before current scientific acceptance; only affected changes require requalification.'
],
'TASK-008':[
 'The unchanged trusted exporter and retained four independently owned target operations authenticate full source/module/type/serializer identity. Current target verification430 reopens the complete6089-declaration export and both exact selected types. No new native execution is needed solely for phase text.',
 'The final adapter distinguishes actual references from schema data, preserves nested exact references and uses the tested production write-exclusion predicate. Genuine manager admission425 binds the new trust review/policy/target/approval; the actual current193-reference graph passed and actual reserved solver grants were checked disjoint. This establishes current preparation and implementation evidence; original009 accepted proof and negative gates remain outstanding.',
 'Accepted root and scientific statement bytes remain unchanged. Explicit sorry bodies remain confined to unaccepted type carriers. Axiom checks do not substitute for independent physical-premise/nonvacuity reviews, actual admissible model, original category team or scientific acceptance. Those remain with original009.'
]}
locator=app['path']+'; '+str((BASE/'approved-sequencing-adoption.json').relative_to(ROOT))+'; '+str((BASE/'projector-target-adoption-round4.json').relative_to(ROOT))
for tid in ('TASK-006','TASK-007','TASK-008'):
 t=next(x for x in call(['show',PLAN])['data']['canonical']['tasks'] if x['task_id']==tid);assert t['status']=='blocked'
 progress('update-task',tid,{'patch':{'status':'in_progress','blocker_reason':None},'summary':'Restore current tracking applicability from unchanged technical evidence after the approved sequence change.'})
 for n,(criterion,observation) in enumerate(zip(t['acceptance_criteria'],outcomes[tid]),1):
  progress('record-evidence',tid,{'evidence_type':'inspection','result_status':'passed','description':'Criterion: '+criterion,'locator_or_command':locator,'observed_result':observation+' All prior evidence remains preserved; this new row binds the unchanged applicable facts to the current plan context.','verification_level':'static_checks_passed','observation_source':'agent','summary':'Record current applicability for '+tid+' criterion '+str(n)+'.'})
 if tid in ('TASK-007','TASK-008'):
  step=t['verification_steps'][2 if tid=='TASK-007' else 1]
  progress('record-evidence',tid,{'evidence_type':'not_exercised','result_status':'not_exercised','description':'Planned verification step: '+step,'locator_or_command':locator,'observed_result':'This step depends on the original real009 proof, restored-between Gate A cases and final measured production profile. It is not exercised by this tracking refresh. Existing implementation/preparation evidence remains current; no scientific proof acceptance is claimed.','verification_level':'not_exercised','observation_source':'agent','summary':'Preserve the explicit real-pilot verification boundary under the new tracking context.'})
 progress('update-task',tid,{'patch':{'status':'completed'},'summary':'Current original criteria remain supported by retained exact owner/source evidence; sequencing alone required no native rerun.'})
progress('update-task','TASK-010',{'patch':{'status':'in_progress'},'summary':'Start original native publication inputs through the approved earlier phase, after current005/006 prerequisites.'})
show=call(['show',PLAN]);save('sequencing-tracking-restored.json',{'status':'applicability_restored_010_active','plan':show['plan'],'applicability':app,'native_runs':0,'limits':'009 remains blocked on its original native delivery prerequisite. All original criteria/teams and pending real-pilot checks remain.'})
print(json.dumps({'plan_revision':show['plan']['revision'],'status':show['plan']['plan_status'],'active':'TASK-010'}))
