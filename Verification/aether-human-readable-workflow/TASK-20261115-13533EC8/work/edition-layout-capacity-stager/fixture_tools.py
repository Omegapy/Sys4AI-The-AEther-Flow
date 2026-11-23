# Selected functions from the admitted prior owner fixture.
from contextlib import contextmanager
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
TASK_PATH = ('Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/'
             'task.json')
TASK_ID = 'TASK-20261115-13533EC8'
EXECUTION = 'EXEC-20261115-1065D00E-R2'
WRITER = '/root/human_readable_manager_g2'
PLAN = {'path': 'Implementation_Plans/Plan_aether-flow-human-readable-research-workflow_2026-11-15_1065D00E/plan.json',
        'sha256': '7819dc02118576c85e5737911baaadfb045c4535fba425ed6af3a9e70c4cc4ac'}
SCRIPTS = '.agents/skills/agent-task/scripts'
R128 = f'{EVIDENCE}/manager/g2-capacity-stage-inputs/task-r128.json'
PROOF_SUBTASK = 'EDITION-CAPACITY-LAYOUT-READBACK'
PROOF_ASSIGNMENT = 'edition-layout-capacity-check'
PROOF_RESULT = 'edition-layout-capacity-check-g2-result'
PROOF_ARTIFACT = 'g2-layout-capacity-provider-outcome'
PROOF_SCOPE = f'{EVIDENCE}/work/{PROOF_ASSIGNMENT}'
PROOF_NATIVE = f'{WRITER}/fixture_layout_capacity_readback'
ARCHIVE = f'{EVIDENCE}/director/capacity-layout-cutover'
CATALOG = f'{EVIDENCE}/manager/edition-closeout-capacity-check-catalog-r1152.json'
AUTH = {'actor': WRITER, 'execution_id': EXECUTION, 'generation': 2}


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


def save(root, relative, raw):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(raw)
    return ref(root, relative)


def state_here(owner, folder):
    state, text = owner.read_task_json(folder)
    findings = owner.validate_state_shape(state, folder, text)
    require(not findings, f'Invalid reopened Task: {findings}')
    return state, text


def event(kind, data, label):
    return {'event_id': 'fixture-layout-capacity-' + label, 'kind': kind, 'data': data, **AUTH}


def response(summary='Recorded the isolated family capacity control.'):
    return {'work_completed': ['Used the actual selected Task transaction inside the isolated fixture.'],
            'verification_evidence': ['Fixture event and response writes are verified by the Task owner.'],
            'user_response_summary': summary, 'current_summary': 'Isolated family capacity control.',
            'next_step': 'Use the fixture owner for the next check.', 'blockers': [], 'open_questions': [],
            'relevant_files': []}


def seed_responses(owner, root, state, folder):
    """Materialize the old response metadata solely for the isolated catalog."""
    payload = response('Synthetic old response metadata for fixture catalog validation.')
    stamp = state['last_response']['created_at']
    for seq in range(1, state['response_count'] + 1):
        name = owner.canonical_response_filename(seq, stamp)
        content = owner.render_response_markdown(state, state, payload, owner.canonical_response_id(seq), stamp)
        save(root, (folder / 'responses' / name).relative_to(root).as_posix(), content.encode())
    require((folder / state['last_response']['path']).is_file(), 'Exact latest response path differs')
    catalog = owner.scan_catalog(root / 'Tasks')
    owner.require_valid_catalog(catalog)
    return state['response_count']


class Driver:
    def __init__(self, root, owner):
        self.root, self.owner = root, owner
        self.folder = (root / TASK_PATH).parent
        self.tasks = root / 'Tasks'
        self.state, self.text = state_here(owner, self.folder)
        self.receipts = []

    def commit(self, kind, data, label, *, summary=None):
        old = self.state
        payload = {'event': event(kind, data, label), 'response': response() if summary is None else response(summary)}
        receipt = self.owner.response_transaction('orchestrate', self.root, self.tasks, TASK_ID,
                                                   old['revision'], payload)
        require(receipt['status'] == 'recorded' and receipt['revision_after'] == old['revision'] + 1,
                f'Owner did not commit {kind}: {receipt}')
        self.state, self.text = state_here(self.owner, self.folder)
        performed = self.state['orchestration']['events'][-1]
        require(performed['sha256'] == self.owner.orch.hash_json(payload['event'])
                and performed['data'] == data, f'Reopened event differs: {kind}')
        row = {'kind': kind, 'revision': receipt['revision_after'], 'event_sha256': performed['sha256'],
               'task': ref(self.root, TASK_PATH),
               'response': ref(self.root, Path(receipt['response_path']).relative_to(self.root).as_posix())}
        self.receipts.append(row)
        return row

    def reopen(self, sid, *, orchestration=None, state=None):
        task = self.state if state is None else state
        o = task['orchestration'] if orchestration is None else orchestration
        return self.owner.orch.verified_current(o, sid, task, self.root, self.folder)


def baseline(scope, reads, dependencies, title):
    return {'objective': title, 'requirements': ['PLAN-20261115-1065D00E r2 / TASK-007'],
            'inputs': [PLAN], 'dependencies': dependencies,
            'criteria': [title], 'category': 'generic',
            'rationale': 'One accountable worker exercises the exact isolated owner route.',
            'reads': reads, 'writes': [scope], 'protected': ['Roles', 'Tasks'],
            'authority': 'Selected disposable fixture only', 'implementation_required': True,
            'deliverable': 'One exact fixture verification artifact',
            'stop': 'Stop on observed fixture result or exact owner refusal.',
            'slots': [{'slot': 'technical', 'function': 'worker', 'perspective': title, 'solver_slot': None}]}


def reservation(driver, subtask, aid, scope):
    o = driver.state['orchestration']
    base = o['subtasks'][subtask]
    contract = base['baseline']
    role = {'name': 'project-sub-agent',
            'agents_path': 'Roles/project-sub-agent/AGENTS.md',
            'agents_sha256': '8805e75917354bc6b0c5a034f340bd95d10b446b4d71fb4cfad90b1589c404d1',
            'role_path': 'Roles/project-sub-agent/ROLE.md',
            'role_sha256': '6ee3620b8d3f1eba006d11aca44f1f2f672263cf247711031d1c78806d066547',
            'catalog': ref(driver.root, CATALOG)}
    fit = {'objective': contract['objective'], 'capabilities': ['Selected owner and evidence readback'],
           'reads': contract['reads'], 'writes': [scope], 'deliverable': contract['deliverable'],
           'tools': ['exec_command'], 'skills': [], 'authority': contract['authority'],
           'risk': 'Never leave the closed fixture.', 'stop': contract['stop'],
           'rationale': contract['rationale']}
    runtime = {'tools': ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'],
               'depth': 2, 'available_slots': 1, 'evidence': o['settings']['evidence']}
    baseline_path = driver.folder / 'artifacts/orchestration' / ('baseline_' + base['digest'] + '.json')
    context = [ref(driver.root, baseline_path.relative_to(driver.root).as_posix()), PLAN]
    return {'assignment_id': aid, 'subtask_id': subtask, 'slot': 'technical', 'role': role, 'fit': fit,
            'runtime': runtime, 'settings': o['settings'], 'context': context}


def install_fixture_proof(driver, adapter):
    owner, root = driver.owner, driver.root
    orch = owner.orch
    current = driver.state['orchestration']
    originals = []
    for _, _, _, result_pin, verify_pin in orch._EDITION_INSPECTION_RECORDS.values():
        originals.append({'result': result_pin[1], 'verification': verify_pin[1]})
    closeout = current['results'][orch._EDITION_CLOSEOUT_RESULT]
    selected = [r for r in closeout['checks'] if r['path'] in orch._EDITION_INSPECTION_OPERANDS]
    rows = [{'original': original,
             'retained': ref(root, ARCHIVE + '/preimages/' + original['path']),
             'reviewed': ref(root, ARCHIVE + '/postimages/' + original['path']),
             'installed': ref(root, original['path'])} for original in selected]
    checks = [r[key] for r in rows for key in ('retained', 'reviewed', 'installed')]
    scope_reads = [PLAN['path'], 'project.json', f'{ARCHIVE}/preimages', f'{ARCHIVE}/postimages',
                   *[r['path'] for r in selected]]
    criterion = 'Independent fixture readback of exact retained, reviewed and installed operands.'
    driver.commit('subtask.define', {'subtask_id': PROOF_SUBTASK,
                                     'baseline': baseline(PROOF_SCOPE, scope_reads, [], criterion)}, 'proof-define')
    reserve = reservation(driver, PROOF_SUBTASK, PROOF_ASSIGNMENT, PROOF_SCOPE)
    driver.commit('assignment.reserve', reserve, 'proof-reserve')
    launch = {'tool': 'collaboration.spawn_agent', 'result': {'task_name': PROOF_NATIVE}}
    driver.commit('assignment.receipt', {'assignment_id': PROOF_ASSIGNMENT, 'receipt': launch}, 'proof-receipt')
    read = {key: reserve['role'][key] for key in ('agents_sha256', 'role_sha256')}
    read['evidence'] = 'Synthetic observation of the exact role pair within the isolated fixture.'
    driver.commit('assignment.reads', {'assignment_id': PROOF_ASSIGNMENT, 'role_reads': read}, 'proof-reads')
    active = {'task_path': TASK_PATH, 'assignment': PROOF_ASSIGNMENT, 'actor': PROOF_NATIVE,
              'execution': EXECUTION, 'generation': 2}
    observed_scope = adapter.admitted_scope(active)
    require(observed_scope == root / PROOF_SCOPE, 'Active technical scope differs')
    outcome = {'schema_version': 1, 'kind': 'edition_layout_inspection_outcome',
               'originals': originals, 'replacements': rows}
    source = save(root, PROOF_SCOPE + '/outcome.json', encode(outcome))
    stopped = {'tool': 'collaboration.list_agents',
               'result': {'agents': [{'agent_name': PROOF_NATIVE, 'agent_status': 'completed'}]}}
    driver.commit('assignment.observe', {'assignment_id': PROOF_ASSIGNMENT, 'receipt': stopped,
                                         'changes': [source]}, 'proof-observe')
    driver.commit('artifact.register', {'artifact_id': PROOF_ARTIFACT, 'assignment_id': PROOF_ASSIGNMENT,
                                        'source_path': source['path']}, 'proof-artifact')
    subtask = driver.state['orchestration']['subtasks'][PROOF_SUBTASK]
    result = {'result_id': PROOF_RESULT, 'assignment_id': PROOF_ASSIGNMENT, 'acceptance_id': None,
              'baseline': subtask['digest'], 'round': 1, 'artifact_ids': [PROOF_ARTIFACT],
              'changes': [source], 'checks': checks, 'limitations': ['Synthetic native observations confined to the fixture.']}
    driver.commit('result.record', result, 'proof-result')
    verification = {'subtask_id': PROOF_SUBTASK, 'baseline': subtask['digest'], 'round': 1,
                    'result_id': PROOF_RESULT, 'acceptance_id': None, 'artifacts': [PROOF_ARTIFACT],
                    'criteria': [{'criterion': criterion, 'evidence': 'All 18 exact fixture path/hash observations.'}],
                    'inspection': checks}
    driver.commit('subtask.verify', verification, 'proof-verify')
    require(driver.reopen(PROOF_SUBTASK) == verification, 'Reopened independent verification differs')
    return {'outcome': source, 'active_scope': observed_scope.relative_to(root).as_posix(),
            'originals': originals, 'verification_sha256': orch.hash_json(verification),
            'result_sha256': orch.hash_json(result)}


@contextmanager
def swapped_file(path, alternate):
    before = path.read_bytes()
    try:
        path.write_bytes(alternate)
        yield
    finally:
        path.write_bytes(before)


def padded_state(owner, state, target):
    padded = deepcopy(state)
    values = padded['orchestration']['blockers']
    remaining = target - len(owner.task_json_encoding(padded).encode())
    while remaining > 0:
        prefix = f'Fixture padding {len(values):03d} '
        require(remaining > len(prefix) + 3, 'Cannot represent requested padding exactly')
        size = min(19_000, remaining - (3 if values else 2))
        if 0 < remaining - size - 3 < len(prefix) + 4:
            size -= 100
        values.append(prefix + 'Q' * (size - len(prefix)))
        remaining = target - len(owner.task_json_encoding(padded).encode())
    require(remaining == 0 and len(values) <= 500, 'Combined Task padding missed selected size')
    return padded


def near_bound_recovery(driver):
    owner, root, folder = driver.owner, driver.root, driver.folder
    saved = driver.state
    exact_state = padded_state(owner, saved, 10_150_000)
    exact_text = owner.task_json_text(exact_state, folder)
    require(len(exact_text.encode()) == 10_150_000, 'State write ceiling differs')
    plus_state = deepcopy(exact_state)
    plus_state['orchestration']['blockers'][-1] += 'Q'
    plus_write = refused(owner.task_json_text, 'ORCH_STATE_LIMIT', plus_state, folder)
    task_file = root / TASK_PATH
    with swapped_file(task_file, exact_text.encode()):
        _, at_limit = state_here(owner, folder)
        require(len(at_limit.encode()) == 10_150_000, 'State read did not meet the selected ceiling')
    with swapped_file(task_file, owner.task_json_encoding(plus_state).encode()):
        plus_read = refused(owner.read_task_json, 'JSON_TOO_LARGE', folder)
    unrelated = refused(owner.task_json_text, 'ORCH_STATE_LIMIT', saved, root / 'Tasks' / 'Ordinary')
    padded = padded_state(owner, saved, 10_146_000)
    owner.atomic_write_text(task_file, owner.task_json_text(padded, folder))
    driver.state, driver.text = state_here(owner, folder)
    before_rev = driver.state['revision']
    large_artifact = save(root, PROOF_SCOPE + '/fixture-combined-asset.bin', b'A' * 249000)
    bounded = event('artifact.register', {'artifact_id': 'fixture-combined-asset', 'assignment_id': PROOF_ASSIGNMENT,
                                         'source_path': large_artifact['path']}, 'combined-artifact')
    payload = {'event': bounded, 'response': response('Combined interrupt fixture. ' + 'Q' * 7032)}
    os.environ['TASK_STATE_FAULT'] = 'after_response_publish'
    try:
        owner.response_transaction('orchestrate', root, driver.tasks, TASK_ID, before_rev, payload)
    except owner.TaskError as exc:
        require(exc.code == 'TRANSACTION_INCOMPLETE' and exc.recovery_required
                and exc.details['canonical_core_committed'] is False
                and 'after_response_publish' in exc.details['diagnostic'], f'Unexpected interruption result: {exc.finding()}')
        stalled = exc.finding()
        op = exc.details['operation_id']
    else:
        raise AssertionError('Real transaction did not stop at the injected boundary')
    finally:
        os.environ.pop('TASK_STATE_FAULT')
    intent_path = driver.tasks / '.tmp' / (op + '.json')
    intent, text = owner.read_transaction_intent(intent_path, driver.tasks)
    raw_intent = text.encode()
    post = owner.task_json_text(intent['planned_state'], folder).encode()
    require(10_140_000 <= len(post) <= 10_150_000 and 10_480_000 <= len(raw_intent) <= 10_500_000,
            f'Combined interruption missed the selected near bounds: state {len(post)}, intent {len(raw_intent)}')
    require(len(raw_intent) - len(post) > 341654 and intent['pre_state_sha256'] == digest(driver.text.encode()),
            'Combined transaction did not exceed retained measured intent overhead')
    require(digest(task_file.read_bytes()) == intent['pre_state_sha256'], 'Interrupted Task preimage changed')
    require(ref(root, Path(stalled['response_path']).relative_to(root).as_posix())['sha256'] == intent['response_sha256'],
            'Published interrupted response differs from the frozen intent')
    require(ref(root, (folder / intent['artifacts'][0]['path']).relative_to(root).as_posix())['sha256']
            == large_artifact['sha256'], 'Interrupted embedded artifact did not publish exact bytes')
    frozen = save(root, '_fixture_evidence/combined-interrupted-intent.json', raw_intent)

    boundary = deepcopy(intent)
    boundary['response_content'] += 'Q' * (10_500_000 - len(raw_intent))
    boundary['response_sha256'] = digest(boundary['response_content'].encode())
    exact_intent = owner.transaction_intent_text(boundary, folder)
    require(len(exact_intent.encode()) == 10_500_000, 'Intent write ceiling differs')
    control = driver.tasks / '.tmp' / ('TXN-' + 'e' * 32 + '.json')
    try:
        control.write_text(exact_intent)
        parsed, _ = owner.read_transaction_intent(control, driver.tasks)
        require(parsed == boundary, 'Intent read at exact ceiling differs')
        boundary['response_content'] += 'Q'
        boundary['response_sha256'] = digest(boundary['response_content'].encode())
        plus_intent_write = refused(owner.transaction_intent_text, 'ORCH_INTENT_LIMIT', boundary, folder)
        control.write_text(json.dumps(boundary, ensure_ascii=False, separators=(',', ':')) + '\n')
        plus_intent_read = refused(owner.read_transaction_intent, 'JSON_TOO_LARGE', control, driver.tasks)
    finally:
        control.unlink()
    wrong_intent = {}
    for field, value in (('actor', '/wrong'), ('execution_id', 'wrong-execution'),
                         ('generation', 1), ('post_state_sha256', '0' * 64)):
        test_value = {**intent, field: value}
        wrong_intent[field] = refused(owner.transaction_intent_text, 'TASK_CAPACITY_INTENT', test_value, folder)

    reconciled = owner.reconcile_transaction(root, driver.tasks, TASK_ID, before_rev, op, actor_payload=AUTH)
    require(reconciled['status'] == 'transaction_reconciled' and reconciled['revision_after'] == before_rev + 1
            and not intent_path.exists(), 'Original interrupted transaction did not reconcile')
    retry = owner.reconcile_transaction(root, driver.tasks, TASK_ID, before_rev, op, actor_payload=AUTH)
    require(retry['status'] == 'already_reconciled', 'Recovery retry was not idempotent')
    driver.state, driver.text = state_here(owner, folder)
    require(driver.text.encode() == post and digest(post) == intent['post_state_sha256'],
            'Recovered Task differs from exact recorded post-state')
    require(driver.reopen('PART-DELIVERY-ADAPTER')['subtask_id'] == 'PART-DELIVERY-ADAPTER',
            'Retained dependent held after genuine near-bound recovery')
    return {'combined': {'state_bytes': len(post), 'intent_bytes': len(raw_intent),
                         'intent_overhead': len(raw_intent) - len(post), 'embedded_artifact_bytes': 249000,
                         'expected_revision': before_rev, 'recovered_revision': driver.state['revision'],
                         'intent': frozen, 'published_state': ref(root, TASK_PATH),
                         'recovery_status': reconciled['status'], 'recovery_retry': retry['status'],
                         'fault': 'after_response_publish',
                         'receipt': ref(root, Path(reconciled['reconciliation_receipt']).relative_to(root).as_posix())},
            'exact_state_bytes': 10_150_000, 'exact_intent_bytes': 10_500_000,
            'state_write_plus_one': plus_write, 'state_read_plus_one': plus_read, 'ordinary_scope': unrelated,
            'intent_write_plus_one': plus_intent_write, 'intent_read_plus_one': plus_intent_read,
            'intent_scope_refusals': wrong_intent}
