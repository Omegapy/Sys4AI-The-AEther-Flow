"""Serial plan evidence/completion and original013 activation after actual012."""
from team import *
from track_progress import CMD, PLAN, AUTH
import time

s = state()
assert s['revision'] == 985
a = s['orchestration']['assignments']['G5-PILOT-DELIVERY']
assert a['state'] == 'active' and a['round'] == 3
artifact = artifact_ref('G5-PILOT-DELIVERY-STAGE012-R3')
assert artifact['sha256'] == 'ed5eb383b524ef791a83c34d2134702f57263c179d9488f102e764f685f80fdf'
inspection = ref(BASE / 'pilot-stage012-manager-inspection-round3.json')
assert inspection['sha256'] == 'bde7ce002c8e03339054edfff52e484ab44d29c6798f81f67ae7f245f4a4b74e'
assessment = json.loads((BASE / 'pilot-stage012-manager-assessment-round3.json').read_bytes())
assert assessment['eligible'] and not assessment['pending']
sequence = 0
def call_exact(label, args, payload=None):
    global sequence
    sequence += 1
    argv = CMD + args
    started = time.monotonic()
    result = subprocess.run(argv, input=json.dumps(payload) if payload is not None else None,
                            capture_output=True, text=True)
    path = BASE / ('pilot-r3-012-plan-' + str(sequence).zfill(2) + '-' + label + '.json')
    with path.open('x') as f:
        json.dump({'argv': argv, 'payload': payload, 'returncode': result.returncode,
                   'seconds': time.monotonic() - started, 'stdout': result.stdout,
                   'stderr': result.stderr}, f, indent=2)
        f.write('\n')
    value = json.loads(result.stdout)
    assert result.returncode == 0 and value['status'] == 'ok', ref(path)
    return value

def progress_exact(label, command, task, payload):
    before = call_exact(label + '-before', ['show', PLAN])
    metadata = before['plan']
    call_exact(label + '-apply', [command, PLAN, task,
               '--expect-revision', str(metadata['revision']),
               '--expect-sha256', metadata['sha256'], '--input', '-'],
               dict(payload, authority_basis=AUTH))
    after = call_exact(label + '-after', ['show', PLAN])
    call_exact(label + '-validate', ['validate', PLAN])
    print(json.dumps({'operation': command, 'task': task,
                      'revision': after['plan']['revision'],
                      'validation': after['plan']['validation_status']}), flush=True)
    return after

initial = call_exact('initial', ['show', PLAN])
plan = initial['data']['canonical']
assert plan['revision'] == 294 and plan['status'] == 'in_progress'
units = {row['task_id']: row for row in plan['tasks']}
unit = units['TASK-012']
assert unit['status'] == 'in_progress' and units['TASK-013']['status'] == 'blocked'
assert unit['acceptance_criteria'] == s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria'][:3]
assert len(unit['verification_steps']) == 3
observations = [
    'The same current owner completed the full ordered writing/role/material reads. Manager read the complete unchanged exposition/note and current semantic sidecar. The account explains real-vector-space premises, positive c, ordered bilinear cancellation, idempotence, concrete model, interpretation and pointwise limits without a tactic transcript. Actual current two-page draft and separate note were reviewed.',
    'Current accountable correspondence covers all eight dimensions and repeated abstract/body/conclusion claims against formal21dde93d, current Target R8 and genuine distinct RB round6 leaves. Both exact statements and scientific scope are unchanged; idempotence retains its refreshed orthogonality dependency identity. Actual native queries uniquely resolve all fifteen main and four note labels. Current citation/reference preserve van Elst. No symmetry, universal dimension, dynamics, source recovery or dimensional type-system theorem is added.',
    'Current public producer and promotion accepted the complete unchanged note only as research_draft, with no formal evidence, result references or correspondence authority; all three selected pages visibly retain their proper scope. The prior no-proof rejection remains explicitly historical under unchanged records_v2 semantics, not a new execution. Genuine current draft promotion, exact links, blank authors, preserved visible credit and actual terminal returns are inspected. Original013 scientific acceptance and final all-six verification remain separate.'
]
for index, (criterion, step, observation) in enumerate(
        zip(unit['acceptance_criteria'], unit['verification_steps'], observations), 1):
    progress_exact('criterion-' + str(index), 'record-evidence', 'TASK-012', {
        'evidence_type': 'inspection', 'result_status': 'passed',
        'description': 'Criterion: ' + criterion + ' Planned verification: ' + step,
        'locator_or_command': artifact['path'] + ' SHA256 ' + artifact['sha256'] +
                              '; ' + inspection['path'] + ' SHA256 ' + inspection['sha256'],
        'observed_result': observation,
        'verification_level': 'runtime_observed', 'observation_source': 'agent',
        'summary': 'Record current original012 criterion ' + str(index) + ' from the completed round3 source/correspondence and genuine draft handoff.'
    })
progress_exact('complete012', 'update-task', 'TASK-012', {
    'patch': {'status': 'completed', 'blocker_reason': None},
    'summary': 'All three original012 criteria are current after actual source/correspondence review, draft build/promotion, every-page inspection and terminal handoff. Prior history and later scientific acceptance remain distinct.'
})
final = progress_exact('activate013', 'update-task', 'TASK-013', {
    'patch': {'status': 'in_progress', 'blocker_reason': None},
    'summary': 'Activate the original scientific pilot delivery after genuine current012 completion. Continue the same active owner and exact contract only after explicit second-stage release; require the real accepted-result route, freshness, all-page evidence and admitted non-TeX execution. Full later corpus/Foundation/nine-paper scope remains.'
})
print(json.dumps({'task_revision': state()['revision'], 'plan_revision': final['plan']['revision'],
                  'next': 'Issue explicit original013 release to the same live pilot owner; no dispatch by this script.'}), flush=True)
