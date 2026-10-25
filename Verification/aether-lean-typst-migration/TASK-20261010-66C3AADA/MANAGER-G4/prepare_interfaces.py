from prepare import *

def prepare_interfaces():
 sid='INTERFACES';ids={'G4-IF-A':'solver','G4-IF-B':'solver','G4-IF-RA':'reviewer','G4-IF-RB':'reviewer','G4-IF-SEN':'senior','G4-IF-IMPL':'implementer'}
 old=copy.deepcopy(state()['orchestration']['subtasks'][sid]['baseline']);pr=policy(sid,ids,True)
 pre=BASE/'interface-preimages';pre.mkdir(exist_ok=True)
 files=[]
 for f in ['docs/physics-research-records.md','docs/physics-builds-and-recovery.md']:
  dst=pre/pathlib.Path(f).name
  dst.write_bytes((ROOT/f).read_bytes());files.append({'live':f,'preimage':ref(str(dst.relative_to(ROOT)))})
 ctx={'purpose':'Current generation4 full-contract and actual implemented-doc revalidation, with same exact baseline for both independent solvers.', 'retained_artifacts':[artifact_ref('G3-IF-PROPOSAL-V2'),ref(str((TASKDIR/'artifacts/orchestration/work/IF-SEN/accepted-contract-v2.md').relative_to(ROOT))),ref(str((TASKDIR/'artifacts/orchestration/work/IF-SEN/interfaces-v2.schema.json').relative_to(ROOT))),ref(str((TASKDIR/'artifacts/orchestration/work/IF-SEN/owner-adoption-map.json').relative_to(ROOT))),ref(str((TASKDIR/'artifacts/orchestration/work/IF-SEN/revalidation-contract.json').relative_to(ROOT)))], 'documentation':files,'current_recovery':[ref(str((BASE/'delegation.json').relative_to(ROOT))),ref('Verification/aether-lean-typst-migration/'+TASK+'/MANAGER-G3/recovery-continuation.md'),ref('Verification/aether-lean-typst-migration/'+TASK+'/bootstrap-g4/role-adoption-journal.json')], 'clarifications':['Generation4 context binds immutable approved plan, not mutable plan tracking. Old live-plan freeze instructions are historical to G3. Preserve criteria and use supported current plan owner for tracking.','Whole saved role catalog is live-compared. Inactive role edits also stale manager catalog. Root applied seven reviewed role files only during reconciled replacement. Current full catalog must remain stable until supported reconciliation.','Review all original interface criteria against actual sources. Propose only necessary current operational corrections; preserve scientific, record, trust, review and recovery semantics. Reuse current unchanged evidence without false implementation claims.','Default logical axiom names require trusted type/body/origin and environment authentication; candidate initializer/plugin execution and compiler stdout are untrusted. These are existing exact-target/environment requirements, not a new proof policy.']}
 cp=save('interface-revalidation-context.json',ctx)
 old['inputs']=[pr]+[r for r in old['inputs'] if 'POLICY-' not in r['path']]+[ref(cp)]
 old['objective']='Revalidate the complete v2 interface/adoption contract and delivered docs under generation4; correct only current owner/recovery instructions that actual evidence invalidated.'
 old['writes']=['Verification/aether-lean-typst-migration/'+TASK+'/work/G4-IF-IMPL','docs/physics-research-records.md','docs/physics-builds-and-recovery.md']
 event('subtask.revise',{'subtask_id':sid,'baseline':old,'reason':'Current generation4 producer cycle and new BASELINE verification; all original criteria and full extra-complex team retained.'})
 return cp
if __name__=='__main__':prepare_interfaces()
