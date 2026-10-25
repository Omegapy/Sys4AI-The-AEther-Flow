"""Record the inspected terminal pilot through the existing public owners."""
from team import *
from track_progress import call, progress, PLAN

s = state()
assert s['revision'] == 818 and s['orchestration']['assignments']['G5-PILOT-DELIVERY']['state'] == 'active'
ir = ref(str((BASE / 'pilot-stage013-manager-inspection-oct17.json').relative_to(ROOT)))
assert ir['sha256'] == 'eae7a9a936fde10528701a5508e85e2160224a755ab24b1effef3861b82f2e98'
inspection = json.loads((ROOT / ir['path']).read_bytes())
hr = inspection['handoff']
assert hr['sha256'] == 'a846627497a5b117dc80afdd773dfb5e6aae70c3610aedb42cdaa05c46bce435'
h = json.loads((ROOT / hr['path']).read_bytes())
terminal_ref = inspection['actual_terminal_observation']
terminal = json.loads((ROOT / terminal_ref['path']).read_bytes())
assert terminal['handoff'] == hr
for row in [ir, hr, terminal_ref, *inspection['reference_check']['refs']]:
    assert ref(row['path']) == row, row
digest = json.loads((BASE / 'pilot-stage013-final-manager-digest-oct17.json').read_bytes())
assert digest['remaining'] == 0 and len(digest['items']) == 1
item = digest['items'][0]
assert item['message']['message_id'] == 'G5-PILOT-DELIVERY.apa_particle_pilot01'
assert ref(item['source']['path']) == item['source'] and item['reported_reading']
policy = artifact_ref('G5-POLICY-PILOT-DELIVERY')


def keep(name, value):
    with (BASE / name).open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(str((BASE / name).relative_to(ROOT)))


def board(command, name, payload):
    pr = keep(name + '-input.json', payload)
    argv = [PYTHON, '-B', '.agents/skills/collaborate/scripts/collaborate.py', '--project-root', str(ROOT),
            '--task-path', str((TASKDIR / 'task.json').relative_to(ROOT)), '--assignment', 'MANAGER-G5',
            '--actor', '/root/migration_manager_g5', '--execution', 'EXEC-LEAN-TYPST-20261010', '--generation', '5',
            '--policy-path', policy['path'], '--policy-sha256', policy['sha256'], command, '--payload-file', pr['path']]
    r = subprocess.run(argv, capture_output=True, text=True)
    keep(name + '-exec.json', {'argv': argv, 'returncode': r.returncode, 'stdout': r.stdout, 'stderr': r.stderr})
    if r.returncode:
        raise RuntimeError(r.stdout + r.stderr)
    d = json.loads(r.stdout)
    rr = keep(name + '.json', d)
    return d, rr


rows = copy.deepcopy(json.loads((BASE / 'pilot-oct17-manager-assessment.json').read_bytes())['assessments'])
for row in rows:
    row['evidence'] += [ir, hr]
    row['reason'] = ('The genuine current PUBLICATION-INPUTS R5 repair remains exact. All three actual pilot pages retain the corrected van Elst citation/reference and complete visible credit. '
                     'The actual scientific promotion and final freshness now passed, with the incomplete note still a draft. The original failed APA attempt and uncertain sender transport remain history; '
                     'this attributable decision resolves the exact shared-input finding without claiming the old notification succeeded.')
assessment, ar = board('assess', 'pilot-stage013-final-manager-assessment-oct17', {'subtask': 'PILOT-DELIVERY', 'assessments': rows})
assert assessment['eligible'] and not assessment['pending']
snapshot, snapshot_receipt = board('snapshot', 'pilot-stage013-final-manager-snapshot-oct17', {
    'operation_id': 'pilot_stage013_final_oct17', 'selected_ids': [item['message']['message_id']]})
snapshot_path = str((BASE / 'boards/PILOT-DELIVERY/collaboration/snapshots/pilot_stage013_final_oct17.json').relative_to(ROOT))
snapshot_ref = ref(snapshot_path)


def commit(kind, data, name):
    current = state()
    payload = {'event': {'event_id': 'G5-' + str(current['revision'] + 1), 'actor': '/root/migration_manager_g5',
                        'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'kind': kind, 'data': data},
               'response': {'work_completed': [name], 'verification_evidence': [ir['path'] + ' SHA256 ' + ir['sha256'], hr['path'] + ' SHA256 ' + hr['sha256']],
                            'user_response_summary': name, 'current_summary': 'Full migration continues; exact pilot evidence and actual terminal status are being integrated.',
                            'next_step': 'Complete current pilot verification and original plan tracking, then continue the remaining authorized corpus work.',
                            'blockers': [], 'open_questions': [], 'relevant_files': [hr['path'], ir['path']]}}
    argv = [PYTHON, '-B', '.agents/skills/agent-task/scripts/task_state.py', '--project-root', str(ROOT), '--format', 'json',
            'orchestrate', TASK, '--expected-revision', str(current['revision'])]
    r = subprocess.run(argv, input=json.dumps(payload), capture_output=True, text=True)
    tag = 'pilot-stage013-event-r' + str(current['revision'] + 1)
    keep(tag + '-exec.json', {'argv': argv, 'payload': payload, 'returncode': r.returncode, 'stdout': r.stdout, 'stderr': r.stderr})
    if r.returncode:
        raise RuntimeError(r.stdout + r.stderr)
    result = json.loads(r.stdout)
    keep(tag + '-receipt.json', result)
    print(json.dumps({'kind': kind, 'revision': state()['revision'], 'status': result['status']}), flush=True)


commit('assignment.observe', {'assignment_id': 'G5-PILOT-DELIVERY', 'receipt': terminal['receipt'], 'changes': [hr]},
       'Recorded the actual completed pilot native and successful terminal helper observations.')
commit('artifact.register', {'artifact_id': 'G5-PILOT-DELIVERY-R2-RESULT', 'assignment_id': 'G5-PILOT-DELIVERY', 'source_path': hr['path']},
       'Registered the exact final six-criterion pilot handoff without changing its producer attribution.')
commit('artifact.register', {'artifact_id': 'G5-PILOT-DELIVERY-FINAL-SNAPSHOT-R2', 'assignment_id': 'MANAGER-G5', 'source_path': snapshot_path},
       'Registered the exact final collaboration snapshot and attributable shared-input disposition.')
a = state()['orchestration']['assignments']['G5-PILOT-DELIVERY']
commit('result.record', {'result_id': 'G5-RESULT-PILOT-DELIVERY-R2', 'assignment_id': 'G5-PILOT-DELIVERY',
       'acceptance_id': None, 'baseline': a['baseline'], 'round': a['round'], 'artifact_ids': ['G5-PILOT-DELIVERY-R2-RESULT'],
       'changes': h['changes'], 'checks': [ir, terminal_ref, ar, snapshot_ref, *h['checks']],
       'limitations': h['limits'] + ['Actual pure promotion took 4702.084581249976 seconds and freshness 2052.0714458329603 seconds; these are separate from native and whole-document limits.']},
       'Recorded the performed current pilot implementation, preserved history, actual checks and remaining full-plan limits.')
evidence = [
    'Manager previously read the complete source and semantic review, then rechecked exact unchanged source/PDF/page bytes. The account retains the question, normalization, ordered cancellation, idempotence, concrete model, interpretation and pointwise limits; original012 evidence remains current.',
    'Exact current register, complete dependency context and correspondence retain all eight semantic dimensions and repeated claims. Actual retained query records resolve all19 labels uniquely. Genuine accepted proof/scientific/model evidence and final_delivery freshness passed with no new mathematical claim or independent self-review assertion.',
    'The real incomplete-note boundary remains applicable with exact unchanged source and validator evidence. Actual final manifest and current Research descriptor retain research_draft with empty proof coverage; the preserved attempted proof disposition was genuinely rejected.',
    'Actual public promotion13498/f74085 exit0 and separate freshness35979/1b5628 exit0 establish the exact accepted edition27f90fc and current pointer99cfd5d1. Current Research8393e199 binds it to exact proof, correspondence, dependencies, runtime and all-page review. Current818 admission and retained810 build provenance are separately preserved.',
    'All three actual PDF-derived pages were directly reviewed before resume and remain byte-identical. Equations, references, truthful status, corrected van Elst, blank author fields and visible credit are supported. Three actual main operations and three expressly reused note operations passed and were reaped; no new native operation occurred on resume.',
    'Exact original012 accepted record/pointer, interrupted edition,131 prior-stage and183 pre-resume own files and10 Research preimages remain preserved. Existing current qualified lifecycle/failure evidence and the real interrupted promotion retain their precise scope. Final bounded checks and all helper exits passed; this completes only the pilot, not the nine-paper migration.'
]
commit('subtask.verify', {'subtask_id': 'PILOT-DELIVERY', 'baseline': a['baseline'], 'round': a['round'],
       'result_id': 'G5-RESULT-PILOT-DELIVERY-R2', 'acceptance_id': None,
       'artifacts': ['G5-PILOT-DELIVERY-R2-RESULT', 'G5-PILOT-DELIVERY-FINAL-SNAPSHOT-R2'],
       'criteria': [{'criterion': row['criterion'], 'evidence': text} for row, text in zip(h['criteria'], evidence)],
       'inspection': [ir, hr, terminal_ref, ar, snapshot_ref]},
       'Verified all six original pilot criteria from current exact owner evidence and direct manager inspection.')
plan = call(['show', PLAN])['data']['canonical']
t = next(row for row in plan['tasks'] if row['task_id'] == 'TASK-013')
assert plan['revision'] == 248 and t['status'] == 'in_progress'
assert t['acceptance_criteria'] == [row['criterion'] for row in h['criteria'][3:]]
for index in range(3):
    progress('record-evidence', 'TASK-013', {'evidence_type': 'inspection', 'result_status': 'passed',
             'description': 'Criterion: ' + t['acceptance_criteria'][index] + ' Planned verification step: ' + t['verification_steps'][index],
             'locator_or_command': hr['path'] + ' SHA256 ' + hr['sha256'] + '; ' + ir['path'] + ' SHA256 ' + ir['sha256'],
             'observed_result': evidence[index + 3], 'verification_level': 'runtime_observed', 'observation_source': 'agent',
             'summary': 'Record original013 criterion ' + str(index + 1) + ' from actual accepted pilot delivery and current evidence.'})
progress('update-task', 'TASK-013', {'patch': {'status': 'completed'}, 'summary': 'All original013 criteria and planned checks passed. Exact accepted pilot and truthful draft note are current; broader migration remains incomplete.'})
progress('update-task', 'TASK-014', {'patch': {'status': 'in_progress'}, 'summary': 'Begin the original complete corpus claim inventory after genuine pilot acceptance, retaining all33requirements/34units and all later formalization/publication gates.'})
print(json.dumps({'task_revision': state()['revision'], 'plan': call(['show', PLAN])['plan'], 'inspection': ir}), flush=True)
