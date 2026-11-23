"""Exercise the selected provider with a disposable Task and real owner calls."""

from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import sys


WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
EVIDENCE = WORK.parents[1].relative_to(PROJECT).as_posix()
TASK_PATH = 'Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json'
TASK_ID = 'TASK-20261115-13533EC8'
EXECUTION = 'EXEC-20261115-1065D00E-R2'
WRITER = '/root/human_readable_manager_g2'
PLAN = {'path': 'Implementation_Plans/Plan_aether-flow-human-readable-research-workflow_2026-11-15_1065D00E/plan.json',
        'sha256': '7819dc02118576c85e5737911baaadfb045c4535fba425ed6af3a9e70c4cc4ac'}
SCRIPTS = '.agents/skills/agent-task/scripts'
R128 = f'{EVIDENCE}/manager/g2-capacity-stage-inputs/task-r128.json'
R720 = (
    f'{EVIDENCE}/work/family-native-builder-01/stage/part-builds/'
    '9a2b5df8abb1b8ad1fb377cd7ec90eaec6991134d5722cf876593cabb0ff74f9/owner-admission.json',
    f'{EVIDENCE}/work/family-native-builder-03/stage/part-builds/'
    '5d18fc6820e198e1551692087931519f56b67bbdfad92bcce67e3c5f93466045/owner-admission.json',
)
R720_SHA = 'c09fda75aab089f563c950629ac5d25bee3065e874a3d4d09e44022f1f22ddbd'
ORIGINALS = ('EDITION-ADMISSION', 'EDITION-CAPACITY-ANALYTICAL-READBACK', 'PART-DELIVERY-ADAPTER')


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def ref(root, relative):
    return {'path': relative, 'sha256': digest((root / relative).read_bytes())}


def encode(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def load_provider(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    provider = importlib.util.module_from_spec(spec)
    sys.modules[name] = provider
    spec.loader.exec_module(provider)
    return provider


def refused(fn, expected, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except Exception as exc:
        code = getattr(exc, 'code', type(exc).__name__)
        require(code == expected, f'Expected {expected}, received {code}: {exc}')
        return {'code': code, 'diagnostic': str(exc)}
    raise AssertionError(f'Expected refusal: {expected}')


def fixture_preflight(root, owner):
    folder = (root / TASK_PATH).parent
    state, text = owner.read_task_json(folder)
    require(not owner.validate_state_shape(state, folder, text), 'Selected fixture canonical validation failed')
    require(state['revision'] == 728, 'Unexpected starting fixture revision')
    require(digest(text.encode()) == 'd44ecd0aeccde905d702a06d1a57b667189760ca17df48ebfbd311566ac6bbdf',
            'Staged fixture starting Task changed')
    policy = owner.capacity_policy(folder)
    require(owner.state_capacity(state, folder) == owner.orch._EDITION_TASK_BYTES == 6_750_000
            and policy['intent_max_bytes'] == 7_100_000, 'Selected candidate bounds differ')
    require(owner.state_capacity(state, None) == owner.MAX_JSON_BYTES == owner.MAX_PAYLOAD_BYTES == 1_000_000,
            'Ordinary bounds differ')

    anchor_raw = (root / R128).read_bytes()
    anchor = json.loads(anchor_raw)
    require(policy['admitted_sha256'] == digest(anchor_raw)
            and owner.state_capacity(anchor, folder) == 6_750_000,
            'Selected immutable r128 capacity anchor differs')
    kept = []
    for path in R720:
        saved_raw = (root / path).read_bytes()
        saved = json.loads(saved_raw)
        aid = Path(path).parts[4]
        require(digest(saved_raw) == R720_SHA and saved['revision'] == 720
                and not owner.validate_state_shape(saved, folder, saved_raw.decode()),
                'Exact r720 admission shape differs')
        owner.orch.edition_admission_history(state, saved, aid)
        assignment = saved['orchestration']['assignments'][aid]
        scope = owner.orch.edition_work_scope(saved, saved['orchestration'], assignment, root, folder)
        require(path.startswith(scope + '/') and assignment['state'] == 'active', 'Retained assignment scope differs')
        kept.append({'ref': ref(root, path), 'assignment': aid, 'revision': 720,
                     'bytes': len(saved_raw), 'round': assignment['round'], 'scope': scope})

    missing = {}
    for sid in ORIGINALS:
        missing[sid] = refused(owner.orch.verified_current, 'ORCH_EDITION_INSPECTION_PROOF',
                                state['orchestration'], sid, state, root, folder)
    detached = deepcopy(state)
    detached['current_summary'] = 'Prospective state outside the committed Task'
    view = detached['orchestration']
    detached_error = refused(owner.orch.verified_current, 'ORCH_EDITION_INSPECTION_PROOF',
                             view, ORIGINALS[1], detached, root, folder)
    bad_writer = deepcopy(state)
    bad_writer['orchestration']['writer'] += '/wrong'
    wrong_writer_error = refused(owner.state_capacity, 'TASK_CAPACITY_ANCESTRY', bad_writer, folder)
    wrong_prefix = deepcopy(state)
    wrong_prefix['orchestration']['events'][0]['event_id'] = 'fixture-detached-event'
    wrong_prefix_error = refused(owner.state_capacity, 'TASK_CAPACITY_ANCESTRY', wrong_prefix, folder)

    over_limit = root / 'fixture-evidence-plus-one'
    try:
        with over_limit.open('xb') as stream:
            stream.write(b' ' * 250001)
        evidence_error = refused(owner.orch.evidence, 'ORCH_FILE', ref(root, over_limit.name), root)
    finally:
        over_limit.unlink()
    require((folder / 'task.json').read_text() == text, 'Preflight altered the fixture Task')
    return {'status': 'preflight_passed', 'fixture_revision': state['revision'], 'fixture_task': ref(root, TASK_PATH),
            'selected_state_bytes': owner.orch._EDITION_TASK_BYTES, 'selected_intent_bytes': policy['intent_max_bytes'],
            'ordinary_state_and_payload_bytes': owner.MAX_JSON_BYTES, 'evidence_plus_one': evidence_error,
            'r128': ref(root, R128), 'r720_owner_ancestry_and_scope': kept,
            'before_family_proof': missing, 'detached_task': detached_error,
            'detached_history': wrong_prefix_error, 'wrong_writer': wrong_writer_error}


def main():
    phase, selected = sys.argv[1:]
    root = Path(selected)
    require(root.is_relative_to(WORK) and root == Path.cwd() and root.resolve() == root,
            'Fixture root does not match the isolated working directory')
    live_task = PROJECT / TASK_PATH
    try:
        with live_task.open('rb'):
            pass
    except PermissionError as error:
        boundary = {'path': TASK_PATH, 'errno': error.errno, 'state': 'live_file_denied'}
    else:
        raise RuntimeError('Fixture confinement did not deny the actual live Task')
    owner = load_provider(root / SCRIPTS / 'task_state.py', 'isolated_task_owner')
    if phase == 'preflight':
        report = fixture_preflight(root, owner)
    else:
        raise RuntimeError('Durable owner exercises require the closed supplement and release')
    report['boundary'] = boundary
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

