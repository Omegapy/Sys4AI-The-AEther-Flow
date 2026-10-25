"""Continue only the uncommitted pilot result, verification and plan events."""
from team import *
from track_progress import call, progress, PLAN
import ast

s = state()
assert s['revision'] == 821 and s['orchestration']['assignments']['G5-PILOT-DELIVERY']['state'] == 'completed'
assert 'G5-RESULT-PILOT-DELIVERY-R2' not in s['orchestration']['results']
failed_path = BASE / 'pilot-stage013-event-r822-exec.json'
failed = json.loads(failed_path.read_bytes())
failure = json.loads(failed['stdout'])
assert failed['returncode'] != 0 and failure['mutated'] is False and failure['recovery_required'] is False
assert failure['errors'][0]['code'] == 'ORCH_FILE'
ir = ref(str((BASE / 'pilot-stage013-manager-inspection-oct17.json').relative_to(ROOT)))
assert ir['sha256'] == 'eae7a9a936fde10528701a5508e85e2160224a755ab24b1effef3861b82f2e98'
inspection = json.loads((ROOT / ir['path']).read_bytes())
hr = inspection['handoff']
h = json.loads((ROOT / hr['path']).read_bytes())
assert artifact_ref('G5-PILOT-DELIVERY-R2-RESULT')['sha256'] == hr['sha256']
snapshot_ref = artifact_ref('G5-PILOT-DELIVERY-FINAL-SNAPSHOT-R2')
ar = ref(str((BASE / 'pilot-stage013-final-manager-assessment-oct17.json').relative_to(ROOT)))
assert json.loads((ROOT / ar['path']).read_bytes())['eligible']
terminal_ref = inspection['actual_terminal_observation']


def keep(name, data):
    with (BASE / name).open('x') as stream:
        json.dump(data, stream, indent=2)
        stream.write('\n')
    return ref(str((BASE / name).relative_to(ROOT)))


data = copy.deepcopy(failed['payload']['event']['data'])
large = [r for r in data['checks'] if (ROOT / r['path']).stat().st_size > 250000]
expected_paths = {
    'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PILOT-DELIVERY/round2/stage013/admission.json',
    'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PILOT-DELIVERY/round2/stage013/resume-20261017/admission.json',
}
assert {r['path'] for r in large} == expected_paths
for row in large:
    assert ref(row['path']) == row and row in inspection['reference_check']['refs'] and row in h['checks']
disposition = keep('pilot-stage013-bounded-evidence-disposition-oct17.json', {
    'failed_attempt': ref(str(failed_path.relative_to(ROOT))), 'observed_error': failure['errors'],
    'mutation': False, 'canonical_boundary': 821, 'unchanged_ordinary_evidence_limit_bytes': 250000,
    'retained_admissions': [{'reference': r, 'bytes': (ROOT / r['path']).stat().st_size} for r in large],
    'bounded_binding_records': [hr, ir],
    'disposition': 'Keep both complete immutable admission snapshots and their exact hashes in the final handoff and direct manager inspection. Remove only their oversized direct ordinary-ledger check references; no file, history, source check, authority gate or limit changes.'})
data['checks'] = [r for r in data['checks'] if r not in large] + [disposition]
assert all((ROOT / r['path']).stat().st_size <= 250000 for r in data['checks'])


def commit(kind, payload_data, summary):
    current = state()
    payload = {'event': {'event_id': 'G5-' + str(current['revision'] + 1), 'actor': '/root/migration_manager_g5',
                        'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'kind': kind, 'data': payload_data},
               'response': {'work_completed': [summary], 'verification_evidence': [ir['path'] + ' SHA256 ' + ir['sha256'], disposition['path']],
                            'user_response_summary': summary, 'current_summary': 'Full migration continues with the actual accepted pilot and its preserved history.',
                            'next_step': 'Finish current pilot plan tracking, then continue the complete remaining corpus scope.',
                            'blockers': [], 'open_questions': [], 'relevant_files': [hr['path'], ir['path']]}}
    argv = [PYTHON, '-B', '.agents/skills/agent-task/scripts/task_state.py', '--project-root', str(ROOT), '--format', 'json',
            'orchestrate', TASK, '--expected-revision', str(current['revision'])]
    run = subprocess.run(argv, input=json.dumps(payload), capture_output=True, text=True)
    tag = 'pilot-stage013-continuation-event-r' + str(current['revision'] + 1)
    keep(tag + '-exec.json', {'argv': argv, 'payload': payload, 'returncode': run.returncode, 'stdout': run.stdout, 'stderr': run.stderr})
    if run.returncode:
        raise RuntimeError(run.stdout + run.stderr)
    result = json.loads(run.stdout)
    keep(tag + '-receipt.json', result)
    print(json.dumps({'kind': kind, 'revision': state()['revision'], 'status': result['status']}), flush=True)


commit('result.record', data, 'Recorded the performed pilot result through bounded evidence links, preserving both full admission snapshots.')
source = ast.parse((BASE / 'integrate_pilot_stage013_oct17.py').read_text())
evidence_node = next(n for n in source.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'evidence' for t in n.targets))
evidence = ast.literal_eval(evidence_node.value)
assert len(evidence) == len(h['criteria']) == 6 and all(isinstance(x, str) for x in evidence)
a = state()['orchestration']['assignments']['G5-PILOT-DELIVERY']
commit('subtask.verify', {'subtask_id': 'PILOT-DELIVERY', 'baseline': a['baseline'], 'round': a['round'],
       'result_id': 'G5-RESULT-PILOT-DELIVERY-R2', 'acceptance_id': None,
       'artifacts': ['G5-PILOT-DELIVERY-R2-RESULT', 'G5-PILOT-DELIVERY-FINAL-SNAPSHOT-R2'],
       'criteria': [{'criterion': row['criterion'], 'evidence': text} for row, text in zip(h['criteria'], evidence)],
       'inspection': [ir, hr, terminal_ref, ar, snapshot_ref, disposition]},
       'Verified all six original pilot criteria with actual terminal delivery, current freshness and direct manager inspection.')
plan = call(['show', PLAN])['data']['canonical']
t = next(row for row in plan['tasks'] if row['task_id'] == 'TASK-013')
assert plan['revision'] == 248 and t['status'] == 'in_progress'
assert t['acceptance_criteria'] == [row['criterion'] for row in h['criteria'][3:]]
for index in range(3):
    progress('record-evidence', 'TASK-013', {'evidence_type': 'inspection', 'result_status': 'passed',
             'description': 'Criterion: ' + t['acceptance_criteria'][index] + ' Planned verification step: ' + t['verification_steps'][index],
             'locator_or_command': hr['path'] + ' SHA256 ' + hr['sha256'] + '; ' + ir['path'] + ' SHA256 ' + ir['sha256'],
             'observed_result': evidence[index + 3], 'verification_level': 'runtime_observed', 'observation_source': 'agent',
             'summary': 'Record original 013 criterion ' + str(index + 1) + ' from the actual accepted pilot and current evidence.'})
progress('update-task', 'TASK-013', {'patch': {'status': 'completed'}, 'summary': 'All original 013 criteria and planned checks passed. The accepted pilot and truthful draft note are current; the broader migration remains incomplete.'})
progress('update-task', 'TASK-014', {'patch': {'status': 'in_progress'}, 'summary': 'Begin the original complete corpus claim inventory after genuine pilot acceptance, retaining all 33 requirements, 34 units and later formalization/publication gates.'})
print(json.dumps({'task_revision': state()['revision'], 'plan': call(['show', PLAN])['plan'], 'inspection': ir}), flush=True)
