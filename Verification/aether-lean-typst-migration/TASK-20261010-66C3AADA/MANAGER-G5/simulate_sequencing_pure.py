"""Read-only simulation through installed pure gates; no live mutation wrapper."""
from operate import *
import copy,dataclasses
sys.path.insert(0,str(ROOT/'.agents/skills/to-implementation-plan/scripts'));import plan_state as ps
folder=BASE/'sequencing-proposal-r83';plan_dir=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890';stat=ROOT.stat();ctx=ps.Context(ROOT,ROOT/'Implementation_Plans',(stat.st_dev,stat.st_ino));record=ps.load_plan_record(ctx,plan_dir);assert record.plan['revision']==83
original=record.raw;steps=[];authority='SIMULATION ONLY of the proposed sequencing application; no user approval or canonical mutation is asserted.'
def stage(proposed,action,affected,summary):
 global record
 raw=ps.prepare_canonical_mutation(record,proposed,ctx,action_id=action,affected_ids=affected,status_before=record.plan['status'],status_after=proposed['status'],summary=summary,authority_basis=authority)
 record=dataclasses.replace(record,plan=json.loads(raw),raw=raw,sha256=ps.sha256_bytes(raw))
 steps.append({'operation':action,'simulated_revision':record.plan['revision'],'affected':affected,'plan_status':record.plan['status'],'structure':'passed'})
def transition(tid,status,reason=None,confirmed=False):
 proposed=copy.deepcopy(record.plan);old=next(x for x in record.plan['tasks'] if x['task_id']==tid);new=next(x for x in proposed['tasks'] if x['task_id']==tid)
 new['status']=status
 if status=='blocked':new['blocker_reason']=reason
 ps._gate_task_transition(record.plan,old,new,confirmed=confirmed)
 stage(proposed,'TO-IP-006',[tid],'SIMULATION ONLY: '+tid+' '+old['status']+' to '+status+'.')
transition('TASK-009','blocked','Required candidate/review native PDF route awaits proposed sequencing approval.')
for tid in ('TASK-008','TASK-007','TASK-006'):
 transition(tid,'in_progress',confirmed=True)
 transition(tid,'blocked','Tracking digest will change with proposed phase context; preserve current technical evidence and revalidate applicability after approval.')
proposed=copy.deepcopy(record.plan)
for change in json.loads((folder/'proposal.json').read_text())['changes']:
 key='phase_id' if change['collection']=='phases' else 'task_id';row=next(x for x in proposed[change['collection']] if x[key]==change['id']);assert row[change['field']]==change['before'];row[change['field']]=change['after']
ps._assert_preserved_baseline(record.plan,proposed,confirmed=False);ps._ensure_no_active_tasks_for_material(record.plan)
proposed['status']='draft';proposed['status_reason']='Material baseline changed; renewed validation and approval are required.'
stage(proposed,'TO-IP-004',['PHASE-003','PHASE-004','TASK-009','TASK-010','TASK-011'],'SIMULATION ONLY: reviewed phase/dependency correction.')
assert len(steps)==8 and record.plan['status']=='draft' and (plan_dir/'plan.json').read_bytes()==original
r={'status':'installed_pure_lifecycle_simulation_passed_not_applied','proposal':ref(str((folder/'proposal.json').relative_to(ROOT))),'diff':ref(str((folder/'changes.diff').relative_to(ROOT))),'helper':ref('.agents/skills/to-implementation-plan/scripts/plan_state.py'),'method':'Actual installed _gate_task_transition, _assert_preserved_baseline, _ensure_no_active_tasks_for_material and prepare_canonical_mutation (including complete structure/derived phases/validation snapshot) on an in-memory PlanRecord. No wrapper, publication, locks, filesystem-plan mutation, guard override or code modification.','steps':steps,'last_simulated_state':'draft;006–009 blocked, pending approval/current tracking applicability and delivery prerequisites','actual_plan_revision':83,'actual_plan_sha256':hashlib.sha256(original).hexdigest(),'canonical_plan_unchanged':True,'new_approval_claimed':False,'scope_limit':'Proves the dependency-safe lifecycle/content sequence satisfies installed pure owner gates. Live guard/revision/authority checks remain mandatory on every actual future public-helper call.','prior_simulation_boundary':ref(str((folder/'simulation-live-guard-failure.json').relative_to(ROOT))),'apply_sequence':['After the user authorizes the exact amendment, use fresh actual revision/hash for block009, reopen/block008, reopen/block007, reopen/block006.','Apply only the15 reviewed phase/task fields through the baseline update. The helper returns the plan to draft; record the required exact approval and implementation continuation through the current owner.','Reappend current criterion applicability for006→007→008 from retained verified technical evidence; preserve all old rows. No native reruns solely for changed phase text.','Execute010 then011 under their original criteria and ownership; conditionally refresh only technical inputs actually changed by011.','Revise PROJECTOR inputs only after reconciled original solver identities; exact send_message, assignment.inputs, fresh reads, then release original009 team with current native PDF route.']}
with (folder/'application-simulation.json').open('x') as f:json.dump(r,f,indent=2);f.write('\n')
print(json.dumps({'simulation':ref(str((folder/'application-simulation.json').relative_to(ROOT))),'steps':steps,'canonical_unchanged':True}))
