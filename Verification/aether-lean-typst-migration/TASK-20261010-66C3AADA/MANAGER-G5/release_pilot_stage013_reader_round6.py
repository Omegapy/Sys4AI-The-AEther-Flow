"""Conditional R6 second-stage release after actual012 registration and evidence append; no plan lifecycle replay."""
from team import *
import argparse

ap=argparse.ArgumentParser()
ap.add_argument('--bindings-sha256',required=True)
args=ap.parse_args()
bp=BASE/'pilot-stage013-release-bindings-reader-round6.json'
assert ref(bp)['sha256']==args.bindings_sha256
b=json.loads(bp.read_bytes())
def exact(r):
 assert ref(r['path'])==r,r
 return json.loads((ROOT/r['path']).read_bytes())
inspection=exact(b['inspection']);handoff=exact(b['handoff'])
registration=exact(b['registration_terminal']);tracking=exact(b['tracking_terminal'])
observation=exact(b['writer_observation']);assessment=exact(b['assessment'])
read_disposition=exact(b['read_disposition'])
for terminal in [registration,tracking]:
 assert terminal['actual_terminal']['exit_code']==0 and 'session_id' not in terminal['actual_terminal']
assert observation['writes_stopped'] and observation['active_handles']==[]
assert observation['native_status']=='running_waiting_for_stage013_release'
assert observation['handoff']==b['handoff']
assert inspection['status']=='passed' and inspection['round']==6 and inspection['handoff']==b['handoff']
assert len(inspection['criteria'])==3 and all(x['outcome']=='passed within original012' for x in inspection['criteria'])
assert assessment['eligible'] and assessment['pending']==[]
s=state();o=s['orchestration'];a=o['assignments']['G5-PILOT-DELIVERY']
assert s['revision']==b['expected_task_revision'] and s['status']=='open'
assert o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert a['state']=='active' and a['round']==6 and a['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert a['baseline']=='f63b34e108586a0b5d24e4da6838240aefc386b47a5b7cd3b90d2d9e1d533691'
admission=exact(handoff['current_admission'])
assert a==admission['orchestration']['assignments']['G5-PILOT-DELIVERY']
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
owner.require_input_packet(o,a,s,ROOT,TASKDIR)
registered=artifact_ref('G5-PILOT-DELIVERY-STAGE012-R6')
assert registered['sha256']==b['handoff']['sha256']
assert (ROOT/registered['path']).read_bytes()==(ROOT/b['handoff']['path']).read_bytes()
snapshot=artifact_ref('G5-PILOT-DELIVERY-STAGE012-R6-SNAPSHOT')
plan_path=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan=json.loads(plan_path.read_bytes())
assert plan['revision']==b['expected_plan_revision'] and ref(plan_path)['sha256']==b['expected_plan_sha256']
assert plan['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34
units={x['task_id']:x for x in plan['tasks']}
assert units['TASK-009']['status']==units['TASK-012']['status']=='completed'
assert units['TASK-013']['status']==units['TASK-014']['status']=='completed'
assert [x['task_id'] for x in plan['tasks'] if x['status']=='in_progress']==['TASK-015']
criteria=o['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
assert len(criteria)==6 and units['TASK-012']['acceptance_criteria']==criteria[:3]
assert units['TASK-013']['acceptance_criteria']==criteria[3:]
assert [x['criterion'] for x in handoff['criteria']]==criteria
contract=ref(BASE/'contract-G5-PILOT-DELIVERY-reader-round6.json')
assert contract['sha256']=='0f37784cccea1fe15ddb2108158692a5360d728b7719eca2bff87df22d89f099'
delivery=handoff['current_draft_delivery']
accepted=exact(delivery['record']);pointer=exact(delivery['current_pointer'])
assert accepted['state']=='accepted' and pointer['state']=='current' and pointer['record']==delivery['record']
assert ref(handoff['current_research_manifest']['path'])==handoff['current_research_manifest']
def copy_current(source,name):
 data=source.read_bytes();p=BASE/name
 with p.open('xb') as f:f.write(data)
 assert p.read_bytes()==data
 return ref(p)
task_copy=copy_current(TASKDIR/'task.json','pilot-stage013-task-at-release-r'+str(s['revision'])+'.json')
plan_copy=copy_current(plan_path,'pilot-stage013-plan-at-release-r'+str(plan['revision'])+'.json')
release={'assignment':'G5-PILOT-DELIVERY','native_id':a['native_id'],'round':6,'baseline':a['baseline'],
 'task_revision':s['revision'],'task_sha256':task_copy['sha256'],'task_at_release':task_copy,
 'plan_revision':plan['revision'],'plan_sha256':plan_copy['sha256'],'plan_at_release':plan_copy,
 'integrity_copy_limit':'Raw exact historical copies are not public producer admission. Obtain fresh current admitted scope/provider capture/current owner before dependent use. Canonical paths are mutable; these immutable copies preserve release identity.',
 'original012_status':'completed','original013_status':'completed_historical_current_stage013_renewal_released','actual_registration_terminal':b['registration_terminal'],
 'actual_plan_evidence_append_terminal':b['tracking_terminal'],'contract':contract,'stage012_handoff':registered,
 'stage012_manager_inspection':b['inspection'],'stage012_manager_assessment':b['assessment'],'stage012_snapshot':snapshot,
 'stage012_pages':ref(BASE/'pilot-stage012-manager-page-observations-reader-round6.json'),'stage012_current_delivery':delivery,
 'current_research_manifest':handoff['current_research_manifest'],'exposure_disposition':b['read_disposition'],
 'unchanged_assignment_check':'Whole current assignment equals the actual current R6 draft admission; installed require_input_packet passed. Same live waiting owner and unchanged baseline/role/context; no replacement or material rebind.',
 'release':'NEW original013 substantive release under the same current assignment and contract. Obtain genuine fresh current admission/capture/owner and actual before-start/shared-interface/candidate checkpoints. Preserve complete current012 sources/delivery/pointer/preimages. Build, inspect and promote the scientific main pilot through unchanged public owners; keep the note research_draft and use only genuine producer-approved unchanged-job reuse. Complete actual separate final_delivery freshness, all-page/source/claim/profile/input checks, bounded resource accounting and admitted non-TeX-route evidence.',
 'stable_window':'Current Task revision remains stable through013 capture/build/promotion/freshness until immutable final handoff or concrete gate. Earlier current-R6 draft/semantic admission is retained provenance, not the later current lease.',
 'preservation':'No unaffected Lean proof/replay/qualification or protected source edit. Preserve all successful/failed/interrupted/recovery records and every current012 output, including the exact historical604779 exposure and011699 page-index failure/correction, with any current R6 read disposition separately bound. Actual public scientific inspection is required; previous positive formal evidence does not replace delivery-owner checks. Decimal2000000000 native initial_qualification remains separate from unchanged128MiB PDF/document and other bounds.',
 'terminal_and_stop':'Observe each actual operation terminal before dependent work. Final handoff covers all six exact criteria/four checkpoints; observe its writer separately. Finish native turn with all owned processes/writes stopped. Sole manager verifies current original013 before affected same-corpus014 renewal and later Foundations; completed Plan statuses and sole active015 remain.',
 'full_scope':'All33requirements/34units/ninepapers and same two roots remain. No nested agents/canonical Task/Plan/role/knowledge mutation/Git/external distribution. Both original Foundations representative COMPLETE exports already succeeded with exact source/runtime attribution; individual current reader/proof/definition/model/library duties and later mathematics remain separately owned.'}
p=BASE/'pilot-delivery-stage013-release-reader-round6.json'
with p.open('x') as f:json.dump(release,f,indent=2);f.write('\n')
assert state()['revision']==s['revision'] and ref(plan_path)['sha256']==plan_copy['sha256']
print(json.dumps({'release':ref(p),'task_revision':s['revision'],'plan_revision':plan['revision'],'dispatches':0}),flush=True)
