"""Exercise installed plan mutators in memory; replace only their publication boundary."""
from operate import *
import argparse,copy,dataclasses
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'.agents/skills/to-implementation-plan/scripts'));import plan_state as ps
folder=BASE/'sequencing-proposal-r83';plan_dir=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890';stat=ROOT.stat();ctx=ps.Context(ROOT,ROOT/'Implementation_Plans',(stat.st_dev,stat.st_ino));record=ps.load_plan_record(ctx,plan_dir);assert record.plan['revision']==83
original=record.raw;steps=[]
def capture(context,**kwargs):
 global record
 ps.validate_expected(record,kwargs['expected_revision'],kwargs['expected_sha256'])
 mutation=kwargs['mutator'](record);assert mutation is not None
 raw=ps.prepare_canonical_mutation(record,mutation.plan,ctx,action_id=kwargs['action_id'],affected_ids=mutation.affected_ids,status_before=mutation.status_before,status_after=mutation.status_after,summary=mutation.summary,authority_basis=mutation.authority_basis)
 record=dataclasses.replace(record,plan=json.loads(raw),raw=raw,sha256=ps.sha256_bytes(raw))
 steps.append({'operation':kwargs['command'],'simulated_revision':record.plan['revision'],'affected':mutation.affected_ids,'plan_status':record.plan['status'],'helper_structure':'passed'})
 return {'simulation_only':True},0

def call(command,target,payload):
 args=argparse.Namespace(selector=record.plan['plan_id'],expect_revision=record.plan['revision'],expect_sha256=record.sha256,input='-')
 if target:args.task_id=target
 with patch.object(ps,'read_input',return_value=payload),patch.object(ps,'mutate_existing_plan',side_effect=capture):
  getattr(ps,'handle_'+command.replace('-','_'))(ctx,args)

authority='SIMULATION ONLY of the proposed approved-scope sequencing correction; no user approval or canonical operation is asserted.'
reason='Native Typst candidate/review PDF prerequisite is scheduled after the proof handoff that requires it; proposed phase amendment awaits approval.'
call('update-task','TASK-009',{'patch':{'status':'blocked','blocker_reason':reason},'summary':'SIMULATION ONLY: hold009 for required native delivery prerequisite.','authority_basis':authority})
for tid in ('TASK-008','TASK-007','TASK-006'):
 call('update-task',tid,{'patch':{'status':'in_progress'},'confirmed':True,'summary':'SIMULATION ONLY: reopen current technical unit only to refresh tracking applicability after changed phase context.','authority_basis':authority})
 call('update-task',tid,{'patch':{'status':'blocked','blocker_reason':'Proposed phase context changes its tracking digest. Preserve current technical verification; append current applicability after approved amendment.'},'summary':'SIMULATION ONLY: hold tracking unit before material baseline amendment.','authority_basis':authority})
proposed=copy.deepcopy(record.plan)
for change in json.loads((folder/'proposal.json').read_text())['changes']:
 key='phase_id' if change['collection']=='phases' else 'task_id';row=next(x for x in proposed[change['collection']] if x[key]==change['id']);assert row[change['field']]==change['before'];row[change['field']]=change['after']
call('update',None,{'patch':{'phases':proposed['phases'],'tasks':proposed['tasks']},'material_change':True,'summary':'SIMULATION ONLY: apply reviewed sequence010/011 before009 while preserving every original requirement and criterion.','authority_basis':authority})
assert record.plan['status']=='draft' and len(steps)==8
assert (plan_dir/'plan.json').read_bytes()==original
result={'status':'simulation_passed_not_applied','proposal':ref(str((folder/'proposal.json').relative_to(ROOT))),'diff':ref(str((folder/'changes.diff').relative_to(ROOT))),'helper':ref('.agents/skills/to-implementation-plan/scripts/plan_state.py'),'method':'Installed handle_update_task and handle_update run with their actual gates and prepare_canonical_mutation, using an in-memory PlanRecord. Only read_input and mutate_existing_plan publication boundary were intercepted; no owner gate was replaced.','steps':steps,'simulated_final_plan_status':record.plan['status'],'actual_canonical_revision':83,'actual_canonical_sha256':hashlib.sha256(original).hexdigest(),'canonical_plan_unchanged':True,'publications_or_locks_created':False,'new_approval_claimed':False,'next_after_authorized_approval':['Use fresh live revisions for the same dependency-safe lifecycle prefix and material update.','Obtain/record the required exact baseline approval and resume authority through the installed owner; do not infer it from this simulation.','Refresh tracking applicability006 then007 then008 from unchanged canonical Task/runtime evidence, without duplicate runtime execution.','Execute010 then011; inspect actual changes and revalidate only affected native/formal/target bindings.','Rebind the same original PROJECTOR solver identities with the full exact new packet and fresh role reads; require context-sufficient native PDFs and original full team before candidate/review handoff.']}
with (folder/'application-simulation.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'simulation':ref(str((folder/'application-simulation.json').relative_to(ROOT))),'steps':steps,'canonical_unchanged':True}))
