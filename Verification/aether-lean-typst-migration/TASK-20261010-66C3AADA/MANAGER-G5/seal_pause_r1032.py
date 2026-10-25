"""Write the bounded resumable handoff only after actual pause-helper termination."""
from operate import *
import datetime

def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)
terminal=ref(BASE/'pause-r1032-settlement-terminal.json');t=json.loads((ROOT/terminal['path']).read_bytes())
assert t['session_id']==78514 and t['actual_terminal']['exit_code']==0 and t['unresolved_manager_handles']==[]
s=state();assert s['status']=='paused' and s['orchestration']['stage']=='stopped'
assert s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['generation']==5
assert s['orchestration']['assignments']['G5-FOUNDATIONS-A']['state']=='completed'
assert s['orchestration']['assignments']['G5-FOUNDATIONS-B']['state']=='completed'
p=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=json.loads(p.read_bytes())
assert plan['status']=='paused' and next(x for x in plan['tasks'] if x['task_id']=='TASK-015')['status']=='paused'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
for src,name in [(TASKDIR/'task.json','paused-task-r'+str(s['revision'])+'.json'),(p,'paused-plan-r'+str(plan['revision'])+'.json')]:
    dest=BASE/name
    with dest.open('xb') as f:f.write(src.read_bytes())
stop_ref=ref(BASE/'pause-r1032-terminal-observation.json');stop=json.loads((ROOT/stop_ref['path']).read_bytes())
assert stop['all_children_terminal'] and not stop['unresolved_handles']
execution_files=['pause-r1032-event-%02d-execution.json'%n for n in range(1,5)]+['pause-r1032-plan-unit-execution.json','pause-r1032-plan-status-execution.json','pause-r1032-plan-validation.json','pause-r1032-task-execution.json','pause-r1032-task-validation.json']
for n in execution_files:assert json.loads((BASE/n).read_bytes())['returncode']==0
value={'kind':'exact_paused_migration_handoff','created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reason':'Explicit human request to come to a graceful stop; implementation/resume authorization is suspended until explicit continuation.',
    'task':{'id':TASK,'revision':s['revision'],'status':s['status'],'stage':s['orchestration']['stage'],'current':ref(TASKDIR/'task.json'),'preserved':ref(BASE/('paused-task-r'+str(s['revision'])+'.json'))},
    'plan':{'id':plan['plan_id'],'revision':plan['revision'],'status':plan['status'],'current':ref(p),'preserved':ref(BASE/('paused-plan-r'+str(plan['revision'])+'.json')),'paused_unit':'TASK-015','requirement_count':33,'unit_count':34,'paper_count':9,'unit_status_counts':{x:sum(t['status']==x for t in plan['tasks']) for x in sorted({t['status'] for t in plan['tasks']})}},
    'authority':{'manager_assignment':'MANAGER-G5','native_id':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'writer':s['orchestration']['writer'],'model':'gpt-6-astra','reasoning_effort':'high','no_replacement':True},
    'stop_observation':stop_ref,'settlement_terminal':terminal,'canonical_helper_results':[ref(BASE/n) for n in execution_files],
    'owners':[{'assignment':r['assignment'],'native_id':s['orchestration']['assignments'][r['assignment']].get('native',{}).get('id') if isinstance(s['orchestration']['assignments'][r['assignment']].get('native'),dict) else s['orchestration']['assignments'][r['assignment']].get('native'),'canonical_state':s['orchestration']['assignments'][r['assignment']]['state'],'partial_handoff':r['changes'][0],'terminal_attribution':r['actual_stop']} for r in stop['owners']],
    'preserved_state':{'installed_formal_reader':ref('tools/physics/formal_check.py'),'native_supervisor':ref('tools/physics/run_confined.py'),'runtime_profile':ref('control_records/physics/native-profiles/pilot-calibrated-v1-r8.json'),'accepted_corpus_map':ref('Research/lean-migration-map.json'),'foundations_common_packet':ref(BASE/'inputs-G5-FOUNDATIONS-round1.json'),'baseline_sha256':'b7aa6db8f6005c03cd481d960d57fdb0f8d4f4b26c1d8be564ebe7bafa42129f','prestop_releases_superseded_by_stop':[ref(BASE/'foundations-release-A-round1.json'),ref(BASE/'foundations-release-B-round1.json')]},
    'partial_work':'Exact own source/evidence inventories remain in the two owner handoffs. A has six rendered pages awaiting review, with no promotion/freshness. Both preserve successful operations and actual failures; no current candidate was completed, collected or accepted.',
    'runtime_issue':ref(BASE/'pause-r1032-unresolved-runtime-boundary.json'),'manager_early_diagnostic_exposure':ref(BASE/'pause-r1032-operational-read-disclosure.json'),
    'sealing':'Candidate source bodies and rendered pages remain unopened by the manager. Small B compiler-warning fragments were incidentally visible in operational stop evidence, exactly disclosed. No scientific feedback or comparative assessment was provided to either solver. Preserve this limitation in later provenance; do not invent a pristine context.',
    'incomplete_gates':stop['pending_gates'],'live_handles':[],'all_worker_writes_stopped':True,'manager_write_boundary':'Only this final checkpoint writer remains active during creation; its actual terminal must be reported separately. No further canonical or substantive work follows.',
    'next_resume_action':['Require explicit user resume; revalidate this exact checkpoint, current native authority/settings and all affected inputs. Do not repeat the already-performed return-session Curator collection solely for this stop.', 'Use supported existing execution/Task/Plan/TASK-015 resume through the same manager; preserve all 33 requirements, 34 units, nine papers and original six-role Foundations team.', 'Assess the unresolved prepared dependency route through the existing runtime/formal owners before any shared cache/profile/adapter mutation. Generic supervisor module paths are not sufficient evidence of a supported formal chain. No repair was selected or started.', 'Preserve exact sealed partial work, real successes/failures and admitted historical native provenance. Resume unchanged same assignments through assignment.resume, current participant checkpoints and a NEW substantive release; actual changed shared inputs require stopped-team reconciliation and identical material input-before-wake rebinds.', 'Complete full independent candidates, mapped reviews/first-assessment barriers, senior selection, distinct implementation, genuine independent target and integrated formal/native acceptance, then all later original units.'],
    'native_goal':'Root owns the separate native-goal pause and reports its actual outcome; Task/Plan pause does not itself set or prove goal state.',
    'limits':'Stop checkpoint only. No new criterion completion, candidate review, formal proof validation, native job, runtime repair, memory/ontology publication, Git or external distribution.'}
# Native IDs are retained explicitly from the actual stop receipt, not inferred from role names.
for row in value['owners']:
    owner=json.loads((ROOT/row['partial_handoff']['path']).read_bytes())
    assert owner['assignment_id']==row['assignment']
    row['native_id']=owner['native_id']
result=keep('PAUSED-HANDOFF-r'+str(s['revision'])+'.json',value)
print(json.dumps({'handoff':result,'task_revision':s['revision'],'task_sha256':value['task']['current']['sha256'],'plan_revision':plan['revision'],'plan_sha256':value['plan']['current']['sha256'],'live_handles':[]}),flush=True)
