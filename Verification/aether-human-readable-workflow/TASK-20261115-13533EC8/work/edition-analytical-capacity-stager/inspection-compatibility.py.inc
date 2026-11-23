_EDITION_INSPECTION_SUBTASK = 'EDITION-ADMISSION'
_EDITION_INSPECTION_ASSIGNMENT = 'edition-admission-worker'
_EDITION_INSPECTION_RESULT = 'edition-admission-worker-g2-result'
_EDITION_INSPECTION_MANAGER = 'HUMAN-READABLE-MANAGER-G2'
_EDITION_INSPECTION_WRITER = '/root/human_readable_manager_g2'
_EDITION_INSPECTION_RESULT_BODY = '283e3c26574e859402a75fe36d6e7f201ec1dc0bfc3544d7fbc1282b72cc04a2'
_EDITION_INSPECTION_BODY = '20cab9b07ef9ec869810868523d328bc7f99d14a8f8a32cffb28693c3f96c213'
_EDITION_INSPECTION_OLD_EVENTS = {
    88: '896c7dac5d0ed4777125b9b3180ce17bbdfcc0ee88f6d8edfc3a1bd7a8a734a7',
    242: '01f7a09d3f3ce11b5449896845abd833967f2bac5d809c6283e215c80bd83d09',
}
_EDITION_INSPECTION_TASK_PROVIDER = '.agents/skills/agent-task/scripts/task_state.py'
_EDITION_INSPECTION_ORCH_PROVIDER = '.agents/skills/agent-task/scripts/orchestration_state.py'
_EDITION_INSPECTION_APP_PINS = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
_EDITION_INSPECTION_OPERANDS = frozenset((
    _EDITION_INSPECTION_TASK_PROVIDER,
    _EDITION_INSPECTION_ORCH_PROVIDER,
    '.agents/skills/collaborate/scripts/collaboration_task.py',
    '.agents/skills/collaborate/scripts/collaboration_install.py',
    _EDITION_INSPECTION_APP_PINS,
    '.agents/skills/ontology/explorer/assets/manifest.json',
))
_EDITION_INSPECTION_ARCHIVE = str(Path(_EDITION_WORK).parent / 'director/capacity-analytical-cutover')
_EDITION_INSPECTION_TECHNICAL = 'EDITION-CAPACITY-ANALYTICAL-READBACK'
_EDITION_INSPECTION_TECH_ASSIGNMENT = 'edition-analytical-capacity-check'
_EDITION_INSPECTION_TECH_RESULT = 'edition-analytical-capacity-check-g2-result'
_EDITION_INSPECTION_OUTCOME = 'g2-analytical-capacity-provider-outcome'
_EDITION_INSPECTION_CODE = 'ORCH_EDITION_INSPECTION_PROOF'


def _edition_inspection_provider(root):
    """Bind the installation or the App's reviewed private Task owner copy."""
    provider = Path(__file__).resolve()
    if root != root.resolve():
        return False
    if provider == root / _EDITION_INSPECTION_ORCH_PROVIDER:
        return True
    mirror = provider.parents[4]
    if (not mirror.name.startswith('sys4ai-app-owner-')
            or provider != mirror / _EDITION_INSPECTION_ORCH_PROVIDER
            or stat.S_IMODE(mirror.stat().st_mode) != 0o700
            or Path(sys.argv[0]) != mirror / _EDITION_INSPECTION_TASK_PROVIDER):
        return False
    manifest = _edition_json(root, {'path': _EDITION_INSPECTION_APP_PINS})
    row = manifest.get('owners', {}).get('task', {})
    if row.get('entry') != _EDITION_INSPECTION_TASK_PROVIDER:
        return False
    for path in (_EDITION_INSPECTION_TASK_PROVIDER, _EDITION_INSPECTION_ORCH_PROVIDER):
        pin = row.get('files', {}).get(path)
        digest(pin)
        _edition_read(root, path, limit=_EDITION_METADATA_BYTES, expected=pin)
        _edition_read(mirror, path, limit=_EDITION_METADATA_BYTES, expected=pin)
    return True


def _edition_inspection_event(o, kind, data, *, revision=None, exact_hash=None):
    matches = []
    for event in o['events']:
        if (event['kind'] != kind or event['data'] != data
                or event['actor'] != _EDITION_INSPECTION_WRITER
                or event['execution_id'] != _EDITION_EXECUTION or event['generation'] != 2
                or revision is not None and event['revision'] != revision):
            continue
        payload = {key: value for key, value in event.items() if key not in ('sha256', 'revision')}
        if hash_json(payload) == event['sha256'] and (exact_hash is None or event['sha256'] == exact_hash):
            matches.append(event)
    need(len(matches) == 1, _EDITION_INSPECTION_CODE,
         'Missing or ambiguous exact inspection-lineage event: ' + kind)
    return matches[0]['revision']


def _edition_inspection_outcome(o, task, root, folder, original_assignment):
    sid = _EDITION_INSPECTION_TECHNICAL
    aid = _EDITION_INSPECTION_TECH_ASSIGNMENT
    rid = _EDITION_INSPECTION_TECH_RESULT
    artifact_id = _EDITION_INSPECTION_OUTCOME
    scope = f'{_EDITION_WORK}/{aid}'
    source = scope + '/outcome.json'
    technical = o['subtasks'].get(sid)
    need(technical and technical['verified'], _EDITION_INSPECTION_CODE,
         'The selected replacements have no closed independent technical verification.')
    baseline = technical['baseline']
    need(baseline['category'] == 'generic' and technical['round'] == 1
         and baseline['implementation_required'] and not baseline['dependencies']
         and not technical['dependency_versions'] and baseline['writes'] == [scope],
         _EDITION_INSPECTION_CODE, 'The technical proof must have independent inputs and one exact work grant.')
    assigned = producer(o, aid, 'worker')
    need(assigned['subtask_id'] == sid and assigned['state'] == 'completed'
         and assigned['native_id'] not in (original_assignment['native_id'], o['writer'])
         and assigned['fit']['writes'] == [scope]
         and assigned['role']['name'] == 'project-sub-agent'
         and receipt(assigned['native_receipt'], launch=True, parent=o['writer']) == assigned['native_id']
         and assigned['native_id'].startswith(o['writer'] + '/'),
         _EDITION_INSPECTION_CODE, 'The technical proof has no distinct completed native producer.')
    need(edition_work_scope(task, o, assigned, root, folder, purpose='result') == scope,
         _EDITION_INSPECTION_CODE, 'The technical proof lacks the selected edition worker grant.')
    for name, pin in (('agents_path', 'agents_sha256'), ('role_path', 'role_sha256')):
        evidence({'path': assigned['role'][name], 'sha256': assigned['role'][pin]}, root)
    evidence_list(assigned['context'], root, nonempty=True)
    require_input_packet(o, assigned, task, root, folder)

    closed = technical['verified'][-1]
    result = o['results'].get(rid)
    need(result and result['assignment_id'] == aid and closed['result_id'] == rid
         and closed['subtask_id'] == sid and closed['acceptance_id'] is None
         and result['artifact_ids'] == [artifact_id] and closed['artifacts'] == [artifact_id],
         _EDITION_INSPECTION_CODE, 'The current result and verification must name the same technical outcome.')
    criteria_cover(closed['criteria'], baseline['criteria'])
    registered = evidence_current(o, artifact_id, folder)
    immutable_path = 'artifacts/orchestration/' + artifact_id + '.json'
    need(registered['assignment_id'] == aid and registered['generation'] == 2
         and registered['path'] == immutable_path
         and result['changes'] == [{'path': source, 'sha256': registered['sha256']}],
         _EDITION_INSPECTION_CODE, 'The technical outcome is outside its exact registered source binding.')
    observed = assigned['observations'][-1] if assigned['observations'] else None
    need(observed and receipt(observed['receipt'], subject=assigned['native_id']) == 'completed'
         and observed['changes'] == result['changes'],
         _EDITION_INSPECTION_CODE, 'The technical result lacks an exact completed observation.')
    reserved = {key: assigned[key] for key in
                ('assignment_id', 'subtask_id', 'slot', 'role', 'fit', 'runtime', 'settings', 'context')}
    ordered = (
        _edition_inspection_event(o, 'subtask.define', {'subtask_id': sid, 'baseline': baseline}),
        _edition_inspection_event(o, 'assignment.reserve', reserved),
        _edition_inspection_event(o, 'assignment.receipt', {'assignment_id': aid, 'receipt': assigned['native_receipt']}),
        _edition_inspection_event(o, 'assignment.reads', {'assignment_id': aid, 'role_reads': assigned['role_reads']}),
        _edition_inspection_event(o, 'assignment.observe', {'assignment_id': aid, **observed}),
        _edition_inspection_event(o, 'artifact.register', {
            'artifact_id': artifact_id, 'assignment_id': aid, 'source_path': source,
        }),
        _edition_inspection_event(o, 'result.record', result),
        _edition_inspection_event(o, 'subtask.verify', closed),
    )
    need(242 < ordered[0] and all(a < b for a, b in zip(ordered, ordered[1:])),
         _EDITION_INSPECTION_CODE, 'Technical proof admission, completion, registration and verification are out of order.')

    # The proof follows the final provider and App manifest. Its digest is
    # carried by the registered artifact rather than by the source consumer.
    raw, _, _ = _edition_read(root, (folder / immutable_path).relative_to(root).as_posix(),
                              limit=_EDITION_METADATA_BYTES, size=registered['size'],
                              expected=registered['sha256'], capture=True)
    record = _edition_decode(raw)
    _edition_kind(record, 'edition_inspection_outcome',
                  'original_result original_verification replacements', version=1)
    need(record['original_result'] == _EDITION_INSPECTION_RESULT_BODY
         and record['original_verification'] == _EDITION_INSPECTION_BODY,
         _EDITION_INSPECTION_CODE, 'The technical outcome describes a different original delivery.')
    return record['replacements'], result, closed


def _edition_inspection_committed(o, committed):
    """Permit an owner transform's prospective view of unrelated records."""
    fixed = ('version', 'execution_id', 'generation', 'stage', 'bootstrap',
             'manager_id', 'writer', 'settings', 'context', 'source_refs',
             'authority', 'task_digest', 'events', 'history')
    if any(o[key] != committed[key] for key in fixed):
        return False
    artifact_ids = committed['results'][_EDITION_INSPECTION_RESULT]['artifact_ids']
    protected = {
        'assignments': (_EDITION_INSPECTION_MANAGER, _EDITION_INSPECTION_ASSIGNMENT,
                        _EDITION_INSPECTION_TECH_ASSIGNMENT),
        'subtasks': (_EDITION_INSPECTION_SUBTASK, _EDITION_INSPECTION_TECHNICAL),
        'results': (_EDITION_INSPECTION_RESULT, _EDITION_INSPECTION_TECH_RESULT),
        'artifacts': (*artifact_ids, _EDITION_INSPECTION_OUTCOME),
    }
    return all(o[section].get(key) == committed[section].get(key)
               for section, names in protected.items() for key in names)


def _edition_admission_inspection(values, result, task, o, root, folder, nonempty):
    if not (_edition_selected(task, o, root, folder)
            and o['generation'] == 2 and o['writer'] == _EDITION_INSPECTION_WRITER
            and o['manager_id'] == _EDITION_INSPECTION_MANAGER
            and result['result_id'] == _EDITION_INSPECTION_RESULT
            and _edition_inspection_provider(root)):
        return False
    committed = task['orchestration']
    need(task['folder_name'] == _EDITION_TASK_FOLDER
         and (committed is o or _edition_inspection_committed(o, committed))
         and folder.resolve() == folder
         and _edition_json(root, {'path': 'project.json'}).get('project_id') == _EDITION_PROJECT,
         _EDITION_INSPECTION_CODE, 'The inspection reader has a detached Task or project.')
    original = o['subtasks'][_EDITION_INSPECTION_SUBTASK]['verified'][-1]
    assignment = o['assignments'].get(result['assignment_id'])
    need(result['assignment_id'] == _EDITION_INSPECTION_ASSIGNMENT and assignment
         and assignment['subtask_id'] == _EDITION_INSPECTION_SUBTASK
         and o['results'].get(_EDITION_INSPECTION_RESULT) == result and values == original['inspection']
         and hash_json(result) == _EDITION_INSPECTION_RESULT_BODY
         and hash_json(original) == _EDITION_INSPECTION_BODY,
         _EDITION_INSPECTION_CODE, 'The selected original result, verification or inspection changed.')
    _edition_inspection_event(o, 'result.record', result, revision=88, exact_hash=_EDITION_INSPECTION_OLD_EVENTS[88])
    _edition_inspection_event(o, 'subtask.verify', original, revision=242, exact_hash=_EDITION_INSPECTION_OLD_EVENTS[242])

    evidence_list(values, nonempty=nonempty)
    changed = {}
    for old in values:
        path = old['path']
        if path not in _EDITION_INSPECTION_OPERANDS:
            evidence(old, root)
            continue
        _, installed, _ = _edition_read(root, path, limit=_EDITION_METADATA_BYTES)
        if installed != old['sha256']:
            changed[path] = (old, {'path': path, 'sha256': installed})
    if not changed:
        return True
    task_path = (folder / 'task.json').relative_to(root).as_posix()
    raw, _, _ = _edition_read(root, task_path, limit=_EDITION_TASK_BYTES, capture=True)
    need(_edition_decode(raw) == task, _EDITION_INSPECTION_CODE,
         'The inspection reader did not receive the exact current Task.')
    replacements, technical_result, technical_verification = _edition_inspection_outcome(o, task, root, folder, assignment)
    need(isinstance(replacements, list) and len(replacements) == len(changed),
         _EDITION_INSPECTION_CODE, 'The technical outcome must cover exactly the changed original operands.')
    granted = o['assignments'][_EDITION_INSPECTION_TECH_ASSIGNMENT]['fit']['reads']
    for row, (path, (old, installed)) in zip(replacements, changed.items(), strict=True):
        retained = {'path': f'{_EDITION_INSPECTION_ARCHIVE}/preimages/{path}', 'sha256': old['sha256']}
        reviewed = {'path': f'{_EDITION_INSPECTION_ARCHIVE}/postimages/{path}', 'sha256': installed['sha256']}
        need(row == {'original': old, 'retained': retained, 'reviewed': reviewed, 'installed': installed},
             _EDITION_INSPECTION_CODE, 'The ordered old, retained, reviewed and installed operand bindings differ.')
        for operand in (retained, reviewed, installed):
            name = operand['path']
            need(any(name == grant or _edition_relative(name, grant) for grant in granted)
                 and technical_result['checks'].count(operand) == 1
                 and technical_verification['inspection'].count(operand) == 1,
                 _EDITION_INSPECTION_CODE, 'An exact replacement operand lacks independent scoped inspection.')
            _edition_read(root, name, limit=_EDITION_METADATA_BYTES, expected=operand['sha256'])
    verified_current(o, _EDITION_INSPECTION_TECHNICAL, task, root, folder)
    return True


