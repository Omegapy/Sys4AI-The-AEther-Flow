"""Conditional serial tracking after actual current R8 verification and assessment."""
from team import *
from track_progress import CMD, PLAN, AUTH
import time

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

s = state()
o = s['orchestration']
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert o['stage'] == 'active'
v = owner.verified_current(o, 'PROJECTOR', s, ROOT, TASKDIR)
assert v['result_id'] == 'G5-RESULT-PROJECTOR-R8' and v['round'] == 8
assert v['acceptance_id'] == 'G5-ACCEPTANCE-PROJECTOR-R8'
assert v['baseline'] == o['subtasks']['PROJECTOR']['digest']
assert o['assignments']['G5-PROJECTOR-IMPL']['state'] == 'completed'
assert 'G5-PROJECTOR-IMPL-R8-RESULT' in v['artifacts']
ir = ref(BASE / 'projector-final-four-module-r8-manager-inspection.json')
inspection = json.loads((ROOT / ir['path']).read_bytes())
assert inspection['status'] == 'passed' and ir in v['inspection']
handoff = inspection['handoff']
assert ref(handoff['path']) == handoff
canonical = artifact_ref('G5-PROJECTOR-IMPL-R8-RESULT')
assert canonical['sha256'] == handoff['sha256']
assert (ROOT / canonical['path']).read_bytes() == (ROOT / handoff['path']).read_bytes()
assessment_ref = ref(BASE / 'projector-final-four-module-r8-manager-assessment.json')
assessment = json.loads((ROOT / assessment_ref['path']).read_bytes())
assert assessment['eligible'] and not assessment['pending']
sequence = 0


def call_exact(label, args, payload=None):
    global sequence
    sequence += 1
    argv = CMD + args
    start = time.monotonic()
    r = subprocess.run(argv, input=json.dumps(payload) if payload is not None else None,
                       capture_output=True, text=True)
    p = BASE / ('projector-four-module-r8-plan-' + str(sequence).zfill(2) + '-' + label + '.json')
    with p.open('x') as f:
        json.dump({'argv': argv, 'payload': payload, 'returncode': r.returncode,
                   'seconds': time.monotonic() - start, 'stdout': r.stdout,
                   'stderr': r.stderr}, f, indent=2)
        f.write('\n')
    out = json.loads(r.stdout)
    assert r.returncode == 0 and out['status'] == 'ok', ref(p)
    return out


initial = call_exact('initial', ['show', PLAN])
assert initial['plan']['revision'] == 433 and initial['plan']['sha256'] == 'ba9c49a3ad33655f52660891caa3704235fbda22e5577a75f8944d36f93bc8bc'
plan = initial['data']['canonical']
assert len(plan['requirements']) == 33 and len(plan['tasks']) == 34
ids = [x['task_id'] for x in plan['tasks']]
definition_keys = ['task_id', 'action', 'dependencies', 'acceptance_criteria',
                   'verification_steps', 'target_artifacts', 'requirement_ids']
definitions = [{k: x.get(k) for k in definition_keys} for x in plan['tasks']]


def preserve_scope(current):
    assert current['requirements'] == plan['requirements']
    assert [x['task_id'] for x in current['tasks']] == ids
    assert [{k: x.get(k) for k in definition_keys} for x in current['tasks']] == definitions


def progress_exact(label, command, task, payload):
    before = call_exact(label + '-before', ['show', PLAN])
    preserve_scope(before['data']['canonical'])
    metadata = before['plan']
    call_exact(label + '-apply', [command, PLAN, task,
               '--expect-revision', str(metadata['revision']),
               '--expect-sha256', metadata['sha256'], '--input', '-'],
               dict(payload, authority_basis=AUTH))
    after = call_exact(label + '-after', ['show', PLAN])
    assert after['plan']['revision'] == metadata['revision'] + 1
    preserve_scope(after['data']['canonical'])
    call_exact(label + '-validate', ['validate', PLAN])
    print(json.dumps({'operation': command, 'task': task,
                      'revision': after['plan']['revision'],
                      'validation': after['plan']['validation_status']}), flush=True)
    return after


unit = next(x for x in plan['tasks'] if x['task_id'] == 'TASK-009')
assert unit['status'] == 'in_progress'
assert unit['acceptance_criteria'] == [x['criterion'] for x in v['criteria']]
assert len(unit['verification_steps']) == len(v['criteria']) == 3
assert next(x for x in plan['tasks'] if x['task_id'] == 'TASK-012')['status'] == 'blocked'
for index, (criterion, step) in enumerate(zip(v['criteria'], unit['verification_steps']), 1):
    progress_exact('criterion-' + str(index), 'record-evidence', 'TASK-009', {
        'evidence_type': 'inspection', 'result_status': 'passed',
        'description': 'Criterion: ' + criterion['criterion'] + ' Planned verification: ' + step,
        'locator_or_command': ir['path'] + ' SHA256 ' + ir['sha256'] + '; '
        + handoff['path'] + ' SHA256 ' + handoff['sha256'],
        'observed_result': criterion['evidence']
        + ' Current R8 native production, genuine separate integrated review and actual final '
        'positive/causal-negative/restoration/resource observations remain distinct from historical runs.',
        'verification_level': 'runtime_observed', 'observation_source': 'agent',
        'summary': 'Record exact current original009 criterion ' + str(index)
        + ' after the complete R8 six-function workflow and actual stopped implementation.'
    })
progress_exact('complete009', 'update-task', 'TASK-009', {
    'patch': {'status': 'completed', 'blocker_reason': None},
    'summary': 'Original009 current R8 evidence verified: current integrated native/typed production, '
    'genuine distinct scientific/nonvacuity review, real positive acceptance and both intended '
    'causal errors, exact same-file restoration, final positive reopening and measured twelve-operation '
    'resource judgment under unchanged limits. Scientific limits and all later migration scope remain.'
})
final = progress_exact('resume012', 'update-task', 'TASK-012', {
    'patch': {'status': 'in_progress', 'blocker_reason': None},
    'summary': 'Current original009 and delivery prerequisites restored. Continue the same pilot owner '
    'for affected result/correspondence/native-delivery bindings under original012 then separately013. '
    'Preserve prior outcomes, original two write roots and all six criteria. Original014 corpus links, '
    'sealed015 Foundations and every later unit remain in the full authorized scope.'
})
print(json.dumps({'plan_revision': final['plan']['revision'],
                  'plan_status': final['plan']['plan_status'],
                  'task_verification': v['result_id'],
                  'assessment': assessment_ref,
                  'next': 'Same-owner pilot successor/current admission; this helper dispatches nobody.'}),
      flush=True)
