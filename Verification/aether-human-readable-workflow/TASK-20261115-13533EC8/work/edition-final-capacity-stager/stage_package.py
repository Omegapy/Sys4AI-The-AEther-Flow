"""Stage the final capacity candidate from the closed r967 fixture."""

import ast
import json
from hashlib import sha256
from pathlib import Path


WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
MANAGER = WORK.parents[1] / 'manager'
SOURCE = MANAGER / 'g2-family-final-capacity-inputs-r967'
INPUT_SHA = 'e17965634f27e4927cbbd4d91669e4dc953b306a7c577523554542e25768635d'
BUDGET_SHA = 'ba3eee550745c1133d8a3f3fd430882848fd1eaaccf3d779034f2cefc7e83409'
CONTRACT_SHA = '6aa13a53917f60201c18b5651cb36bb5ad24f7c2000d499a5849844cd892b58b'
STATE_MAX = 8_050_000
INTENT_MAX = 8_400_000
PROJECT_EVIDENCE = WORK.parents[1].relative_to(PROJECT).as_posix()
ARCHIVE = f'{PROJECT_EVIDENCE}/director/capacity-final-cutover'
PRIOR_ARCHIVE = f'{PROJECT_EVIDENCE}/director/capacity-family-cutover'

# Reuse the exact scoped descriptor reader/writer and unique-anchor editor.
prior = WORK.parent / 'edition-family-capacity-stager/stage_package.py'
prior_raw = prior.read_bytes()
if sha256(prior_raw).hexdigest() != 'cf1b66341c514b84887a63b939dc397f1c63611f7f72058f12e9792cf9b169d0':
    raise ValueError('The approved staging utility changed.')
utilities = {'__file__': str(prior), '__name__': 'bound_stage_utilities'}
exec(compile(prior_raw, str(prior), 'exec'), utilities)
compact, digest, encode, members, put, read, replace_once, require, symbol = (
    utilities[name] for name in
    ('compact', 'digest', 'encode', 'members', 'put', 'read', 'replace_once', 'require', 'symbol'))


def candidate_orchestration(before, manifest, task):
    source = before.decode()
    source = replace_once(source, '_EDITION_TASK_BYTES = 6_750_000', '_EDITION_TASK_BYTES = 8_050_000')
    begin = source.index('_EDITION_INSPECTION_MANAGER =')
    end = source.index('def _current_result_references(', begin)
    original = source[begin:end]
    block = original

    block = replace_once(block, '_EDITION_INSPECTION_OPERANDS = frozenset((', '_EDITION_INSPECTION_OPERANDS = (')
    block = replace_once(block, '))\n_EDITION_INSPECTION_ARCHIVE', ')\n_EDITION_INSPECTION_ARCHIVE')
    block = replace_once(block, "    need(len(selected) == len(_EDITION_INSPECTION_OPERANDS)\n"
                         "         and {ref['path'] for ref in selected} == _EDITION_INSPECTION_OPERANDS,",
                         "    need(tuple(ref['path'] for ref in selected) == _EDITION_INSPECTION_OPERANDS,")

    original_family = manifest['verified']['EDITION-CAPACITY-FAMILY-READBACK']
    result_id = original_family['result_id']
    record = (
        'EDITION-CAPACITY-FAMILY-READBACK', original_family['assignment'], ('checks', 'inspection'),
        *((p['revision'], p['body_sha256'], p['sha256']) for p in
          (original_family['proof_events'][key] for key in ('result.record', 'subtask.verify'))),
    )
    for kind, (revision, body_hash, event_hash) in zip(('result.record', 'subtask.verify'), record[3:], strict=True):
        event = next(event for event in task['orchestration']['events'] if event['revision'] == revision)
        require(event['kind'] == kind and event['sha256'] == event_hash and digest(compact(event['data'])) == body_hash,
                f'Unverified family event source for {kind}.')
    family_record = (
        f'    {result_id!r}: (\n'
        f'        {record[0]!r}, {record[1]!r}, {record[2]!r},\n'
        f'        ({record[3][0]}, {record[3][1]!r},\n'
        f'         {record[3][2]!r}),\n'
        f'        ({record[4][0]}, {record[4][1]!r},\n'
        f'         {record[4][2]!r}),\n'
        '    ),\n'
    )
    anchor = '_EDITION_ADMISSION_RESULT, _EDITION_ANALYTICAL_RESULT = _EDITION_INSPECTION_RECORDS'
    block = replace_once(block, '}\n' + anchor, family_record + '}\n' +
                         '_EDITION_ADMISSION_RESULT, _EDITION_ANALYTICAL_RESULT, _EDITION_FAMILY_RESULT = _EDITION_INSPECTION_RECORDS')
    block = replace_once(block, f"    {result_id!r}, 'g2-family-capacity-provider-outcome',",
                         "    _EDITION_FAMILY_RESULT, 'g2-family-capacity-provider-outcome',")
    family_events = [e for e in task['orchestration']['events'] if 765 <= e['revision'] <= 772]
    require([e['kind'] for e in family_events] == [
        'subtask.define', 'assignment.reserve', 'assignment.receipt', 'assignment.reads',
        'assignment.observe', 'artifact.register', 'result.record', 'subtask.verify'], 'Wrong family proof event order.')
    for event in family_events:
        payload = {k: v for k, v in event.items() if k not in ('sha256', 'revision')}
        require(digest(compact(payload)) == event['sha256'], 'Wrong family proof event digest.')
    end_constants = '_EDITION_FAMILY_ARCHIVE = str(Path(_EDITION_WORK).parent / \'director/capacity-family-cutover\')'
    new_constants = """_EDITION_FINAL_PROOF = (
    'EDITION-CAPACITY-FINAL-READBACK', 'edition-final-capacity-check',
    'edition-final-capacity-check-g2-result', 'g2-final-capacity-provider-outcome',
)
_EDITION_FAMILY_EVENTS = (
"""
    new_constants += ''.join(f"    {event['sha256']!r},\n" for event in family_events[:6])
    new_constants += """    _EDITION_INSPECTION_RECORDS[_EDITION_FAMILY_RESULT][3][2],
    _EDITION_INSPECTION_RECORDS[_EDITION_FAMILY_RESULT][4][2],
)
_EDITION_FINAL_ARCHIVE = str(Path(_EDITION_WORK).parent / 'director/capacity-final-cutover')"""
    block = replace_once(block, end_constants, end_constants + '\n' + new_constants)

    block = replace_once(block, "         and result['acceptance_id'] is None\n",
                         "         and result['acceptance_id'] is None\n"
                         "         and result['baseline'] == closed['baseline'] == technical['digest']\n"
                         "         and result['round'] == closed['round'] == technical['round']\n")
    cover = "    criteria_cover(closed['criteria'], baseline['criteria'])"
    block = replace_once(block, cover, """    latest = next((value for value in reversed(event_records(o, 'result.record', 'result_id', 'results'))
                   if o['assignments'][value['assignment_id']]['subtask_id'] == sid
                   and value['baseline'] == technical['digest'] and value['round'] == technical['round']), None)
    need(latest == result, _EDITION_INSPECTION_CODE, 'The technical verification has a newer unverified result.')
""" + cover)
    start = block.index('    # The analytical proof retains')
    finish = block.index('    need(all(left[0]', start)
    block = block[:start] + """    # The two earlier technical proofs retain their originally observed event chains.
    previous, initial, pins = {
        _EDITION_ANALYTICAL_PROOF: (_EDITION_ADMISSION_RESULT, 491, _EDITION_ANALYTICAL_EVENTS),
        _EDITION_FAMILY_PROOF: (_EDITION_ANALYTICAL_RESULT, 765, _EDITION_FAMILY_EVENTS),
        _EDITION_FINAL_PROOF: (_EDITION_FAMILY_RESULT, None, None),
    }[proof]
    original_sid, _, _, _, (revision, _, event_sha) = _EDITION_INSPECTION_RECORDS[previous]
    original_verification = o['subtasks'][original_sid]['verified'][-1]
    ordered = [_edition_inspection_event(o, 'subtask.verify', original_verification,
                                         revision=revision, exact_hash=event_sha)]
    for offset, (kind, body) in enumerate(statements):
        ordered.append(_edition_inspection_event(
            o, kind, body, revision=initial + offset if initial is not None else None,
            exact_hash=pins[offset] if pins is not None else None))
""" + block[finish:]
    for section in ("_EDITION_FAMILY_PROOF[1]),", "_EDITION_FAMILY_PROOF[0]),",
                    "_EDITION_FAMILY_PROOF[2]),", "_EDITION_FAMILY_PROOF[3]),"):
        block = replace_once(block, section, section[:-2] + ', ' + section.replace('_FAMILY_', '_FINAL_'))

    block = replace_once(block, '    for old, row in zip(originals, rows, strict=True):',
                         '    ordered = []\n    for old, row in zip(originals, rows, strict=True):')
    start = block.index('        for operand in (retained, reviewed, installed):')
    finish = block.index('        mode =', start)
    block = block[:start] + """        for operand in (retained, reviewed, installed):
            name = operand['path']
            need(any(name == grant or _edition_relative(name, grant) for grant in granted),
                 _EDITION_INSPECTION_CODE, 'An exact replacement operand lacks an independent read grant.')
            ordered.append(operand)
""" + block[finish:]
    anchor = "expected=reviewed['sha256'], size=info[2], mode=mode)"
    block = replace_once(block, anchor, anchor + """
    paths = {operand['path'] for operand in ordered}
    for inspected in (result['checks'], verification['inspection']):
        need([operand for operand in inspected if operand['path'] in paths] == ordered,
             _EDITION_INSPECTION_CODE, 'The independent inspection operands are missing, changed or out of order.')""")

    start = block.index('    original, original_verification, original_owner =', block.index('def _edition_current_inspection'))
    block = block[:start] + """    records = {key: _edition_inspection_original(o, key) for key in _EDITION_INSPECTION_RECORDS}
    expected_result, expected_verification, _ = records[rid]
    need(result == expected_result and values == (
        expected_result['checks'] if field == 'checks' else expected_verification['inspection']),
         _EDITION_INSPECTION_CODE, 'The supplied result or its ordered evidence is not the original field.')

    original_owners = [record[2] for record in records.values()]
    originals = [{'result': info[3][1], 'verification': info[4][1]}
                 for info in _EDITION_INSPECTION_RECORDS.values()]
    final, delivered, closed, assignment = _edition_inspection_outcome(
        o, task, root, folder, original_owners, _EDITION_FINAL_PROOF)
    _edition_kind(final, 'edition_final_inspection_outcome', 'originals replacements', version=1)
    need(final['originals'] == originals, _EDITION_INSPECTION_CODE,
         'The final outcome must bind all three original deliveries in committed order.')
    family, family_verification, _ = records[_EDITION_FAMILY_RESULT]
    recent_operands = _edition_inspection_operands(family_verification['inspection'], root, True)
    need(_edition_inspection_operands(family['checks'], root, True) == recent_operands,
         _EDITION_INSPECTION_CODE, 'The selected family live operands differ across the two original fields.')
    _edition_inspection_replacements(root, recent_operands, final['replacements'], _EDITION_FINAL_ARCHIVE,
                                     assignment['fit']['reads'], delivered, closed)
    verified_current(o, _EDITION_FINAL_PROOF[0], task, root, folder)

    family_outcome, _, _, family_owner = _edition_inspection_outcome(
        o, task, root, folder, original_owners[:2], _EDITION_FAMILY_PROOF)
    _edition_kind(family_outcome, 'edition_family_inspection_outcome', 'originals replacements', version=1)
    need(family_outcome['originals'] == originals[:2], _EDITION_INSPECTION_CODE,
         'The retained family outcome describes different original deliveries.')
    analytical, analytical_verification, _ = records[_EDITION_ANALYTICAL_RESULT]
    analytical_operands = _edition_inspection_operands(analytical_verification['inspection'], root, True)
    need(_edition_inspection_operands(analytical['checks'], root, True) == analytical_operands,
         _EDITION_INSPECTION_CODE, 'The selected analytical live operands differ across the two original fields.')
    _edition_inspection_replacements(root, analytical_operands, family_outcome['replacements'],
                                     _EDITION_FAMILY_ARCHIVE, family_owner['fit']['reads'], family, family_verification,
                                     installed_archive=_EDITION_FINAL_ARCHIVE)

    analytical_outcome, _, _, analytical_owner = _edition_inspection_outcome(
        o, task, root, folder, original_owners[:1], _EDITION_ANALYTICAL_PROOF)
    _edition_kind(analytical_outcome, 'edition_inspection_outcome',
                  'original_result original_verification replacements', version=1)
    need(analytical_outcome['original_result'] == originals[0]['result']
         and analytical_outcome['original_verification'] == originals[0]['verification'],
         _EDITION_INSPECTION_CODE, 'The retained analytical outcome describes a different original delivery.')
    if rid == _EDITION_ADMISSION_RESULT:
        _edition_inspection_replacements(
            root, _edition_inspection_operands(values, root, nonempty), analytical_outcome['replacements'],
            _EDITION_INSPECTION_ARCHIVE, analytical_owner['fit']['reads'], analytical, analytical_verification,
            installed_archive=_EDITION_FAMILY_ARCHIVE)
    return True


"""
    after = (source[:begin] + block + source[end:]).encode()
    return after, {'old_block_bytes': len(original.encode()), 'new_block_bytes': len(block.encode()),
                   'unchanged_prefix_sha256': digest(source[:begin].encode()),
                   'unchanged_suffix_sha256': digest(source[end:].encode())}


def main():
    manifest = json.loads(read(SOURCE, 'manifest.json', {'sha256': INPUT_SHA}))
    fixture = SOURCE / 'fixture'
    require(fixture == PROJECT / manifest['fixture'] and fixture.resolve() == fixture
            and len(manifest['files']) == 215 and members(fixture) == set(manifest['files']),
            'The closed r967 fixture membership differs.')

    def source(name):
        require(name in manifest['files'], 'Unadmitted fixture source: ' + name)
        return read(fixture, name, manifest['files'][name])

    budget = json.loads(read(MANAGER, 'g2-family-actual-readability-capacity-budget-r960.json', {'sha256': BUDGET_SHA}))
    require(read(MANAGER, 'g2-family-final-capacity-contract.md', {'sha256': CONTRACT_SHA}), 'Missing scope.')
    total = sum(budget['components'].values()) + budget['bytes']
    retry = budget['bounded_retry_room']['bytes']
    require(total == budget['projected_state'] and total + retry < STATE_MAX
            and STATE_MAX + budget['original_observed_intent_overhead'] < INTENT_MAX
            and budget['provisional_rounded_candidate'] == {'state': STATE_MAX, 'intent': INTENT_MAX},
            'The measured schedule and separate intent budget differ.')
    task_path = manifest['task']['path']
    task = json.loads(source(task_path))
    require(task['revision'] == manifest['revision'] == 967
            and manifest['task']['sha256'] == manifest['files'][task_path]['sha256'],
            'The exact fixture Task has changed.')
    task_file, orch_file, collab_file, install_file, app_file, runtime_file = manifest['exact_live_paths']
    prior_policy = manifest['active_policy']['path']
    new_policy = manifest['expected_absent_policy']
    require(new_policy not in manifest['files'] and not (fixture / new_policy).exists(), 'The final policy exists.')
    for name in manifest['exact_live_paths']:
        require(source(name) == source(f'{PRIOR_ARCHIVE}/postimages/{name}'),
                'The retained family installation differs: ' + name)

    policy_before = source(prior_policy)
    require(digest(policy_before) == manifest['active_policy']['sha256'], 'Wrong selected input policy.')
    policy = replace_once(policy_before, b'"state_max_bytes": 6750000', b'"state_max_bytes": 8050000')
    policy = replace_once(policy, b'"intent_max_bytes": 7100000', b'"intent_max_bytes": 8400000')
    expected = json.loads(policy_before)
    expected['exceptions'][0].update(state_max_bytes=STATE_MAX, intent_max_bytes=INTENT_MAX)
    require(json.loads(policy) == expected, 'The successor changed another policy field.')
    task_before = source(task_file)
    task_after = replace_once(task_before, f'EDITION_CAPACITY_POLICY_SHA256 = "{digest(policy_before)}"'.encode(),
                              f'EDITION_CAPACITY_POLICY_SHA256 = "{digest(policy)}"'.encode())
    task_after = replace_once(task_after, f'"{Path(prior_policy).name}"'.encode(), f'"{Path(new_policy).name}"'.encode())
    orch_before = source(orch_file)
    orch_after, unchanged = candidate_orchestration(orch_before, manifest, task)
    strict_before = orch_before.replace(b'_EDITION_TASK_BYTES = 6_750_000', b'_EDITION_TASK_BYTES = 8_050_000', 1)
    mark, end = b'_EDITION_INSPECTION_MANAGER =', b'def _current_result_references('
    left = strict_before.index(mark)
    right = strict_before.index(end, left)
    require(orch_after[:left] == strict_before[:left] and orch_after.endswith(strict_before[right:]),
            'Orchestration bytes outside the selected block and byte bound changed.')
    post = {new_policy: policy, task_file: task_after, orch_file: orch_after}

    collab_before = source(collab_file)
    profile_node, profiles = symbol(collab_before, 'OWNER_PROFILES')
    old_profile_sha = digest(compact(profiles))
    files = profiles['current']['files']
    app_before = source(app_file)
    app = json.loads(app_before)
    require(encode(app) == app_before and app['budgets']['output_bytes'] == 2_000_000, 'Unexpected App pins or budget.')
    app_files = app['owners']['task']['files']
    for pins in (files, app_files):
        require(all(digest(source(name)) == pin for name, pin in pins.items()), 'Prior exact reader pins differ.')
        for name in (task_file, orch_file, new_policy):
            pins[name] = digest(post[name])
    old_line = collab_before.splitlines(keepends=True)[profile_node.lineno - 1]
    post[collab_file] = replace_once(collab_before, old_line, f'OWNER_PROFILES = {profiles!r}\n'.encode())
    installed_before = source(install_file)
    _, installed_profile = symbol(installed_before, 'PROFILES_SHA256')
    require(installed_profile == old_profile_sha, 'The current collaboration installation profile differs.')
    post[install_file] = replace_once(installed_before, installed_profile.encode(), digest(compact(profiles)).encode())
    post[app_file] = encode(app)
    for name, raw in post.items():
        require(len(raw) <= 250000, 'Ordinary evidence limit rejects: ' + name)
        if name.endswith('.py'):
            ast.parse(raw, filename=name)

    # The Director's App publisher generates the real manifest. Only a distinct
    # deterministic fixture manifest is eligible for use in this mirror.
    runtime = json.loads(source(runtime_file))
    runtime['build_id'] = digest(b'final capacity fixture\n' + post[app_file])
    fixture_post = post | {runtime_file: encode(runtime)}
    preimages, postimages, mirror, private_app = (WORK / name for name in
        ('preimages-r2', 'postimages-r2', 'isolated-r967-r2', 'sys4ai-app-owner-final-fixture-r2'))
    for root in (preimages, postimages, mirror):
        root.mkdir()
    private_app.mkdir(mode=0o700)

    def mode(name):
        return manifest['files'].get(name, {}).get('mode', 0o644)

    retained = {name: put(preimages, name, source(name), mode(name))
                for name in (*manifest['exact_live_paths'], prior_policy)}
    authored = {name: put(postimages, name, raw, mode(name)) for name, raw in post.items()}
    mirror_files = {}
    for name in manifest['files']:
        raw = source(name)
        mirror_files[name] = put(mirror, name, fixture_post.get(name, raw), mode(name))
    mirror_files[new_policy] = put(mirror, new_policy, policy, mode(new_policy))
    for name in manifest['exact_live_paths']:
        for directory, raw in (('preimages', source(name)), ('postimages', fixture_post[name])):
            target = f'{ARCHIVE}/{directory}/{name}'
            require(target not in manifest['files'], 'The archive would overwrite existing evidence: ' + target)
            mirror_files[target] = put(mirror, target, raw, mode(name))
    require(members(mirror) == set(mirror_files), 'The staged mirror has unaccounted files.')
    app_mirror = {}
    for name, pin in app_files.items():
        raw = post[name] if name in post else source(name)
        require(digest(raw) == pin, 'Wrong private App mirror pin: ' + name)
        app_mirror[name] = put(private_app, name, raw, mode(name))

    result = {
        'schema_version': 1, 'input_revision': 967, 'task_snapshot': manifest['task'],
        'input_manifest': {'path': (SOURCE / 'manifest.json').relative_to(PROJECT).as_posix(), 'sha256': INPUT_SHA},
        'input_file_count': len(manifest['files']), 'input_file_bytes': sum(r['bytes'] for r in manifest['files'].values()),
        'isolated_root': mirror.relative_to(PROJECT).as_posix(), 'isolated_files': mirror_files,
        'limits': {'state_bytes': STATE_MAX, 'intent_bytes': INTENT_MAX, 'ordinary_task_bytes': 1000000,
                   'evidence_bytes': 250000, 'app_raw_result_bytes': 2000000},
        'bound_budget': {'projected_state_bytes': total, 'retry_bytes': retry,
                         'remaining_headroom_bytes': STATE_MAX - total - retry},
        'expected_absent': new_policy, 'preimages': retained, 'postimages': authored,
        'preserved_capacity_assets': {name: manifest['files'][name] for name in manifest['files']
                                      if name.startswith('.agents/skills/agent-task/assets/task-capacity-')},
        'retained_admissions': manifest['retained_admissions'], 'verified_lineage': manifest['verified'],
        'collaboration_provider_profiles_sha256': digest(compact(profiles)), 'orchestration_scope': unchanged,
        'app': {'private_root': private_app.relative_to(PROJECT).as_posix(), 'private_files': app_mirror,
                'fixture_runtime_manifest': mirror_files[runtime_file],
                'runtime_manifest_requires_live_owner': True},
    }
    put(WORK, 'staged-adoption-r2.json', encode(result))
    print(json.dumps({key: result[key] for key in ('input_revision', 'input_file_count', 'limits', 'postimages')},
                     sort_keys=True))


if __name__ == '__main__':
    main()
