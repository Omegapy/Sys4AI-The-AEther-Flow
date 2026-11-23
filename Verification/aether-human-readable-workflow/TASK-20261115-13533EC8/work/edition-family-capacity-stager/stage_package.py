"""Stage only hash-bound family capacity inputs into a closed fixture."""

import ast
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import stat


WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
MANAGER = WORK.parents[1] / 'manager'
SOURCE = MANAGER / 'g2-family-capacity-inputs-r728'
INPUT_SHA = 'd4a6a526aceb6b64893018bf16f0bcbb79408e0bd73c1e93fcd9bb9c3457f496'
BUDGET_SHA = '8f4ca1433ebf8cca9fd5ba89071dec7e35ca4f60050b1cb1d3f6502fc6cb2c01'
SCOPE_SHA = '8db364c059333a3e8190096e3367ad3bd278adb82e4695ba88938e7d35aeced4'
CLOSURE_SHA = '8d4b06277d626d7e8162835b6b702ba6d7c1e5bfeb3c1c1955d68a48df00cae5'

TASK_ID = 'TASK-20261115-13533EC8'
ASSETS = '.agents/skills/agent-task/assets'
SCRIPTS = '.agents/skills/agent-task/scripts'
TASK, ORCH = (f'{SCRIPTS}/{name}_state.py' for name in ('task', 'orchestration'))
COLLAB_TASK = '.agents/skills/collaborate/scripts/collaboration_task.py'
COLLAB_INSTALL = '.agents/skills/collaborate/scripts/collaboration_install.py'
APP_PINS = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
RUNTIME_MANIFEST = '.agents/skills/ontology/explorer/assets/manifest.json'
FORMER = f'{ASSETS}/task-capacity-{TASK_ID}-analytical.json'
SELECTED = f'{ASSETS}/task-capacity-{TASK_ID}-family.json'
ARCHIVE = (WORK.parents[1].relative_to(PROJECT) / 'director/capacity-family-cutover').as_posix()
INSPECTION_ORDER = (TASK, ORCH, COLLAB_TASK, COLLAB_INSTALL, APP_PINS, RUNTIME_MANIFEST)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def encode(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def compact(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def parts(relative):
    path = PurePosixPath(relative)
    require(not path.is_absolute() and path.parts and '..' not in path.parts
            and path.as_posix() == relative and '\\' not in relative, f'Invalid relative path: {relative}')
    return path.parts


def read(root, relative, expected):
    """Verify a regular, single-link leaf from one directory-rooted descriptor."""
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open(root, flags)
    directories, leaf = parts(relative)[:-1], parts(relative)[-1]
    try:
        for name in directories:
            child = os.open(name, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        child = os.open(leaf, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        with os.fdopen(child, 'rb') as stream:
            info = os.fstat(stream.fileno())
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, f'Invalid fixture leaf: {relative}')
            require(info.st_size == expected.get('bytes', info.st_size), f'Wrong fixture size: {relative}')
            require(stat.S_IMODE(info.st_mode) == expected.get('mode', stat.S_IMODE(info.st_mode)),
                    f'Wrong fixture mode: {relative}')
            raw = stream.read(info.st_size + 1)
            current = os.stat(leaf, dir_fd=fd, follow_symlinks=False)
            after = os.fstat(stream.fileno())
            require(len(raw) == info.st_size and info == current == after and
                    info.st_mtime_ns == after.st_mtime_ns == current.st_mtime_ns and
                    info.st_ctime_ns == after.st_ctime_ns == current.st_ctime_ns,
                    f'Fixture changed during read: {relative}')
    finally:
        os.close(fd)
    require(digest(raw) == expected['sha256'], f'Wrong fixture digest: {relative}')
    return raw


def members(root):
    found = set()
    for directory, dirs, files in os.walk(root, followlinks=False):
        for name in dirs:
            path = Path(directory) / name
            require(stat.S_ISDIR(path.lstat().st_mode), f'Unsafe directory: {path.relative_to(root)}')
        for name in files:
            path = Path(directory) / name
            require(stat.S_ISREG(path.lstat().st_mode), f'Unsafe leaf: {path.relative_to(root)}')
            found.add(path.relative_to(root).as_posix())
    return found


def put(root, relative, raw, mode=0o644):
    path = root.joinpath(*parts(relative))
    current = root
    for part in path.relative_to(root).parts[:-1]:
        current /= part
        current.mkdir(exist_ok=True)
        require(stat.S_ISDIR(current.lstat().st_mode), f'Unsafe output directory: {current}')
    with path.open('xb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    path.chmod(mode)
    row = {'mode': mode, 'bytes': len(raw), 'sha256': digest(raw)}
    require(read(root, relative, row) == raw, f'Failed output readback: {relative}')
    return row


def replace_once(raw, old, new):
    require(raw.count(old) == 1, f'Expected one exact anchor: {old[:80]!r}')
    return raw.replace(old, new, 1)


def symbol(raw, name):
    node, = [node for node in ast.parse(raw).body
             if isinstance(node, ast.Assign) and any(
                 isinstance(target, ast.Name) and target.id == name for target in node.targets)]
    return node, ast.literal_eval(node.value)


def orchestration_candidate(before):
    source = before.decode()
    source = replace_once(source, '_EDITION_TASK_BYTES = 5_100_000', '_EDITION_TASK_BYTES = 6_750_000')
    start = source.index('_EDITION_INSPECTION_SUBTASK =')
    finish = source.index('_EDITION_INSPECTION_TASK_PROVIDER =', start)
    start_manager = source.index('_EDITION_INSPECTION_MANAGER =', start)
    finish_writer = source.index('\n', source.index('_EDITION_INSPECTION_WRITER =', start))
    source = source[:start] + source[start_manager:finish_writer + 1] + source[finish:]
    start = source.index('_EDITION_INSPECTION_TECHNICAL =')
    finish = source.index('_EDITION_INSPECTION_CODE =', start)
    source = source[:start] + source[finish:]

    source = replace_once(source, "    for event in o['events']:\n        if (event['kind'] != kind",
                          "    for position, event in enumerate(o['events']):\n        if (event['kind'] != kind")
    source = replace_once(source, "            matches.append(event)\n    need(len(matches) == 1, _EDITION_INSPECTION_CODE,",
                          "            matches.append((position, event['revision']))\n"
                          "    need(len(matches) == 1, _EDITION_INSPECTION_CODE,")
    source = replace_once(source, "    return matches[0]['revision']\n", '    return matches[0]\n')

    start = source.index('def _edition_inspection_outcome(')
    finish = source.index('    scope = ', start)
    source = source[:start] + (
        'def _edition_inspection_outcome(o, task, root, folder, original_assignments, proof):\n'
        '    sid, aid, rid, artifact_id = proof\n') + source[finish:]
    source = replace_once(source, "and assigned['native_id'] not in (original_assignment['native_id'], o['writer'])",
                          "and assigned['native_id'] != o['writer']\n"
                          "         and all(assigned['native_id'] != old['native_id'] for old in original_assignments)")
    source = replace_once(source, "         and result['artifact_ids'] == [artifact_id] and closed['artifacts'] == [artifact_id],",
                          "         and result['acceptance_id'] is None\n"
                          "         and result['artifact_ids'] == [artifact_id] and closed['artifacts'] == [artifact_id],")
    start = source.index('    ordered = (', source.index('def _edition_inspection_outcome('))
    finish = source.index('def _current_result_references(', start)
    source = source[:start] + """    statements = (
        ('subtask.define', {'subtask_id': sid, 'baseline': baseline}),
        ('assignment.reserve', reserved),
        ('assignment.receipt', {'assignment_id': aid, 'receipt': assigned['native_receipt']}),
        ('assignment.reads', {'assignment_id': aid, 'role_reads': assigned['role_reads']}),
        ('assignment.observe', {'assignment_id': aid, **observed}),
        ('artifact.register', {'artifact_id': artifact_id, 'assignment_id': aid, 'source_path': source}),
        ('result.record', result),
        ('subtask.verify', closed),
    )
    # The analytical proof retains its exact admitted events. The new proof
    # must follow that committed verification in both sequence and revision.
    historical = proof == _EDITION_ANALYTICAL_PROOF
    original_id = _EDITION_ADMISSION_RESULT if historical else _EDITION_ANALYTICAL_RESULT
    original_sid, _, _, _, (revision, _, event_sha) = _EDITION_INSPECTION_RECORDS[original_id]
    original_verification = o['subtasks'][original_sid]['verified'][-1]
    ordered = [_edition_inspection_event(o, 'subtask.verify', original_verification,
                                         revision=revision, exact_hash=event_sha)]
    for offset, (kind, body) in enumerate(statements):
        ordered.append(_edition_inspection_event(
            o, kind, body, revision=491 + offset if historical else None,
            exact_hash=_EDITION_ANALYTICAL_EVENTS[offset] if historical else None))
    need(all(left[0] < right[0] and left[1] < right[1] for left, right in zip(ordered, ordered[1:])),
         _EDITION_INSPECTION_CODE, 'Technical proof admission, completion, registration and verification are out of order.')
    evidence_list(result['changes'], root, nonempty=True)
    raw, _, _ = _edition_read(root, (folder / immutable_path).relative_to(root).as_posix(),
                              limit=_EDITION_METADATA_BYTES, size=registered['size'],
                              expected=registered['sha256'], capture=True)
    return _edition_decode(raw), result, closed, assigned


""" + (WORK / 'inspection-compatibility.py.inc').read_text() + '\n' + source[finish:]
    source = replace_once(
        source, "    if field == 'inspection' and _edition_admission_inspection(values, result, task, o, root, folder, nonempty):",
        "    if _edition_current_inspection(values, result, task, o, root, folder, field, nonempty):")
    return source.encode()


def main():
    require(PROJECT.name == 'Sys4AI-The-AEther-Flow' and WORK.is_relative_to(PROJECT), 'Wrong staging root')
    manifest = json.loads(read(SOURCE, 'manifest.json', {'sha256': INPUT_SHA}))
    fixture = SOURCE / 'fixture'
    require(fixture == PROJECT / manifest['fixture'] and fixture.resolve() == fixture
            and len(manifest['files']) == 143 and members(fixture) == set(manifest['files']),
            'The selected r728 closed fixture membership differs')
    source = {path: read(fixture, path, info) for path, info in manifest['files'].items()}
    budget = json.loads(read(MANAGER, 'g2-family-remaining-capacity-projection-r728.json', {'sha256': BUDGET_SHA}))
    scope = read(MANAGER, 'g2-family-capacity-compatibility-scope.md', {'sha256': SCOPE_SHA})
    closure = json.loads(read(MANAGER, 'g2-family-capacity-current-closure-r694.json', {'sha256': CLOSURE_SHA}))
    require(scope and set(INSPECTION_ORDER) == set(closure['same_six_mutable_operands'])
            and (budget['rounded_candidate_state'], budget['rounded_candidate_intent']) == (6_750_000, 7_100_000),
            'The released candidate closure or budget differs')
    task_path = manifest['task']['path']
    task = json.loads(source[task_path])
    require(task['revision'] == 728 and digest(source[task_path]) == manifest['task']['sha256']
            and SELECTED not in source, 'Wrong fixture Task or selected asset presence')
    for path in INSPECTION_ORDER:
        older = f'{ARCHIVE.replace("capacity-family-cutover", "capacity-analytical-cutover")}/postimages/{path}'
        require(source[older] == source[path], f'Analytical installation differs: {path}')

    asset = replace_once(source[FORMER], b'"state_max_bytes": 5100000', b'"state_max_bytes": 6750000')
    asset = replace_once(asset, b'"intent_max_bytes": 5450000', b'"intent_max_bytes": 7100000')
    policy = json.loads(source[FORMER])
    policy['exceptions'][0].update(state_max_bytes=6_750_000, intent_max_bytes=7_100_000)
    require(json.loads(asset) == policy, 'Capacity policy changed another binding')
    task_source = replace_once(source[TASK], f'EDITION_CAPACITY_POLICY_SHA256 = "{digest(source[FORMER])}"'.encode(),
                               f'EDITION_CAPACITY_POLICY_SHA256 = "{digest(asset)}"'.encode())
    task_source = replace_once(task_source, f'"{Path(FORMER).name}"'.encode(), f'"{Path(SELECTED).name}"'.encode())
    post = {SELECTED: asset, TASK: task_source, ORCH: orchestration_candidate(source[ORCH])}

    profile_node, profiles = symbol(source[COLLAB_TASK], 'OWNER_PROFILES')
    files = profiles['current']['files']
    app = json.loads(source[APP_PINS])
    task_files = app['owners']['task']['files']
    for path in (TASK, ORCH):
        require(files[path] == task_files[path] == digest(source[path]), f'Prior reader pin mismatch: {path}')
        files[path] = task_files[path] = digest(post[path])
    files[SELECTED] = task_files[SELECTED] = digest(asset)
    old_line = source[COLLAB_TASK].splitlines(keepends=True)[profile_node.lineno - 1]
    post[COLLAB_TASK] = replace_once(source[COLLAB_TASK], old_line, f'OWNER_PROFILES = {profiles!r}\n'.encode())
    _, old_profile = symbol(source[COLLAB_INSTALL], 'PROFILES_SHA256')
    _, previous_profiles = symbol(source[COLLAB_TASK], 'OWNER_PROFILES')
    require(old_profile == digest(compact(previous_profiles)), 'Prior collaboration install digest differs')
    post[COLLAB_INSTALL] = replace_once(source[COLLAB_INSTALL], old_profile.encode(), digest(compact(profiles)).encode())
    require(app['budgets']['output_bytes'] == 2_000_000, 'Independent App raw-result budget differs')
    post[APP_PINS] = encode(app)
    for path, raw in post.items():
        if path.endswith('.py'):
            ast.parse(raw, filename=path)
        require(len(raw) <= 250000, f'Ordinary direct evidence bound would refuse staged source: {path}')

    # The runtime manifest is generated by the live App owner. A deterministic
    # distinct fixture leaf exercises the same compatibility edge without
    # claiming that this value is the owner-built production postimage.
    manifest_shadow = json.loads(source[RUNTIME_MANIFEST])
    manifest_shadow['build_id'] = digest(b'isolated runtime marker\n' + post[APP_PINS])
    fixture_post = post | {RUNTIME_MANIFEST: encode(manifest_shadow)}
    output_roots = [WORK / name for name in ('preimages', 'postimages', 'isolated-r728')]
    for root in output_roots:
        root.mkdir()
    preimages, postimages, isolated = output_roots

    before = {path: put(preimages, path, source[path], manifest['files'][path]['mode'])
              for path in (*INSPECTION_ORDER, FORMER)}
    authored = {path: put(postimages, path, raw, manifest['files'].get(path, {}).get('mode', 0o644))
                for path, raw in post.items()}
    mirror = {}
    for path, raw in source.items():
        mode = manifest['files'][path]['mode']
        mirror[path] = put(isolated, path, fixture_post.get(path, raw), mode)
    mirror[SELECTED] = put(isolated, SELECTED, asset, authored[SELECTED]['mode'])
    for path in INSPECTION_ORDER:
        for directory, raw in (('preimages', source[path]), ('postimages', fixture_post[path])):
            destination = f'{ARCHIVE}/{directory}/{path}'
            require(destination not in source, f'Family archive would replace an input leaf: {destination}')
            mirror[destination] = put(isolated, destination, raw, before[path]['mode'])
    require(members(isolated) == set(mirror), 'Isolated staged closure differs from generated inventory')

    missing = {path: checksum for path, checksum in (dict(files) | dict(task_files)).items() if path not in mirror}
    result = {
        'schema_version': 1,
        'task': TASK_ID,
        'task_snapshot': manifest['task'],
        'input_revision': manifest['revision'],
        'input_manifest': {'path': (SOURCE / 'manifest.json').relative_to(PROJECT).as_posix(), 'sha256': INPUT_SHA},
        'input_file_count': len(source),
        'isolated_file_count': len(mirror),
        'isolated_files': mirror,
        'isolated_root': isolated.relative_to(PROJECT).as_posix(),
        'limits': {'state_bytes': 6_750_000, 'intent_bytes': 7_100_000, 'app_raw_result_bytes': 2_000_000,
                   'evidence_bytes': 250000},
        'expected_absent': SELECTED,
        'preimages': before,
        'postimages': authored,
        'preserved_capacity_assets': {path: manifest['files'][path] for path in source
                                      if path.startswith(ASSETS + '/task-capacity-')},
        'collaboration_provider_profiles_sha256': digest(compact(profiles)),
        'runtime_manifest': {
            'preimage': before[RUNTIME_MANIFEST],
            'fixture_only': mirror[RUNTIME_MANIFEST],
            'required_live_owner_postimage': True,
        },
        'absent_pinned_provider_dependencies': missing,
        'actual_r720_builder_admissions': manifest['actual_r720_builder_admissions'],
    }
    put(WORK, 'staged-adoption.json', encode(result))
    print(json.dumps({key: result[key] for key in ('task', 'input_revision', 'input_file_count',
                      'isolated_file_count', 'postimages', 'absent_pinned_provider_dependencies')}, sort_keys=True))


if __name__ == '__main__':
    main()

