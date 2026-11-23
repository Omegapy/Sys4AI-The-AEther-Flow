"""Run real Task transactions with synthetic observations in the closed mirror."""

from contextlib import contextmanager
from copy import deepcopy
import importlib.util
import json
import os
from pathlib import Path
import sys


WORK = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('original_preflight', WORK / 'check_fixture.py')
preflight = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preflight)
TASK_PATH = preflight.TASK_PATH
TASK_ID = preflight.TASK_ID
EXECUTION = preflight.EXECUTION
WRITER = preflight.WRITER
PLAN = preflight.PLAN
EVIDENCE = preflight.EVIDENCE
require, digest, ref, encode, refused = (preflight.require, preflight.digest, preflight.ref,
                                        preflight.encode, preflight.refused)
PROOF_SUBTASK = 'EDITION-CAPACITY-FAMILY-READBACK'
PROOF_ASSIGNMENT = 'edition-family-capacity-check'
PROOF_RESULT = 'edition-family-capacity-check-g2-result'
PROOF_ARTIFACT = 'g2-family-capacity-provider-outcome'
PROOF_SCOPE = f'{EVIDENCE}/work/{PROOF_ASSIGNMENT}'
PROOF_NATIVE = f'{WRITER}/fixture_family_capacity_readback'
DEPENDENT_SUBTASK = 'FIXTURE-FAMILY-CAPACITY-DEPENDENT'
DEPENDENT_ASSIGNMENT = 'fixture-family-capacity-dependent'
ARCHIVE = f'{EVIDENCE}/director/capacity-family-cutover'
APP_SOURCE = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
APP_RUNTIME = '.agents/skills/ontology/explorer/assets/manifest.json'
CATALOG = f'{EVIDENCE}/manager/edition-family-capacity-stager-catalog-r730.json'
AUTH = {'actor': WRITER, 'execution_id': EXECUTION, 'generation': 2}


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
    return {'event_id': 'fixture-family-' + label, 'kind': kind, 'data': data, **AUTH}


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


def continued_retained_scope(root, adapter, state):
    report = []
    for path in preflight.R720:
        aid = Path(path).parts[4]
        a = state['orchestration']['assignments'][aid]
        binding = {'task_path': TASK_PATH, 'assignment': aid, 'actor': a['native_id'],
                   'execution': EXECUTION, 'generation': 2}
        retained = {'path': path, 'sha256': preflight.R720_SHA}
        captured = adapter.task_record(binding, retained)
        scope = adapter.retained_scope(binding, retained)
        require(captured['revision'] == 720 and scope == root / EVIDENCE / 'work' / aid,
                'Actual source-record adapter returned a different retained scope')
        other = next(p for p in preflight.R720 if p != path)
        wrong_scope = refused(adapter.retained_scope, 'RecordError', binding, ref(root, other))
        require(wrong_scope['diagnostic'] == 'owner_admission_namespace', 'Wrong retained namespace control')
        report.append({'assignment': aid, 'original': retained, 'scope': scope.relative_to(root).as_posix(),
                       'revision': captured['revision'], 'wrong_namespace': wrong_scope})
    return report


def install_fixture_proof(driver, adapter):
    owner, root = driver.owner, driver.root
    orch = owner.orch
    current = driver.state['orchestration']
    originals = []
    for _, _, _, result_pin, verify_pin in orch._EDITION_INSPECTION_RECORDS.values():
        originals.append({'result': result_pin[1], 'verification': verify_pin[1]})
    analytical = current['results'][orch._EDITION_ANALYTICAL_RESULT]
    selected = [r for r in analytical['checks'] if r['path'] in orch._EDITION_INSPECTION_OPERANDS]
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
    outcome = {'schema_version': 1, 'kind': 'edition_family_inspection_outcome',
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


def negative_controls(driver):
    state, root, orch = driver.state, driver.root, driver.owner.orch
    canonical = state['orchestration']
    admission, analytical = preflight.ORIGINALS[:2]
    checks = {}
    old_proof = f'{EVIDENCE}/work/edition-analytical-capacity-check/outcome.json'
    unused = next(r['path'] for r in canonical['subtasks'][admission]['verified'][-1]['inspection']
                  if r['path'] not in orch._EDITION_INSPECTION_OPERANDS)
    for label, path, sid, want in (
            ('installed', APP_RUNTIME, analytical, 'ORCH_EDITION_INSPECTION_PROOF'),
            ('reviewed', ARCHIVE + '/postimages/' + APP_RUNTIME, analytical, 'ORCH_EVIDENCE_CHANGED'),
            ('retained', ARCHIVE + '/preimages/' + APP_RUNTIME, analytical, 'ORCH_EVIDENCE_CHANGED'),
            ('unchanged', unused, admission, 'ORCH_EVIDENCE_CHANGED'),
            ('retained_analytical_outcome', old_proof, analytical, 'ORCH_EVIDENCE_CHANGED')):
        file = root / path
        before = file.read_bytes()
        with swapped_file(file, before[:-1] + bytes([before[-1] ^ 1])):
            checks[label] = refused(driver.reopen, want, sid)

    for section, item, field, changed in (
            ('assignments', PROOF_ASSIGNMENT, 'state', 'active'),
            ('subtasks', PROOF_SUBTASK, 'dependency_versions', {admission: '0' * 64}),
            ('results', PROOF_RESULT, 'limitations', []),
            ('artifacts', PROOF_ARTIFACT, 'sha256', '0' * 64),
            ('results', orch._EDITION_ANALYTICAL_RESULT, 'checks', []),
            ('subtasks', admission, 'verified', [])):
        trial = deepcopy(canonical)
        trial[section][item][field] = changed
        chosen = analytical if item != PROOF_SUBTASK else admission
        checks[f'trial_{section}_{item}'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF',
                                                    chosen, orchestration=trial)

    old_result = canonical['results'][orch._EDITION_ANALYTICAL_RESULT]
    reordered = list(reversed(old_result['checks']))
    checks['ordered_checks'] = refused(
        orch._current_result_references, 'ORCH_EDITION_INSPECTION_PROOF', reordered, old_result,
        state, canonical, root, driver.folder, field='checks', nonempty=True)
    old_verification = canonical['subtasks'][analytical]['verified'][-1]
    checks['ordered_inspection'] = refused(
        orch._current_result_references, 'ORCH_EDITION_INSPECTION_PROOF',
        list(reversed(old_verification['inspection'])), old_result, state, canonical, root, driver.folder,
        field='inspection', nonempty=True)
    trial = deepcopy(canonical)
    first, second = [i for i, row in enumerate(trial['events'])
                     if row['event_id'] in ('fixture-family-proof-result', 'fixture-family-proof-verify')]
    trial['events'][first], trial['events'][second] = trial['events'][second], trial['events'][first]
    checks['reordered_trial_events'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF',
                                               analytical, orchestration=trial)
    physical = deepcopy(state)
    physical['orchestration'] = trial
    distant = (root / TASK_PATH)
    with swapped_file(distant, driver.owner.task_json_text(physical, driver.folder).encode()):
        checks['reordered_committed_proof_events'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF',
                                                            analytical, state=physical)
    physical = deepcopy(state)
    selected_event = next(e for e in physical['orchestration']['events'] if e['revision'] == 497)
    selected_event['sha256'] = '0' * 64
    with swapped_file(distant, driver.owner.task_json_text(physical, driver.folder).encode()):
        checks['changed_retained_result_event'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF',
                                                          analytical, state=physical)

    require((root / TASK_PATH).read_bytes() == driver.text.encode(),
            'Bound Task bytes were not restored after negative controls')
    return checks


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
    exact_state = padded_state(owner, saved, 6_750_000)
    exact_text = owner.task_json_text(exact_state, folder)
    require(len(exact_text.encode()) == 6_750_000, 'State write ceiling differs')
    plus_state = deepcopy(exact_state)
    plus_state['orchestration']['blockers'][-1] += 'Q'
    plus_write = refused(owner.task_json_text, 'ORCH_STATE_LIMIT', plus_state, folder)
    task_file = root / TASK_PATH
    with swapped_file(task_file, exact_text.encode()):
        _, at_limit = state_here(owner, folder)
        require(len(at_limit.encode()) == 6_750_000, 'State read did not meet the selected ceiling')
    with swapped_file(task_file, owner.task_json_encoding(plus_state).encode()):
        plus_read = refused(owner.read_task_json, 'JSON_TOO_LARGE', folder)
    unrelated = refused(owner.task_json_text, 'ORCH_STATE_LIMIT', saved, root / 'Tasks' / 'Ordinary')
    padded = padded_state(owner, saved, 6_746_000)
    owner.atomic_write_text(task_file, owner.task_json_text(padded, folder))
    driver.state, driver.text = state_here(owner, folder)
    before_rev = driver.state['revision']
    large_artifact = save(root, PROOF_SCOPE + '/fixture-combined-asset.bin', b'A' * 249000)
    bounded = event('artifact.register', {'artifact_id': 'fixture-combined-asset', 'assignment_id': PROOF_ASSIGNMENT,
                                         'source_path': large_artifact['path']}, 'combined-artifact')
    payload = {'event': bounded, 'response': response('Combined interrupt fixture. ' + 'Q' * 7000)}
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
    require(6_740_000 <= len(post) <= 6_750_000 and 7_080_000 <= len(raw_intent) <= 7_100_000,
            f'Combined interruption missed the selected near bounds: state {len(post)}, intent {len(raw_intent)}')
    require(len(raw_intent) - len(post) > 333836 and intent['pre_state_sha256'] == digest(driver.text.encode()),
            'Combined transaction did not exceed retained measured intent overhead')
    require(digest(task_file.read_bytes()) == intent['pre_state_sha256'], 'Interrupted Task preimage changed')
    require(ref(root, Path(stalled['response_path']).relative_to(root).as_posix())['sha256'] == intent['response_sha256'],
            'Published interrupted response differs from the frozen intent')
    require(ref(root, (folder / intent['artifacts'][0]['path']).relative_to(root).as_posix())['sha256']
            == large_artifact['sha256'], 'Interrupted embedded artifact did not publish exact bytes')
    frozen = save(root, '_fixture_evidence/combined-interrupted-intent.json', raw_intent)

    boundary = deepcopy(intent)
    boundary['response_content'] += 'Q' * (7_100_000 - len(raw_intent))
    boundary['response_sha256'] = digest(boundary['response_content'].encode())
    exact_intent = owner.transaction_intent_text(boundary, folder)
    require(len(exact_intent.encode()) == 7_100_000, 'Intent write ceiling differs')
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
            'exact_state_bytes': 6_750_000, 'exact_intent_bytes': 7_100_000,
            'state_write_plus_one': plus_write, 'state_read_plus_one': plus_read, 'ordinary_scope': unrelated,
            'intent_write_plus_one': plus_intent_write, 'intent_read_plus_one': plus_intent_read,
            'intent_scope_refusals': wrong_intent}


def main():
    phase, selected = sys.argv[1:]
    root = Path(selected)
    require(phase == 'owner' and root == WORK / 'isolated-owner-r728' and root == Path.cwd(),
            'Select the exact fresh isolated owner fixture')
    live = preflight.PROJECT / TASK_PATH
    try:
        with live.open('rb'):
            pass
    except PermissionError as exc:
        denied = {'path': TASK_PATH, 'errno': exc.errno}
    else:
        raise AssertionError('Isolated subprocess could open the live Task')
    owner = preflight.load_provider(root / preflight.SCRIPTS / 'task_state.py', 'isolated_family_task_owner')
    adapter = preflight.load_provider(root / 'tools/physics/source_records.py', 'isolated_source_records')
    initial = preflight.fixture_preflight(root, owner)
    driver = Driver(root, owner)
    retained = continued_retained_scope(root, adapter, driver.state)
    generated_responses = seed_responses(owner, root, driver.state, driver.folder)
    dependent_scope = f'{EVIDENCE}/work/{DEPENDENT_ASSIGNMENT}'
    dependencies = ['PART-DELIVERY-ADAPTER', 'EDITION-CAPACITY-ANALYTICAL-READBACK']
    base = baseline(dependent_scope, [PLAN['path']], dependencies, 'Reopen the genuine held dependent lineages.')
    define = driver.commit('subtask.define', {'subtask_id': DEPENDENT_SUBTASK, 'baseline': base}, 'dependent-define')
    reserve = reservation(driver, DEPENDENT_SUBTASK, DEPENDENT_ASSIGNMENT, dependent_scope)
    dependency_error = refused(owner.response_transaction, 'ORCH_EDITION_INSPECTION_PROOF',
                               'orchestrate', root, driver.tasks, TASK_ID, driver.state['revision'],
                               {'event': event('assignment.reserve', reserve, 'before-proof'),
                                'response': response()})
    require((root / TASK_PATH).read_bytes() == driver.text.encode(), 'Refused reservation changed the isolated Task')
    proof = install_fixture_proof(driver, adapter)
    originals = {sid: owner.orch.hash_json(driver.reopen(sid)) for sid in preflight.ORIGINALS}
    expected = {
        'EDITION-ADMISSION': '20cab9b07ef9ec869810868523d328bc7f99d14a8f8a32cffb28693c3f96c213',
        'EDITION-CAPACITY-ANALYTICAL-READBACK': '932fc38019c51efda69bc32edebb385a512a681f164342af20a88cdcef15c8c6',
        'PART-DELIVERY-ADAPTER': '3d9e8ac17c6634d4c63720262007221f968be101485707f7c94fa3dd93d3d82d',
    }
    require(originals == expected, 'A retained verification changed identity')
    admitted = driver.commit('assignment.reserve', reserve, 'dependent-reserve')
    o = driver.state['orchestration']
    reopened = owner.orch.current_subtask(o, DEPENDENT_SUBTASK, driver.state, root, driver.folder)
    require(o['assignments'][DEPENDENT_ASSIGNMENT]['state'] == 'reserved'
            and reopened['dependency_versions'] == {sid: expected[sid] for sid in dependencies},
            'Durable dependent reservation did not reopen with the exact original dependency versions')
    continuity = {'before_proof_reservation': dependency_error, 'technical_proof': proof, 'retained': originals,
                  'dependent_define': define, 'dependent_reserve': admitted,
                  'dependency_versions': reopened['dependency_versions'], 'events': driver.receipts}
    continuity_ref = save(root, '_fixture_evidence/continuity.json', encode(continuity))
    negatives = negative_controls(driver)
    negatives_ref = save(root, '_fixture_evidence/negative-controls.json', encode(negatives))
    recovery = near_bound_recovery(driver)
    retained_after = continued_retained_scope(root, adapter, driver.state)
    require(retained_after == retained, 'Recovery changed either retained r720 scope')
    app = json.loads((root / APP_SOURCE).read_bytes())
    require(app['budgets']['output_bytes'] == 2_000_000, 'Independent App raw output bound changed')
    result = {'status': 'isolated_checks_passed', 'boundary': {'live_task_denied': denied, 'network_enabled': False},
              'initial_preflight': initial, 'fixture_response_metadata_count': generated_responses,
              'retained_r720_adapter': retained, 'retained_adapter_after_recovery': retained_after,
              'continuity': continuity, 'continuity_evidence': continuity_ref, 'negative_controls': negatives,
              'negative_evidence': negatives_ref, 'combined_recovery': recovery,
              'app': {'raw_output_bytes': app['budgets']['output_bytes'], 'private_app_exercised': False},
              'native_observations': 'Synthetic inside the isolated fixture. No tool launched native proof or dependent actors.'}
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()

