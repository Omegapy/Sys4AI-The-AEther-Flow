"""Exercise the candidate with real Task owner transactions in the sealed mirror."""

from copy import deepcopy
import json
from pathlib import Path
import sys


WORK = Path(__file__).resolve().parent
sys.path.insert(0, str(WORK))
import fixture_tools as ft


SIDS = ('EDITION-ADMISSION', 'EDITION-CAPACITY-ANALYTICAL-READBACK',
        'EDITION-CAPACITY-FAMILY-READBACK', 'EDITION-CAPACITY-FINAL-READBACK',
        'EDITION-CAPACITY-CLOSEOUT-READBACK', 'PART-DELIVERY-ADAPTER')
DEPENDENT = 'FIXTURE-LAYOUT-CAPACITY-DEPENDENT'
DEPENDENT_ASSIGNMENT = 'fixture-layout-capacity-dependent'
APP_PINS = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
APP_MANIFEST = '.agents/skills/ontology/explorer/assets/manifest.json'
COLLAB_TASK = '.agents/skills/collaborate/scripts/collaboration_task.py'
COLLAB_INSTALL = '.agents/skills/collaborate/scripts/collaboration_install.py'
STATE_MAX, INTENT_MAX = 11_000_000, 11_350_000
require, refused = ft.require, ft.refused


def capacity_preflight(driver, stage):
    owner, root, folder, task = driver.owner, driver.root, driver.folder, driver.state
    orch = owner.orch
    require(task['revision'] == stage['input_revision'] == 1228
            and ft.ref(root, ft.TASK_PATH) == stage['task_snapshot'], 'The fixture uses a different Task.')
    policy = owner.capacity_policy(folder)
    require(owner.state_capacity(task, folder) == orch._EDITION_TASK_BYTES == STATE_MAX
            and policy['intent_max_bytes'] == INTENT_MAX, 'Unexpected candidate capacity.')
    anchor_raw = (root / ft.R128).read_bytes()
    anchor = json.loads(anchor_raw)
    require(anchor['revision'] == policy['admitted_revision'] == 128
            and len(anchor['orchestration']['events']) == policy['events_count'] == 127
            and policy['admitted_sha256'] == ft.digest(anchor_raw)
            and owner.state_capacity(anchor, folder) == STATE_MAX
            and not owner.validate_state_shape(anchor, folder, anchor_raw.decode()), 'The r128 anchor differs.')

    denials = {}
    for field, value in (('writer', ft.WRITER + '/other'), ('execution_id', 'other-execution'),
                         ('generation', 1), ('manager_id', 'other-manager')):
        detached = deepcopy(task)
        detached['orchestration'][field] = value
        denials[field] = refused(owner.state_capacity, 'TASK_CAPACITY_ANCESTRY', detached, folder)
    detached = deepcopy(task)
    detached['orchestration']['events'][0]['event_id'] = 'changed-entry'
    denials['changed_event_prefix'] = refused(owner.state_capacity, 'TASK_CAPACITY_ANCESTRY', detached, folder)
    changed_anchor = deepcopy(anchor)
    changed_anchor['current_summary'] = 'Changed retained r128 bytes'
    denials['changed_anchor'] = refused(owner.state_capacity, 'TASK_CAPACITY_PREIMAGE', changed_anchor, folder)

    cap = owner.MAX_JSON_BYTES
    require(owner.state_capacity(task, None) == owner.MAX_PAYLOAD_BYTES == cap == 1_000_000,
            'Ordinary owner capacity changed.')
    ordinary = b'{"x":"' + b'Q' * (cap - 8) + b'"}'
    ft.save(root, '_fixture_evidence/ordinary-bound.json', ordinary)
    ordinary_path = root / '_fixture_evidence/ordinary-bound.json'
    require(len(owner.read_json_file(ordinary_path, 'ordinary fixture')[1].encode()) == cap,
            'Ordinary exact limit did not read.')
    with ft.swapped_file(ordinary_path, ordinary + b' '):
        denials['ordinary_state_plus_one'] = refused(owner.read_json_file, 'JSON_TOO_LARGE',
                                                    ordinary_path, 'ordinary fixture')
    require(len(owner.parse_json_bytes(ordinary, 'ordinary fixture request')['x']) == cap - 8,
            'Ordinary request missed the exact ceiling.')
    denials['ordinary_request_plus_one'] = refused(owner.parse_json_bytes, 'PAYLOAD_TOO_LARGE',
                                                  ordinary + b' ', 'ordinary fixture request')
    ordinary_intent = {'x': 'Q' * (cap - 9)}
    require(len(owner.transaction_intent_text(ordinary_intent).encode()) == cap,
            'Ordinary intent missed the exact ceiling.')
    denials['ordinary_intent_plus_one'] = refused(
        owner.transaction_intent_text, 'ORCH_INTENT_LIMIT', {'x': ordinary_intent['x'] + 'Q'})
    evidence = ft.save(root, '_fixture_evidence/direct-evidence.bin', b'X' * 250000)
    require(orch.evidence(evidence, root) is None, 'Ordinary evidence exact limit did not read.')
    evidence_path = root / evidence['path']
    with ft.swapped_file(evidence_path, evidence_path.read_bytes() + b'X'):
        denials['direct_evidence_plus_one'] = refused(orch.evidence, 'ORCH_FILE',
                                                     ft.ref(root, evidence['path']), root)
    orch.evidence_list([evidence] * 200)
    denials['collection_plus_one'] = refused(orch.evidence_list, 'ORCH_EVIDENCE', [evidence] * 201)
    asset = root / stage['expected_absent']
    with ft.swapped_file(asset, asset.read_bytes() + b' '):
        denials['changed_policy_pin'] = refused(owner.capacity_policy, 'TASK_CAPACITY_POLICY', folder)
    return {'limits': stage['limits'], 'anchor': ft.ref(root, ft.R128), 'refusals': denials}


def retained_admissions(driver, source_records, stage):
    rows = stage['retained_admissions']
    inventory = stage['isolated_files']
    require(len(rows) == 9, 'Wrong retained admission count.')
    checks = []
    for row in rows:
        aid, admission = row['assignment'], row['admission']
        require(inventory.get(admission['path'], {}).get('sha256') == admission['sha256'],
                'Unadmitted fixture source: ' + admission['path'])
        actual = driver.state['orchestration']['assignments'][aid]
        binding = {'task_path': ft.TASK_PATH, 'assignment': aid, 'actor': actual['native_id'],
                   'execution': ft.EXECUTION, 'generation': 2}
        saved = source_records.task_record(binding, admission)
        historical = saved['orchestration']['assignments'][aid]
        scope = source_records.retained_scope(binding, admission)
        expected_scope = driver.root / ft.EVIDENCE / 'work' / aid
        require(saved['revision'] == row['revision'] and historical['state'] == 'active'
                and scope == expected_scope and historical['round'] == actual['round'],
                'The retained assignment changed revision, round or namespace: ' + aid)
        checks.append({**row, 'bytes': inventory[admission['path']]['bytes'],
                       'round': historical['round'], 'scope': scope.relative_to(driver.root).as_posix()})
    return checks


def exact_closed(driver, stage):
    orch = driver.owner.orch
    results = driver.state['orchestration']['results']
    report = {}
    for sid in SIDS:
        lineage = stage['verified_lineage'][sid]
        verified = driver.reopen(sid)
        delivered = orch.result_current(driver.state['orchestration'], results[lineage['result_id']],
                                        driver.state, driver.root, driver.folder)
        result_sha, verification_sha = orch.hash_json(delivered), orch.hash_json(verified)
        require(verification_sha == lineage['verification_sha256']
                and result_sha == lineage['proof_events']['result.record']['body_sha256']
                and verification_sha == lineage['proof_events']['subtask.verify']['body_sha256'],
                'Changed retained result or verification: ' + sid)
        report[sid] = {'result': result_sha, 'verification': verification_sha}
    return report


def continuity(driver, records, stage):
    owner, root, orch = driver.owner, driver.root, driver.owner.orch
    absent = {sid: refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', sid) for sid in SIDS}
    scope = f'{ft.EVIDENCE}/work/{DEPENDENT_ASSIGNMENT}'
    baseline = ft.baseline(scope, [ft.PLAN['path']], list(SIDS), 'Resolve all exact retained inspections.')
    defined = driver.commit('subtask.define', {'subtask_id': DEPENDENT, 'baseline': baseline}, 'dependent-define')
    reserve = ft.reservation(driver, DEPENDENT, DEPENDENT_ASSIGNMENT, scope)
    hold = refused(owner.response_transaction, 'ORCH_EDITION_INSPECTION_PROOF', 'orchestrate', root, driver.tasks,
                   ft.TASK_ID, driver.state['revision'],
                   {'event': ft.event('assignment.reserve', reserve, 'before-proof'), 'response': ft.response()})
    require((root / ft.TASK_PATH).read_bytes() == driver.text.encode(),
            'The missing-proof refusal changed the exact committed state.')
    proof = ft.install_fixture_proof(driver, records)
    originals = exact_closed(driver, stage)
    reserved = driver.commit('assignment.reserve', reserve, 'dependent-reserve')
    reader = ft.Driver(root, owner)
    o = reader.state['orchestration']
    reopened = orch.current_subtask(o, DEPENDENT, reader.state, root, driver.folder)
    require(o['assignments'][DEPENDENT_ASSIGNMENT]['state'] == 'reserved'
            and reopened['dependency_versions'] == {sid: row['verification'] for sid, row in originals.items()}
            and o['events'][-1]['sha256'] == reserved['event_sha256']
            and ft.ref(root, ft.TASK_PATH) == reserved['task'],
            'The dependent did not durably reserve with exact dependency versions.')
    return {'before_proof': absent, 'before_proof_reserve': hold, 'active_and_completed_proof': proof,
            'originals': originals, 'defined': defined, 'reserved': reserved, 'durable_readback': reserved['task'],
            'dependency_versions': reopened['dependency_versions'], 'events': driver.receipts}


def negative_controls(driver, continuity_receipt):
    owner, root, orch = driver.owner, driver.root, driver.owner.orch
    canonical = driver.state['orchestration']
    admission, analytical, family, final, closeout = SIDS[:5]
    paths = ('capacity-analytical-cutover', 'capacity-family-cutover', 'capacity-final-cutover',
             'capacity-closeout-cutover')
    bad = {}
    current_path = root / APP_MANIFEST
    with ft.swapped_file(current_path, current_path.read_bytes() + b' '):
        bad['different_installed_bytes'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', family)
    for archive in paths:
        for name in ('preimages', 'postimages'):
            path = root / ft.EVIDENCE / 'director' / archive / name / APP_MANIFEST
            data = path.read_bytes()
            with ft.swapped_file(path, data[:-1] + bytes([data[-1] ^ 1])):
                bad[f'{archive}/{name}'] = refused(driver.reopen, 'ORCH_EVIDENCE_CHANGED', admission)
    for epoch, diagnostic in (('capacity-closeout-cutover', 'ORCH_EVIDENCE_CHANGED'),
                              ('capacity-layout-cutover', 'ORCH_EDITION_ASSET')):
        reviewed = root / ft.EVIDENCE / 'director' / epoch / 'postimages' / APP_MANIFEST
        with ft.swapped_file(reviewed, reviewed.read_bytes() + b' '):
            bad[f'{epoch}/postimage_size'] = refused(driver.reopen, diagnostic, admission)
    for name in ('preimages', 'postimages'):
        path = root / ft.ARCHIVE / name / APP_MANIFEST
        data = path.read_bytes()
        with ft.swapped_file(path, data[:-1] + bytes([data[-1] ^ 1])):
            bad[f'capacity-layout-cutover/{name}'] = refused(driver.reopen, 'ORCH_EVIDENCE_CHANGED', closeout)
    unchanged = next(r['path'] for r in canonical['subtasks'][family]['verified'][-1]['inspection']
                     if '/manager/' in r['path'])
    unchanged_path = root / unchanged
    with ft.swapped_file(unchanged_path, unchanged_path.read_bytes() + b' '):
        bad['unchanged_family_evidence'] = refused(driver.reopen, 'ORCH_EVIDENCE_CHANGED', family)

    for section, key, field, changed in (
            ('assignments', ft.PROOF_ASSIGNMENT, 'state', 'active'),
            ('subtasks', ft.PROOF_SUBTASK, 'dependency_versions', {admission: '0' * 64}),
            ('results', ft.PROOF_RESULT, 'limitations', []),
            ('artifacts', ft.PROOF_ARTIFACT, 'sha256', '0' * 64),
            ('results', orch._EDITION_FAMILY_RESULT, 'checks', []),
            ('results', orch._EDITION_FINAL_RESULT, 'checks', []),
            ('subtasks', analytical, 'verified', []),
            ('results', orch._EDITION_CLOSEOUT_RESULT, 'checks', []),
            ('assignments', ft.PROOF_ASSIGNMENT, 'fit', {}),
            ('assignments', orch._EDITION_INSPECTION_MANAGER, 'context', []),
            ('subtasks', ft.PROOF_SUBTASK, 'verified', [])):
        trial = deepcopy(canonical)
        trial[section][key][field] = changed
        bad[f'trial_{section}_{key}_{field}'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', family,
                                                 orchestration=trial)
    for name, originals in (('checks', canonical['results'][orch._EDITION_FINAL_RESULT]['checks']),
                            ('inspection', canonical['subtasks'][final]['verified'][-1]['inspection'])):
        bad['reordered_final_' + name] = refused(
            orch._current_result_references, 'ORCH_EDITION_INSPECTION_PROOF', list(reversed(originals)),
            canonical['results'][orch._EDITION_FINAL_RESULT], driver.state, canonical, root, driver.folder,
            field=name, nonempty=True)
    for name, originals in (('checks', canonical['results'][orch._EDITION_CLOSEOUT_RESULT]['checks']),
                            ('inspection', canonical['subtasks'][closeout]['verified'][-1]['inspection'])):
        bad['reordered_closeout_' + name] = refused(
            orch._current_result_references, 'ORCH_EDITION_INSPECTION_PROOF', list(reversed(originals)),
            canonical['results'][orch._EDITION_CLOSEOUT_RESULT], driver.state, canonical, root, driver.folder,
            field=name, nonempty=True)
    for revision in (497, 771, 989, 995, 996, *range(1152, 1160)):
        physical = deepcopy(driver.state)
        changed = next(row for row in physical['orchestration']['events'] if row['revision'] == revision)
        changed['sha256'] = '0' * 64
        with ft.swapped_file(root / ft.TASK_PATH, owner.task_json_text(physical, driver.folder).encode()):
            bad[f'changed_retained_event_r{revision}'] = refused(
                driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', family, state=physical)
    physical = deepcopy(driver.state)
    events = physical['orchestration']['events']
    positions = [i for i, row in enumerate(events)
                 if row['event_id'] in ('fixture-layout-capacity-proof-result', 'fixture-layout-capacity-proof-verify')]
    first, second = positions
    events[first], events[second] = events[second], events[first]
    bad['trial_proof_event_order'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', family,
                                             orchestration=physical['orchestration'])
    with ft.swapped_file(root / ft.TASK_PATH, owner.task_json_text(physical, driver.folder).encode()):
        bad['persisted_proof_event_order'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', family,
                                                     state=physical)
    physical = deepcopy(driver.state)
    wrong = next(row for row in physical['orchestration']['events']
                 if row['event_id'] == 'fixture-layout-capacity-proof-verify')
    wrong['actor'] = ft.PROOF_NATIVE
    wrong['sha256'] = orch.hash_json({k: v for k, v in wrong.items() if k not in ('sha256', 'revision')})
    with ft.swapped_file(root / ft.TASK_PATH, owner.task_json_text(physical, driver.folder).encode()):
        bad['persisted_layout_proof_wrong_event_actor'] = refused(
            driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', closeout, state=physical)
    physical = deepcopy(driver.state)
    view = physical['orchestration']
    later = {**view['results'][orch._EDITION_FINAL_RESULT], 'result_id': 'fixture-later-final-result'}
    view['results'][later['result_id']] = later
    envelope = ft.event('result.record', later, 'later-final-result')
    view['events'].append({**envelope, 'sha256': orch.hash_json(envelope), 'revision': physical['revision'] + 1})
    with ft.swapped_file(root / ft.TASK_PATH, owner.task_json_text(physical, driver.folder).encode()):
        bad['unverified_later_final_result'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF',
                                                       admission, state=physical)
    physical = deepcopy(driver.state)
    view = physical['orchestration']
    later = {**view['results'][ft.PROOF_RESULT], 'result_id': 'fixture-later-layout-result'}
    view['results'][later['result_id']] = later
    envelope = ft.event('result.record', later, 'later-layout-result')
    view['events'].append({**envelope, 'sha256': orch.hash_json(envelope), 'revision': physical['revision'] + 1})
    with ft.swapped_file(root / ft.TASK_PATH, owner.task_json_text(physical, driver.folder).encode()):
        bad['unverified_later_layout_result'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF',
                                                         closeout, state=physical)

    altered = deepcopy(driver.state)
    altered['current_summary'] = 'Detached copy without a matching canonical state.'
    bad['detached_state'] = refused(driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', final, state=altered)
    altered = deepcopy(driver.state)
    prior_native = canonical['assignments']['edition-final-capacity-check']['native_id']
    altered['orchestration']['assignments'][ft.PROOF_ASSIGNMENT]['native_id'] = prior_native
    with ft.swapped_file(root / ft.TASK_PATH, owner.task_json_text(altered, driver.folder).encode()):
        bad['reused_original_native_producer'] = refused(
            driver.reopen, 'ORCH_EDITION_INSPECTION_PROOF', final, state=altered)

    current_result = canonical['results'][ft.PROOF_RESULT]
    current_verify = canonical['subtasks'][ft.PROOF_SUBTASK]['verified'][-1]
    outcome_path = root / continuity_receipt['active_and_completed_proof']['outcome']['path']
    outcome = json.loads(outcome_path.read_bytes())
    with ft.swapped_file(outcome_path, outcome_path.read_bytes() + b' '):
        bad['changed_live_proof_source'] = refused(driver.reopen, 'ORCH_EVIDENCE_CHANGED', final)
    immutable = driver.folder / canonical['artifacts'][ft.PROOF_ARTIFACT]['path']
    with ft.swapped_file(immutable, immutable.read_bytes() + b' '):
        bad['changed_registered_proof'] = refused(driver.reopen, 'ORCH_ARTIFACT_CHANGED', final)
    held = immutable.with_name(immutable.name + '.fixture-withheld')
    require(not held.exists(), 'Proof withholding control already exists.')
    immutable.rename(held)
    try:
        bad['missing_registered_proof'] = refused(driver.reopen, 'ORCH_FILE', final)
    finally:
        held.rename(immutable)
    extras = {**outcome, 'unsupported': True}
    bad['unknown_outcome_field'] = refused(orch._edition_kind, 'ORCH_FIELDS', extras,
                                           'edition_layout_inspection_outcome', 'originals replacements', version=1)
    seq = outcome['replacements']
    grants = canonical['assignments'][ft.PROOF_ASSIGNMENT]['fit']['reads']
    recent = [row['original'] for row in seq]
    for label, replacements in (('reordered_layout_rows', list(reversed(seq))),
                                ('mixed_layout_identity', [{**seq[0], 'original': seq[1]['original']}, *seq[1:]]),
                                ('extra_layout_row_field', [{**seq[0], 'unexpected': True}, *seq[1:]])):
        bad[label] = refused(orch._edition_inspection_replacements, 'ORCH_EDITION_INSPECTION_PROOF',
                              root, recent, replacements, ft.ARCHIVE, grants, current_result, current_verify)
    bad['unordered_layout_checks'] = refused(
        orch._edition_inspection_replacements, 'ORCH_EDITION_INSPECTION_PROOF',
        root, recent, seq, ft.ARCHIVE, grants,
        {**current_result, 'checks': list(reversed(current_result['checks']))}, current_verify)
    bad['unordered_layout_inspection'] = refused(
        orch._edition_inspection_replacements, 'ORCH_EDITION_INSPECTION_PROOF',
        root, recent, seq, ft.ARCHIVE, grants, current_result,
        {**current_verify, 'inspection': list(reversed(current_verify['inspection']))})

    prior = next(row for row in canonical['events'] if row['event_id'] == 'fixture-layout-capacity-dependent-define')
    for label, event, code in (
            ('duplicate_event', ft.event(prior['kind'], prior['data'], 'dependent-define'), 'ORCH_DUPLICATE_EVENT'),
            ('unowned_event', {**ft.event(prior['kind'], prior['data'], 'unowned'), 'actor': ft.PROOF_NATIVE}, 'ORCH_WRITER')):
        bad[label] = refused(owner.response_transaction, code, 'orchestrate', root, driver.tasks,
                             ft.TASK_ID, driver.state['revision'], {'event': event, 'response': ft.response()})
    require((root / ft.TASK_PATH).read_bytes() == driver.text.encode(), 'A refusal changed the persisted fixture Task.')
    return bad


def private_app_readback(driver, stage, private_root):
    root = driver.root
    provider_path = private_root / ft.SCRIPTS / 'task_state.py'
    private = ft.load_provider(provider_path, 'isolated_private_app_task_owner')
    prior = sys.argv[0]
    try:
        sys.argv[0] = str(provider_path)
        require(private.orch._edition_inspection_provider(root), 'The sealed private App Task owner was refused.')
        results = exact_closed(ft.Driver(root, private), stage)
        raw_limit = json.loads((root / APP_PINS).read_bytes())['budgets']['output_bytes']
        status = private.command_status(root, driver.tasks, 3)
        listed = private.command_list(root, driver.tasks, None)
        shown = private.command_show(root, driver.tasks, ft.TASK_ID)
        continuation = private.command_show(root, driver.tasks, ft.TASK_ID, continuation=True)
        values = {'status': status, 'list': listed, 'show': shown, 'continue': continuation}
        sizes = {label: len((json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())
                 for label, value in values.items()}
        require(all(value['status'] == 'ok' for value in values.values())
                and continuation['continuation']['revision'] == driver.state['revision']
                and sizes['show'] > raw_limit == 2_000_000
                and all(sizes[label] < raw_limit for label in ('status', 'list', 'continue')),
                'The private owner no longer meets the App raw-result boundary.')
        sys.argv[0] = str(root / ft.SCRIPTS / 'task_state.py')
        require(not private.orch._edition_inspection_provider(root), 'Detached private App entry was accepted.')
        detached = refused(ft.Driver(root, private).reopen, 'ORCH_EVIDENCE_CHANGED', SIDS[2])
    finally:
        sys.argv[0] = prior
    return {'private_binding': True, 'originals': results, 'raw_bytes': sizes,
            'app_raw_limit_bytes': raw_limit, 'detached_private_entry': detached,
            'runtime_manifest': 'Fixture sentinel. The Director still owns the strict App build and runtime publication.'}


def main():
    root, private_root, stage_path = (Path(arg) for arg in sys.argv[1:])
    require(root == Path.cwd() and root.parent == WORK and private_root.parent == WORK and stage_path.parent == WORK,
            'The owner fixture is not selected inside the exact assigned root.')
    try:
        with (ft.PROJECT / ft.TASK_PATH).open('rb'):
            pass
    except PermissionError as exc:
        boundary = {'known_live_task_open_denied': True, 'errno': exc.errno}
    else:
        raise RuntimeError('The fixture process could open the known live Task.')
    stage = json.loads(stage_path.read_bytes())
    owner = ft.load_provider(root / ft.SCRIPTS / 'task_state.py', 'isolated_layout_task_owner')
    install = ft.load_provider(root / COLLAB_INSTALL, 'isolated_layout_collaboration_installer')
    profiles = install.owner_profiles((root / COLLAB_TASK).read_bytes())
    profile_pin = ft.digest(json.dumps(profiles, sort_keys=True, separators=(',', ':')).encode())
    require(profile_pin == stage['collaboration_provider_profiles_sha256'], 'The collaboration installer rejected the pin set.')
    source_records = ft.load_provider(root / 'tools/physics/source_records.py', 'isolated_source_records')
    selected = source_records.task_provider()
    require(selected._collaboration_profile == 'current', 'The exact collaboration Task closure did not load.')
    driver = ft.Driver(root, owner)
    capacity = capacity_preflight(driver, stage)
    admissions = retained_admissions(driver, source_records, stage)
    synthetic_count = ft.seed_responses(owner, root, driver.state, driver.folder)
    continued = continuity(driver, source_records, stage)
    ft.save(root, '_fixture_evidence/continuity.json', ft.encode(continued))
    negative = negative_controls(driver, continued)
    ft.save(root, '_fixture_evidence/negative-controls.json', ft.encode(negative))
    private = private_app_readback(driver, stage, private_root)
    recovery = ft.near_bound_recovery(driver)
    require(exact_closed(driver, stage) == continued['originals'], 'Recovery changed a retained inspection.')
    require(retained_admissions(driver, source_records, stage) == admissions, 'Recovery changed a retained admission.')
    report = {'status': 'isolated_owner_checks_passed', 'isolated_invocation_root': str(root),
              'fixture_task': stage['task_snapshot'], 'boundary': boundary, 'capacity': capacity,
              'collaboration_provider': {'loaded_profile': selected._collaboration_profile,
                                         'installer_profiles_sha256': profile_pin},
              'synthetic_response_metadata': synthetic_count, 'native_observations': 'Synthetic fixture only.',
              'retained_admissions': admissions, 'continuity': continued, 'negative_controls': negative,
              'private_app_task_owner': private, 'recovery': recovery, 'recovered_state': ft.ref(root, ft.TASK_PATH)}
    ft.save(root, '_fixture_evidence/owner-readback.json', ft.encode(report))
    print(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
