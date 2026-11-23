"""Observe the exact staged owner in explicitly synthetic, host-confined fixtures."""

import argparse
from base64 import b64decode
from contextlib import contextmanager
from copy import deepcopy
import errno
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import stat
import subprocess
import sys
import tempfile
from types import SimpleNamespace

TASK_FILE = '.agents/skills/agent-task/scripts/task_state.py'
ORCH_FILE = '.agents/skills/agent-task/scripts/orchestration_state.py'
CATALOG = '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'
COLLAB = '.agents/skills/collaborate'
APP = '.agents/skills/ontology'
APP_PINS = f'{APP}/assets/project-app/owner-compatibility.json'
RUNTIME_MANIFEST = f'{APP}/explorer/assets/manifest.json'
ORIGINAL = 'EDITION-ADMISSION'
DEPENDENT = 'PART-DELIVERY-ADAPTER'
ORDINARY = 'EDITION-RECORDS'
ORIGINAL_HASHES = {
    ORIGINAL: '20cab9b07ef9ec869810868523d328bc7f99d14a8f8a32cffb28693c3f96c213',
    DEPENDENT: '3d9e8ac17c6634d4c63720262007221f968be101485707f7c94fa3dd93d3d82d',
}
R128 = 'ec480a3a793cc89266b65350d5b089f1fdc9f52a6f1bae477459c0958c113624'
STATE_MAX = 5_100_000
INTENT_MAX = 5_450_000
PRIOR_INTENT_OVERHEAD = 333_836
APP_LIMIT = 2_000_000
PROOF = 'ORCH_EDITION_INSPECTION_PROOF'
TASK_ID = 'TASK-20261115-13533EC8'
ASSIGNMENT = 'edition-analytical-capacity-check'
READER_ASSIGNMENT = 'fixture-analytical-capacity-reader'
READER_SUBTASK = 'FIXTURE-ANALYTICAL-CAPACITY-READER'


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def compact(value):
    return (json.dumps(value, ensure_ascii=False, separators=(',', ':')) + '\n').encode()


def pretty(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def file_bytes(root, relative, exact=None):
    path = PurePosixPath(relative)
    require(path.parts and not path.is_absolute() and '..' not in path.parts
            and path.as_posix() == str(relative), f'Unsafe fixture reference: {relative}')
    location = root
    for part in path.parts[:-1]:
        location /= part
        require(stat.S_ISDIR(location.lstat().st_mode), f'Unsafe fixture directory: {location}')
    location /= path.parts[-1]
    with os.fdopen(os.open(location, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb') as handle:
        before = os.fstat(handle.fileno())
        require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1, f'Unsafe fixture leaf: {location}')
        raw = handle.read(before.st_size + 1)
        after = os.fstat(handle.fileno())
    final = location.lstat()
    require(len(raw) == before.st_size == after.st_size and os.path.samestat(before, final)
            and before.st_mtime_ns == final.st_mtime_ns, f'Fixture leaf changed: {location}')
    if exact:
        require((sha(raw), len(raw), stat.S_IMODE(final.st_mode)) ==
                (exact['sha256'], exact['bytes'], exact['mode']), f'Fixture pin differs: {relative}')
    return raw


def reference(root, relative):
    return {'path': str(relative), 'sha256': sha(file_bytes(root, relative))}


def write(root, relative, raw, mode=None):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    require(path.parent.resolve() == path.parent and not path.is_symlink(), f'Unsafe test write: {path}')
    path.write_bytes(raw)
    if mode is not None:
        path.chmod(mode)
    return reference(root, relative)


@contextmanager
def temporary_bytes(root, relative, raw):
    old = file_bytes(root, relative)
    write(root, relative, raw)
    try:
        yield
    finally:
        write(root, relative, old)


def check_closed(root, files):
    seen = set()
    for base, dirs, filenames in os.walk(root, followlinks=False):
        for name in dirs:
            directory = Path(base) / name
            require(stat.S_ISDIR(directory.lstat().st_mode), f'Unsafe fixture directory: {directory}')
        for name in filenames:
            leaf = (Path(base) / name).relative_to(root).as_posix()
            require(leaf in files, f'Unlisted fixture leaf: {leaf}')
            file_bytes(root, leaf, files[leaf])
            seen.add(leaf)
    require(seen == set(files), 'Fixture membership is incomplete')


def confine(project, root, task_path, files):
    live = project / task_path
    try:
        fd = os.open(live, os.O_RDONLY)
    except OSError as exc:
        require(exc.errno in (errno.EACCES, errno.EPERM), 'Host denial was not observed')
    else:
        os.close(fd)
        raise AssertionError('The host allowed fallback to live Task bytes')

    python = {root / name: row for name, row in files.items() if name.endswith('.py')}
    opened = set()
    compiled = set()

    def audit(kind, args):
        if kind == 'open' and not isinstance(args[0], int):
            raw = os.fsdecode(args[0])
            if not os.path.isabs(raw):
                return
            path = Path(raw)
            if path.is_relative_to(project):
                require(path.is_relative_to(root), f'Unexpected absolute project open: {path}')
                opened.add(path.relative_to(root).as_posix())
            if path.is_relative_to(root) and path.suffix == '.pyc':
                require(not path.exists(), 'Unreviewed bytecode exists')
        if kind in ('compile', 'exec'):
            filename = args[1] if kind == 'compile' else args[0].co_filename
            if not isinstance(filename, (str, bytes)):
                return
            path = Path(os.fsdecode(filename))
            if not path.is_relative_to(project):
                return
            require(path in python, f'Unlisted project code: {path}')
            current = file_bytes(root, path.relative_to(root), python[path])
            if kind == 'compile':
                body = args[0].encode() if isinstance(args[0], str) else args[0]
                require(body == current, f'Compiled bytes differ: {path}')
            compiled.add(path.relative_to(root).as_posix())

    sys.addaudithook(audit)
    return opened, compiled


def load(root, relative, name):
    file_bytes(root, relative)
    spec = importlib.util.spec_from_file_location(name, root / relative)
    require(spec is not None and spec.loader is not None, f'No checked module: {relative}')
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def expected_error(call, code=None):
    try:
        call()
    except Exception as error:
        actual = str(error) if type(error).__name__ == 'RecordError' else getattr(error, 'code', None)
        require(actual is not None and (code is None or actual == code),
                f'Expected {code}, received {type(error).__name__}/{actual}: {error}')
        return {'code': actual, 'detail': str(error)}
    raise AssertionError(f'Unexpected success, expected {code}')


def read_task(owner, root, task_path):
    folder = (root / task_path).parent
    task, raw = owner.read_task_json(folder)
    require(not owner.validate_state_shape(task, folder, raw), 'Task fixture is not canonical')
    return task


def save_task(owner, root, task_path, state):
    folder = (root / task_path).parent
    raw = owner.task_json_text(owner.canonical_state(state), folder).encode()
    write(root, task_path, raw, 0o600)
    return raw


def inspect(owner, root, task_path, task, sid):
    return owner.orch.verified_current(task['orchestration'], sid, task, root, (root / task_path).parent)


def verify_original(owner, root, task_path, task):
    o = task['orchestration']
    result = o['results']['edition-admission-worker-g2-result']
    v = o['subtasks'][ORIGINAL]['verified'][-1]
    require(o['subtasks'][DEPENDENT]['dependency_versions'][ORIGINAL] == ORIGINAL_HASHES[ORIGINAL],
            'The preexisting dependent moved to a different verification')
    events = {event['revision']: event['data'] for event in o['events'] if event['revision'] in (88, 242)}
    require(events == {88: result, 242: v},
            'The r88/r242 bodies detached from the old events')
    actual = {sid: owner.orch.hash_json(inspect(owner, root, task_path, task, sid))
              for sid in ORIGINAL_HASHES}
    require(actual == ORIGINAL_HASHES, 'Original or dependent verification identity changed')
    return actual


def apply(owner, root, task_path, task, kind, data):
    o = task['orchestration']
    folder = (root / task_path).parent
    event = {'event_id': f'fixture-technical-r{task["revision"] + 1}',
             'actor': o['writer'], 'execution_id': o['execution_id'],
             'generation': o['generation'], 'kind': kind, 'data': data}
    advanced, outputs = owner.orch.apply(task, event, root, folder)
    for record in outputs:
        output = folder.relative_to(root) / record['path']
        require(not (root / output).exists(), f'Synthetic evidence collision: {output}')
        write(root, output, record['content'])
    task = {**task, 'orchestration': advanced, 'revision': task['revision'] + 1}
    save_task(owner, root, task_path, task)
    return task


def provider_modules(root):
    scripts = (root / COLLAB / 'scripts', root / APP / 'scripts')
    for source in scripts:
        require(source.resolve() == source and source.is_dir(), f'Wrong dependency directory: {source}')
    sys.path[:0] = map(str, scripts)


def replacement_rows(owner, root, task):
    o = owner.orch
    changed = []
    for old in task['orchestration']['subtasks'][ORIGINAL]['verified'][-1]['inspection']:
        path = old['path']
        if path not in o._EDITION_INSPECTION_OPERANDS:
            continue
        installed = reference(root, path)
        if installed == old:
            continue
        archive = o._EDITION_INSPECTION_ARCHIVE
        retained = reference(root, f'{archive}/preimages/{path}')
        reviewed = reference(root, f'{archive}/postimages/{path}')
        require(retained['sha256'] == old['sha256'] and reviewed['sha256'] == installed['sha256'],
                f'Archive bytes do not match {path}')
        require(stat.S_IMODE((root / path).stat().st_mode) ==
                stat.S_IMODE((root / reviewed['path']).stat().st_mode), f'Archive mode differs: {path}')
        changed.append({'original': old, 'retained': retained, 'reviewed': reviewed, 'installed': installed})
    return changed


def fixture_role_runtime(root):
    roles = load(root, CATALOG, 'fixture_role_catalog')
    catalog = roles.build_catalog(root)
    selected = roles.find_valid_role(catalog, 'project-sub-agent')
    payload = catalog.as_dict() if hasattr(catalog, 'as_dict') else catalog.to_dict()
    role = {'name': 'project-sub-agent', 'agents_path': selected.agents_file,
            'role_path': selected.role_file,
            'agents_sha256': reference(root, selected.agents_file)['sha256'],
            'role_sha256': reference(root, selected.role_file)['sha256'],
            'catalog': write(root, 'Inputs/fixture-current-role-catalog.json', pretty(payload))}
    runtime = {'tools': ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'],
               'depth': 2, 'available_slots': 1, 'evidence': [
                   write(root, 'Inputs/fixture-runtime.json',
                         pretty({'fixture_only': True, 'available_slots': 1, 'depth': 2}))]}
    return role, runtime


def technical_close(owner, root, task_path, initial, rows):
    o = owner.orch
    sid = o._EDITION_INSPECTION_TECHNICAL
    rid = o._EDITION_INSPECTION_TECH_RESULT
    artifact_id = o._EDITION_INSPECTION_OUTCOME
    scope = f'{o._EDITION_WORK}/{ASSIGNMENT}'
    source_records = load(root, 'tools/physics/source_records.py', 'fixture_source_records')
    role, runtime = fixture_role_runtime(root)
    criterion = 'The exact replacement set from the original inspection reopens under the selected provider.'
    baseline = {
        'objective': 'Check retained, reviewed and installed inspection operands.',
        'requirements': ['PLAN-20261115-1065D00E r2 / TASK-007'],
        'inputs': [o._EDITION_PLAN],
        'dependencies': [], 'criteria': [criterion], 'category': 'generic',
        'rationale': 'Separate synthetic technical reader in the confined test mirror.',
        'reads': [*sorted(o._EDITION_INSPECTION_OPERANDS), o._EDITION_INSPECTION_ARCHIVE],
        'writes': [scope], 'protected': ['Tasks'],
        'authority': 'Fixture-only deterministic owner operations.',
        'implementation_required': True,
        'deliverable': 'Exact technical outcome for the changed original operands.',
        'stop': 'Return the fixture-only exact outcome.',
        'slots': [{'slot': 'technical', 'function': 'worker', 'perspective': 'Reopen exact operands', 'solver_slot': None}],
    }
    fit = {'objective': baseline['objective'], 'capabilities': ['Exact local provider readback'],
           'reads': baseline['reads'], 'writes': [scope], 'deliverable': baseline['deliverable'],
           'tools': ['exec_command'], 'skills': [], 'authority': baseline['authority'],
           'risk': 'The isolated fixture models owner event order only.',
           'stop': baseline['stop'], 'rationale': baseline['rationale']}
    task = apply(owner, root, task_path, initial, 'subtask.define', {'subtask_id': sid, 'baseline': baseline})
    digest = task['orchestration']['subtasks'][sid]['digest']
    context = [reference(root, Path(task_path).parent / f'artifacts/orchestration/baseline_{digest}.json'),
               o._EDITION_PLAN]
    task = apply(owner, root, task_path, task, 'assignment.reserve', {
        'assignment_id': ASSIGNMENT, 'subtask_id': sid, 'slot': 'technical',
        'role': role, 'fit': fit, 'runtime': runtime,
        'settings': initial['orchestration']['settings'], 'context': context})
    actor = initial['orchestration']['writer'] + '/edition_analytical_capacity_check_fixture'
    task = apply(owner, root, task_path, task, 'assignment.receipt', {
        'assignment_id': ASSIGNMENT, 'receipt': {'tool': 'collaboration.spawn_agent',
                                                  'result': {'task_name': actor}}})
    task = apply(owner, root, task_path, task, 'assignment.reads', {
        'assignment_id': ASSIGNMENT, 'role_reads': {
            'agents_sha256': role['agents_sha256'], 'role_sha256': role['role_sha256'],
            'evidence': 'Synthetic acknowledgement of the exact files in this mirror.'}})
    binding = {'task_path': task_path, 'assignment': ASSIGNMENT, 'actor': actor,
               'execution': initial['orchestration']['execution_id'], 'generation': 2}
    require(source_records.admitted_scope(binding) == root / scope, 'Installed worker gate differs')
    outcome = {'schema_version': 1, 'kind': 'edition_inspection_outcome',
               'original_result': o._EDITION_INSPECTION_RESULT_BODY,
               'original_verification': ORIGINAL_HASHES[ORIGINAL], 'replacements': rows}
    source = write(root, scope + '/outcome.json', pretty(outcome))
    observed = {'assignment_id': ASSIGNMENT, 'changes': [source], 'receipt': {
        'tool': 'collaboration.list_agents', 'result': {'agents': [
            {'agent_name': actor, 'agent_status': 'completed'}]}}}
    task = apply(owner, root, task_path, task, 'assignment.observe', observed)
    task = apply(owner, root, task_path, task, 'artifact.register', {
        'artifact_id': artifact_id, 'assignment_id': ASSIGNMENT, 'source_path': source['path']})
    checks = [row[key] for row in rows for key in ('retained', 'reviewed', 'installed')]
    task = apply(owner, root, task_path, task, 'result.record', {
        'result_id': rid, 'assignment_id': ASSIGNMENT, 'acceptance_id': None,
        'baseline': digest, 'round': 1, 'artifact_ids': [artifact_id],
        'changes': [source], 'checks': checks, 'limitations': ['Isolated synthetic runtime receipt.']})
    task = apply(owner, root, task_path, task, 'subtask.verify', {
        'subtask_id': sid, 'baseline': digest, 'round': 1, 'result_id': rid, 'acceptance_id': None,
        'artifacts': [artifact_id], 'criteria': [{'criterion': criterion, 'evidence': 'Exact confined reads passed.'}],
        'inspection': checks})
    before, after = initial['orchestration'], task['orchestration']
    for key, old in before.items():
        if key in ('subtasks', 'assignments', 'artifacts', 'results'):
            require(all(after[key][k] == v for k, v in old.items()), f'Changed historical {key}')
        elif key == 'events':
            require(after[key][:len(old)] == old, 'Changed the original event prefix')
        else:
            require(after[key] == old, f'Changed protected ledger field {key}')
    return task, outcome, binding


def rehash(owner, event):
    event['sha256'] = owner.orch.hash_json({k: v for k, v in event.items() if k not in ('sha256', 'revision')})


def event_with(state, kind, attribute=None, value=None):
    rows = [e for e in state['orchestration']['events'] if e['kind'] == kind and
            (attribute is None or e['data'].get(attribute) == value)]
    require(rows, f'No matching event: {kind}, {attribute}')
    return rows[-1]


@contextmanager
def amended_outcome(owner, root, task_path, original, value):
    task = deepcopy(original)
    o = task['orchestration']
    artifact = o['artifacts'][owner.orch._EDITION_INSPECTION_OUTCOME]
    result = o['results'][owner.orch._EDITION_INSPECTION_TECH_RESULT]
    assignment = o['assignments'][ASSIGNMENT]
    old = result['changes'][0]
    raw = pretty(value)
    updated = {**old, 'sha256': sha(raw)}
    result['changes'] = [updated]
    assignment['observations'][-1]['changes'] = [updated]
    artifact.update(size=len(raw), sha256=sha(raw))
    for kind, field, key, replacement in (
        ('result.record', 'result_id', result['result_id'], result),
        ('assignment.observe', 'assignment_id', ASSIGNMENT,
         {'assignment_id': ASSIGNMENT, **assignment['observations'][-1]}),
    ):
        event = event_with(task, kind, field, key)
        event['data'] = replacement
        rehash(owner, event)
    immutable = Path(task_path).parent / artifact['path']
    with temporary_bytes(root, old['path'], raw), temporary_bytes(root, immutable, raw):
        yield task


def mirror_proof(root, task_path, task):
    from project_app_work import RUNNER, compatibility

    reader = SimpleNamespace(root=root, package_root=root / APP, project_id='sys4ai-the-aether-flow')
    pins, bodies = compatibility(reader, 'task')
    good = []
    for false_identity in (False, True):
        with tempfile.TemporaryDirectory(prefix='sys4ai-app-owner-', dir=root) as scratch:
            mirror = Path(scratch).resolve()
            for path, raw in bodies.items():
                write(mirror, path, raw)
            entry = str(mirror / pins['entry'])
            packet = {'root': str(root), 'mirror': str(mirror), 'entry': entry, 'argv': [],
                      'files': {p: sha(raw) for p, raw in bodies.items()}}
            prefix, last = RUNNER.rsplit("runpy.run_path(entry,run_name='__main__')", 1)
            require(not last.strip(), 'App runner preamble changed')
            program = prefix + r"""
namespace=runpy.run_path(entry,run_name='app_owner_fixture')
from pathlib import Path
root=Path(root)
orch=namespace['orch']
if sys.argv[3] == 'false-identity':
    sys.argv[0]=str(root/'.agents/skills/agent-task/scripts/task_state.py')
folder=root/Path(sys.argv[1]).parent
task,raw=namespace['read_task_json'](folder)
try:
    v=orch.verified_current(task['orchestration'],'PART-DELIVERY-ADAPTER',task,root,folder)
except orch.OrchestrationError as error:
    print(json.dumps({'code':error.code,'message':str(error)}))
else:
    print(json.dumps({'verification':orch.hash_json(v),'provider_root':str(Path(orch.__file__).parents[4]),
                      'task_root':str(root),'revision':task['revision']}))
"""
            # The owner runner rewrites argv to entry + packet argv before importing.
            packet['argv'] = [task_path, str(task['revision']),
                              'false-identity' if false_identity else 'normal']
            process = subprocess.run([sys.executable, '-I', '-S', '-B', '-c', program, json.dumps(packet)],
                                     cwd=mirror, capture_output=True, text=True, check=False,
                                     env={'PATH': '/usr/bin:/bin', 'LANG': 'en_US.UTF-8'}, timeout=50)
            require(process.returncode == 0, process.stderr)
            good.append(json.loads(process.stdout))
    require(good[0]['verification'] == ORIGINAL_HASHES[DEPENDENT]
            and good[0]['task_root'] == str(root)
            and Path(good[0]['provider_root']).parent == root
            and good[0]['revision'] == task['revision'], 'Sanctioned App copy did not reopen the selected Task')
    require(good[1].get('code') == 'ORCH_EVIDENCE_CHANGED',
            f'An invalid owner entry passed its apparent mirror: {good[1]}')
    bad_pins = json.loads(file_bytes(root, APP_PINS))
    bad_pins['owners']['task']['files'][ORCH_FILE] = '0' * 64
    with temporary_bytes(root, APP_PINS, pretty(bad_pins)):
        bad = expected_error(lambda: compatibility(reader, 'task'), 'owner_incompatible')
    return {'sanctioned': good[0], 'lookalike_wrong_entry': good[1], 'wrong_reviewed_pin': bad}


def dependent_reservation(owner, root, task_path, task):
    """Exercise both committed and prospective views through the actual reserve transform."""
    current = task['orchestration']
    technical = current['assignments'][ASSIGNMENT]
    sid = 'FIXTURE-CAPACITY-DEPENDENT-REOPEN'
    aid = 'fixture-capacity-dependent-reader'
    scope = f'{owner.orch._EDITION_WORK}/{aid}'
    baseline = deepcopy(current['subtasks'][owner.orch._EDITION_INSPECTION_TECHNICAL]['baseline'])
    baseline.update(dependencies=[DEPENDENT], writes=[scope],
                    rationale='Exercise the actual prospective dependent reservation.')
    synthetic_responses(owner, root, task_path, task)
    defined = operation(owner, root, task, 'subtask.define', {'subtask_id': sid, 'baseline': baseline},
                        'Fixture-Capacity-Dependent-Define')
    require(defined['mutated'], 'Dependent definition transaction did not commit')
    task = read_task(owner, root, task_path)
    digest = task['orchestration']['subtasks'][sid]['digest']
    context = [reference(root, Path(task_path).parent / f'artifacts/orchestration/baseline_{digest}.json'),
               owner.orch._EDITION_PLAN]
    fit = dict(technical['fit'], writes=[scope])
    reserved = operation(owner, root, task, 'assignment.reserve', {
        'assignment_id': aid, 'subtask_id': sid, 'slot': 'technical',
        'role': technical['role'], 'fit': fit, 'runtime': technical['runtime'],
        'settings': current['settings'], 'context': context}, 'Fixture-Capacity-Dependent-Reserve')
    require(reserved['mutated'], 'Dependent reservation transaction did not commit')
    committed = read_task(owner, root, task_path)
    require(committed['revision'] == task['revision'] + 1
            and committed['orchestration']['assignments'][aid]['state'] == 'reserved'
            and committed['orchestration']['subtasks'][sid]['dependency_versions'] ==
                {DEPENDENT: ORIGINAL_HASHES[DEPENDENT]}, 'Actual prospective dependent reservation did not reopen')
    return {'assignment': aid, 'revision': committed['revision'],
            'transaction': reserved['status'],
            'dependency': verify_original(owner, root, task_path, committed)[DEPENDENT]}


def compatibility_checks(owner, root, task_path, initial):
    provider_modules(root)
    o = owner.orch
    negatives = {}
    negatives['missing_technical_closure'] = expected_error(
        lambda: inspect(owner, root, task_path, initial, DEPENDENT), PROOF)

    # A stand-in for one actually regenerated runtime manifest lets the staged
    # proof exercise all six finite paths. The Director owns the real rebuild.
    manifest = json.loads(file_bytes(root, RUNTIME_MANIFEST))
    manifest['build_id'] = sha(b'analytical-capacity isolated manifest operand')
    old_runtime = file_bytes(root, RUNTIME_MANIFEST)
    runtime_mode = stat.S_IMODE((root / RUNTIME_MANIFEST).stat().st_mode)
    write(root, RUNTIME_MANIFEST, pretty(manifest))
    manifest_archive = f'{o._EDITION_INSPECTION_ARCHIVE}/postimages/{RUNTIME_MANIFEST}'
    write(root, manifest_archive, pretty(manifest), runtime_mode)
    rows = replacement_rows(owner, root, initial)
    require(len(rows) == 6, 'All six selected paths must be exercised')
    task, outcome, binding = technical_close(owner, root, task_path, initial, rows)
    exact = file_bytes(root, task_path)
    require(read_task(owner, root, task_path) == task, 'Differs from staged canonical state')
    hashes = verify_original(owner, root, task_path, task)
    verification = inspect(owner, root, task_path, task, ORDINARY)
    original_ordinary = initial['orchestration']['subtasks'][ORDINARY]['verified'][-1]
    require(verification == original_ordinary, 'Ordinary verification changed')
    app_mirror = mirror_proof(root, task_path, task)

    def refused(label, amended, code=None):
        raw = owner.task_json_text(owner.canonical_state(amended), (root / task_path).parent).encode()
        with temporary_bytes(root, task_path, raw):
            current = read_task(owner, root, task_path)
            negatives[label] = expected_error(lambda: inspect(owner, root, task_path, current, DEPENDENT), code)

    for label, selected in (
        ('omitted', rows[:-1]),
        ('extra', [*rows, rows[0]]),
        ('duplicate', [*rows[:-1], rows[0]]),
        ('mixed', [*rows[:-1], {**rows[-1], 'retained': rows[0]['retained']}]),
        ('wrong_ordered_rows', list(reversed(rows))),
        ('wrong_archived_location', [*rows[:-1], {**rows[-1], 'reviewed': rows[-1]['installed']}]),
    ):
        with amended_outcome(owner, root, task_path, task, {**outcome, 'replacements': selected}) as amended:
            refused(label, amended, PROOF)
    with amended_outcome(owner, root, task_path, task, {**outcome, 'original_result': '0' * 64}) as amended:
        refused('mixed_original_result', amended, PROOF)
    for key in ('retained', 'reviewed', 'installed'):
        path = rows[-1][key]['path']
        with temporary_bytes(root, path, file_bytes(root, path) + b'\n'):
            negatives['stale_' + key] = expected_error(lambda: inspect(owner, root, task_path, task, DEPENDENT))
    with temporary_bytes(root, task_path, file_bytes(root, 'Inputs/task-r471.json')):
        negatives['detached_current_task'] = expected_error(
            lambda: inspect(owner, root, task_path, task, DEPENDENT), PROOF)
    for label, kind, attr, value in (
        ('detached_role_event', 'assignment.reads', 'assignment_id', ASSIGNMENT),
        ('detached_completed_event', 'assignment.observe', 'assignment_id', ASSIGNMENT),
        ('wrong_artifact_event', 'artifact.register', 'artifact_id', o._EDITION_INSPECTION_OUTCOME),
        ('wrong_result_event', 'result.record', 'result_id', o._EDITION_INSPECTION_TECH_RESULT),
        ('wrong_verification_event', 'subtask.verify', 'subtask_id', o._EDITION_INSPECTION_TECHNICAL),
    ):
        amended = deepcopy(task)
        event = event_with(amended, kind, attr, value)
        event['actor'] += '/fixture-detached'
        rehash(owner, event)
        refused(label, amended, PROOF)
    for kind, attr, value, label in (
        ('assignment.reads', 'assignment_id', ASSIGNMENT, 'completed_before_role_read'),
        ('artifact.register', 'artifact_id', o._EDITION_INSPECTION_OUTCOME, 'artifact_before_completed'),
        ('result.record', 'result_id', o._EDITION_INSPECTION_TECH_RESULT, 'result_before_completed'),
        ('subtask.verify', 'subtask_id', o._EDITION_INSPECTION_TECHNICAL, 'verification_before_completed'),
    ):
        amended = deepcopy(task)
        completed = event_with(amended, 'assignment.observe', 'assignment_id', ASSIGNMENT)
        other = event_with(amended, kind, attr, value)
        for key in completed.keys() - {'revision'}:
            completed[key], other[key] = other[key], completed[key]
        refused(label, amended, PROOF)
    amended = deepcopy(task)
    amended['orchestration']['subtasks'][o._EDITION_INSPECTION_TECHNICAL]['verified'] = []
    refused('missing_closed_technical_verification', amended, PROOF)
    for label, field in (('missing_technical_result_operand', 'checks'),
                         ('missing_technical_verification_operand', 'inspection')):
        amended = deepcopy(task)
        state = amended['orchestration']
        if field == 'checks':
            body = state['results'][o._EDITION_INSPECTION_TECH_RESULT]
            event = event_with(amended, 'result.record', 'result_id', o._EDITION_INSPECTION_TECH_RESULT)
        else:
            body = state['subtasks'][o._EDITION_INSPECTION_TECHNICAL]['verified'][-1]
            event = event_with(amended, 'subtask.verify', 'subtask_id', o._EDITION_INSPECTION_TECHNICAL)
        body[field].pop()
        event['data'] = body
        rehash(owner, event)
        refused(label, amended, PROOF)
    for rev in (88, 242):
        amended = deepcopy(task)
        event = next(row for row in amended['orchestration']['events'] if row['revision'] == rev)
        event['event_id'] += '-different'
        rehash(owner, event)
        negatives[f'detached_r{rev}_event'] = expected_error(
            lambda: inspect(owner, root, task_path, amended, DEPENDENT), PROOF)
    ordinary = original_ordinary['inspection'][0]['path']
    with temporary_bytes(root, ordinary, file_bytes(root, ordinary) + b'\n'):
        negatives['ordinary_stale_operand'] = expected_error(
            lambda: inspect(owner, root, task_path, task, ORDINARY), 'ORCH_EVIDENCE_CHANGED')
    require(file_bytes(root, task_path) == exact, 'Negative controls changed the positive fixture')

    # Same-base prospective views may not substitute any proof-owned input.
    mismatched = deepcopy(task['orchestration'])
    mismatched['assignments'][ASSIGNMENT]['fit']['reads'].append('Inputs/unauthorized-extra')
    negatives['detached_prospective_proof'] = expected_error(
        lambda: o.verified_current(mismatched, DEPENDENT, task, root, (root / task_path).parent), PROOF)
    reserved = dependent_reservation(owner, root, task_path, task)
    checked = [e for e in task['orchestration']['events'] if e['revision'] > initial['revision']]
    return {'old_verifications': hashes, 'ordinary_verification': o.hash_json(verification),
            'technical_order': [{'kind': e['kind'], 'revision': e['revision'], 'sha256': e['sha256']} for e in checked],
            'technical_worker_admitted_scope': o._EDITION_WORK + '/' + ASSIGNMENT,
            'technical_outcome': outcome, 'technical_binding': binding,
            'negative_controls': negatives, 'app_compatibility_mirror': app_mirror,
            'subsequent_dependent_reservation': reserved,
            'original_event_count': len(initial['orchestration']['events']),
            'runtime_manifest_fixture_only': {'preimage_sha256': sha(old_runtime), 'fixture_sha256': sha(pretty(manifest))}}


def padded(owner, original, target, folder):
    """Size a valid state using ordinary synthetic thread references only."""
    draft = deepcopy(original)
    stamp = draft['created_at']
    template = {'thread_id': 'fixture-capacity-000000', 'title': 'x' * 180,
                'first_seen_at': stamp, 'last_seen_at': stamp}
    gap = target - len(compact(draft))
    require(gap > 2 * len(compact(template)), 'Fixture padding target is too small')
    count, remaining = divmod(gap, len(compact(template)))
    rows = [dict(template, thread_id=f'fixture-capacity-{i:06d}') for i in range(count)]
    rows[-1]['title'] += 'x' * remaining
    require(len(rows[-1]['title']) <= 500, 'The final title exceeded its independent bound')
    draft['thread_refs'].extend(rows)
    exact = owner.canonical_state(draft)
    require(len(compact(exact)) == target, 'Selected fixture state length differs')
    return exact


def check_actual_admissions(owner, root, task_path, task, files):
    source = load(root, 'tools/physics/source_records.py', 'fixture_retained_records')
    current = task['orchestration']
    historical = {}
    for row in (value for value in files.values() if 'retained_admission' in value['provenance']):
        rev = row['provenance']['retained_admission']
        path, = [key for key, value in files.items() if value is row]
        ref = {'path': path, 'sha256': row['sha256']}
        aid = 'pilot-fidelity-math' if rev == 368 else 'pilot-current-reconstruct-math'
        a = current['assignments'][aid]
        binding = {'task_path': task_path, 'assignment': aid, 'actor': a['native_id'],
                   'generation': 2, 'execution': current['execution_id']}
        retained = source.task_record(binding, ref)
        saved = retained['orchestration']['assignments'][aid]
        require(retained['revision'] == rev and saved['state'] == 'active'
                and saved['round'] == a['round'], 'Changed retained admission identity')
        owner.orch.edition_admission_history(task, retained, aid)
        scope = source.retained_scope(binding, ref)
        require(str(scope.relative_to(root)) in saved['fit']['writes'],
                'Retained admission grants a different namespace')
        historical[rev] = {'reference': ref, 'binding': binding, 'round': saved['round'],
                           'function': saved['function'], 'bytes': row['bytes'],
                           'current_status': a['state'], 'scope': scope.relative_to(root).as_posix()}
    require(set(historical) == {368, 447}, 'Both actual wide admissions must reopen')
    mixed = {rev: expected_error(lambda: source.retained_scope(
            historical[rev]['binding'], historical[other]['reference']), 'scope_lease')
             for rev, other in ((368, 447), (447, 368))}
    return {'records': historical, 'mixed_actor_round_refusal': mixed}


def response_payload(text):
    return {'work_completed': [text], 'verification_evidence': ['Confined fixture execution.'],
            'user_response_summary': text, 'current_summary': text,
            'next_step': 'Complete the bounded fixture checks.',
            'blockers': [], 'open_questions': [], 'relevant_files': []}


def synthetic_responses(owner, root, task_path, task):
    """Construct the valid fixture support series without any live response reads."""
    latest = task['last_response']
    payload = response_payload('Synthetic support for the isolated response-series fixture.')
    folder = Path(task_path).parent
    for seq in range(1, task['response_count'] + 1):
        timestamp = latest['created_at'] if seq == task['response_count'] else task['created_at']
        generated = owner.canonical_response_filename(seq, timestamp)
        response = owner.canonical_response_id(seq)
        path = folder / 'responses' / generated
        if seq == task['response_count']:
            require(path == folder / latest['path'], 'Synthetic last-response locator differs')
            payload['supersedes_response_id'] = latest['supersedes_response_id']
        rendered = owner.render_response_markdown(task, task, payload, response, timestamp)
        write(root, path, rendered.encode())


def operation(owner, root, task, kind, data, name):
    o = task['orchestration']
    event = {'event_id': name, 'actor': o['writer'], 'execution_id': o['execution_id'],
             'generation': o['generation'], 'kind': kind, 'data': data}
    payload = {'event': event, 'response': response_payload('Isolated selected-owner transaction check.')}
    return owner.response_transaction('orchestrate', root, root / 'Tasks', TASK_ID, task['revision'], payload)


def observe_transaction(owner, root, task_path, state):
    folder = (root / task_path).parent
    o = state['orchestration']
    aid = o['manager_id']
    scope = Path(o['assignments'][aid]['fit']['writes'][1])
    artifact = scope / 'fixture-embedded-stress-artifact.txt'
    raw = b'x' * 248_999 + b'\n'
    source = write(root, artifact, raw)
    event = {'artifact_id': 'fixture-embedded-stress-artifact', 'assignment_id': aid,
             'source_path': source['path']}
    snapshot = file_bytes(root, task_path)
    try:
        os.environ['TASK_STATE_FAULT'] = 'after_response_publish'
        caught = expected_error(lambda: operation(owner, root, state, 'artifact.register',
                                                    event, 'Fixture-Embedded-Stress'), 'TRANSACTION_INCOMPLETE')
    finally:
        os.environ.pop('TASK_STATE_FAULT', None)
    operation_file, = (root / 'Tasks/.tmp').glob('TXN-*.json')
    actual, intent_text = owner.read_transaction_intent(operation_file, root / 'Tasks')
    actual_raw = intent_text.encode()
    retained_intent = write(root, 'Inputs/observed-interrupted-intent.json', actual_raw, 0o600)
    existing_state = actual['planned_state']
    planned = owner.task_json_text(existing_state, folder).encode()
    require(actual['pre_state_sha256'] == sha(snapshot) and file_bytes(root, task_path) == snapshot
            and actual['post_state_sha256'] == sha(planned)
            and sha(actual['response_content'].encode()) == actual['response_sha256']
            and actual['expected_revision'] == state['revision'], 'Genuine intent does not bind the exact fork')
    embedded, = actual['artifacts']
    require(len(raw) == len(b64decode(embedded['content_base64'], validate=True))
            and b64decode(embedded['content_base64'], validate=True) == raw
            and embedded['sha256'] == source['sha256'], 'Genuine embedded artifact differs')
    overhead = len(actual_raw) - len(planned)
    require(overhead >= PRIOR_INTENT_OVERHEAD and len(actual_raw) <= INTENT_MAX
            and STATE_MAX - 10_000 < len(planned) <= STATE_MAX, 'Missed near-limit combined observation')

    # Preserve the captured structure, check both exact finite byte ceilings
    # together, then restore the actual untouched intent for recovery.
    boundary = deepcopy(actual)
    boundary['planned_state'] = deepcopy(existing_state)
    current_size = len(planned)
    require(boundary['planned_state']['thread_refs'][-1]['title'], 'No sized fixture thread')
    remaining = STATE_MAX - current_size
    stamp = existing_state['created_at']
    row = {'thread_id': 'combined-boundary-000000', 'title': 'x' * 180,
           'first_seen_at': stamp, 'last_seen_at': stamp}
    full, extra = divmod(remaining, len(compact(row)))
    require(full >= 1, 'Insufficient remaining space for exact boundary')
    rows = [dict(row, thread_id=f'combined-boundary-{i:06d}') for i in range(full)]
    rows[-1]['title'] += 'x' * extra
    boundary['planned_state']['thread_refs'].extend(rows)
    boundary['planned_state'] = owner.canonical_state(boundary['planned_state'])
    exact_state = owner.task_json_text(boundary['planned_state'], folder).encode()
    require(len(exact_state) == STATE_MAX, 'Wrong combined embedded state size')
    require(not owner.validate_state_shape(boundary['planned_state'], folder, exact_state.decode()),
            'Invalid exact combined state')
    boundary['post_state_sha256'] = sha(exact_state)
    exact_intent = owner.transaction_intent_text(boundary, folder).encode()
    delta = INTENT_MAX - len(exact_intent)
    require(0 < delta < owner.MAX_RESPONSE_BYTES - len(boundary['response_content'].encode()),
            'The intent probe would cross the preserved response budget')
    boundary['response_content'] += 'x' * delta
    boundary['response_sha256'] = sha(boundary['response_content'].encode())
    exact_intent = owner.transaction_intent_text(boundary, folder).encode()
    require(len(exact_intent) == INTENT_MAX, 'Wrong exact combined intent size')
    retained_boundary = write(root, 'Inputs/exact-combined-boundary-intent.json', exact_intent, 0o600)
    op = operation_file.relative_to(root)
    write(root, op, exact_intent)
    require(owner.read_transaction_intent(operation_file, root / 'Tasks')[0] == boundary,
            'Exact combined intent failed to reopen')
    write(root, op, exact_intent + b' ')
    too_large = expected_error(lambda: owner.read_transaction_intent(operation_file, root / 'Tasks'),
                               'JSON_TOO_LARGE')
    boundary['response_content'] += 'x'
    boundary['response_sha256'] = sha(boundary['response_content'].encode())
    cannot_write = expected_error(lambda: owner.transaction_intent_text(boundary, folder), 'ORCH_INTENT_LIMIT')
    wrong_identity = {}
    for key, value in (('actor', '/fixture/unrelated'), ('generation', 1),
                       ('execution_id', 'OTHER'), ('post_state_sha256', '0' * 64)):
        wrong_identity[key] = expected_error(lambda: owner.transaction_intent_text({**actual, key: value}, folder),
                                             'TASK_CAPACITY_INTENT')['code']
    write(root, op, compact({**actual, 'task_id': 'TASK-20261115-AAAAAAAA'}))
    wrong_task = expected_error(lambda: owner.read_transaction_intent(operation_file, root / 'Tasks'),
                                'JSON_TOO_LARGE')
    write(root, op, actual_raw)
    binding = {'actor': o['writer'], 'execution_id': o['execution_id'], 'generation': o['generation']}
    restored = owner.reconcile_transaction(root, root / 'Tasks', TASK_ID, state['revision'],
                                           operation_file.stem, actor_payload=binding)
    require(restored['mutated'] and not operation_file.exists()
            and file_bytes(root, task_path) == planned
            and sha(file_bytes(root, Path(task_path).parent / actual['response_path'])) == actual['response_sha256']
            and sha(file_bytes(root, Path(task_path).parent / embedded['path'])) == embedded['sha256'],
            'Interrupted intent did not reconcile to its actual original bytes')
    duplicate = owner.reconcile_transaction(root, root / 'Tasks', TASK_ID, state['revision'],
                                            operation_file.stem, actor_payload=binding)
    require(duplicate['status'] == 'already_reconciled', 'Same exact recovery was not idempotent')
    return existing_state, exact_state, {
        'start_state_bytes': len(snapshot), 'post_state_bytes': len(planned),
        'interruption': caught['code'], 'injected_fault': 'after_response_publish',
        'intent_bytes': len(actual_raw), 'intent_overhead_bytes': overhead,
        'captured_interrupted_intent': retained_intent, 'captured_boundary_control': retained_boundary,
        'prior_proven_intent_overhead_bytes': PRIOR_INTENT_OVERHEAD,
        'embedded_artifact_bytes': len(raw), 'embedded_artifact_sha256': embedded['sha256'],
        'committed_state_sha256': sha(planned), 'exact_intent_bytes': len(exact_intent),
        'exact_embedded_state_bytes': len(exact_state), 'wrong_intent_scope': wrong_identity,
        'wrong_task_refusal': wrong_task['code'], 'intent_plus_one_reader': too_large['code'],
        'intent_plus_one_writer': cannot_write['code'], 'reconcile': restored['status'], 'retry': duplicate['status']}


def bounded_readers(owner, root, task_path, state, exact):
    from collaboration_install import assess_project
    from collaboration_task import Context, provider_profile
    from project_app_work import compatibility, detail, owner_read

    folder = (root / task_path).parent
    write(root, task_path, exact, 0o600)
    write(root, Path(task_path).parent / 'TASK.md', owner.render_task_markdown(state).encode())
    write(root, 'Tasks/INDEX.md', owner.render_index_markdown([state], state['updated_at']).encode())
    raw = file_bytes(root, task_path)
    reference_ids = state['orchestration']['artifacts']
    board = reference_ids['fixture-analytical-capacity-board']
    board_ref = reference(root, Path(task_path).parent / board['path'])
    o = state['orchestration']
    a = o['assignments'][READER_ASSIGNMENT]
    context = Context(root, task_path, READER_ASSIGNMENT, a['native_id'], o['execution_id'],
                      o['generation'], board_ref)
    context.current()
    require(context.task_sha256 == sha(raw), 'Collaboration reader selected different bytes')
    selected, providers = provider_profile(root)
    inventory = {path.relative_to(root).as_posix(): sha(path.read_bytes())
                 for path in (root / COLLAB).rglob('*') if path.is_file()}
    health = assess_project(root, expected_inventory=inventory)
    require(selected == 'current' and health['ready'], f'Wrong staged collaboration closure: {health}')

    class Reader(SimpleNamespace):
        def reference(self, owner_name, identifier, title, **items):
            return {'owner': owner_name, 'id': identifier, 'title': title, **items}

    reader = Reader(root=root, package_root=root / APP, project_id='sys4ai-the-aether-flow')
    task_row, task_files = compatibility(reader, 'task')
    _, memory_files = compatibility(reader, 'memory')
    newly_selected = [name for name in task_files if name.endswith('-analytical.json')]
    require(len(newly_selected) == 1 and newly_selected[0] in memory_files
            and task_row['commands'] == ['status', 'list', 'show', 'continue'],
            'Incomplete App Task or inherited memory owner closure')
    projected = owner_read(reader, 'task', 'continue', TASK_ID)
    packet = projected['continuation']
    require(projected['mutated'] is False and 'task' not in projected
            and packet['sha256'] == sha(raw) and packet['canonical_bytes'] == STATE_MAX
            and Path(packet['canonical_state_path']) == root / task_path,
            'App continuation did not bind the exact expanded Task')
    work = detail(reader, TASK_ID)
    require(work['status'] == 'ready' and work['item']['revision'] == state['revision']
            and work['item']['source']['sha256'] == sha(raw), 'Normal Work detail differs')
    direct = subprocess.run([sys.executable, '-I', '-S', '-B', str(root / TASK_FILE),
                             '--project-root', str(root), 'show', TASK_ID],
                            cwd=root, capture_output=True, check=True, timeout=50)
    raw_size = len(direct.stdout)
    require(raw_size > APP_LIMIT and json.loads(direct.stdout)['task'] == context.task,
            'Unexpected direct owner output')
    over = expected_error(lambda: owner_read(reader, 'task', 'show', TASK_ID), 'owner_output_limit')
    require(file_bytes(root, task_path) == raw, 'Bounded readers changed the fixture bytes')
    return {'canonical_state_bytes': STATE_MAX, 'task_sha256': sha(raw), 'revision': state['revision'],
            'task_path': task_path, 'collaboration_provider': selected, 'collaboration_pinned_files': len(providers),
            'current_bound_board_reopened': True, 'app_continue_bytes': len(compact(projected)),
            'app_work_detail': 'ready', 'direct_raw_show_bytes': raw_size, 'app_raw_limit_bytes': APP_LIMIT,
            'app_raw_show_refusal': over['code'], 'app_memory_static_task_pins_match': True,
            'readers_retained_exact_bytes': True, 'service_started': False}


def stage_bounded_reader(owner, root, task_path, current, scope):
    """Use a new fixture-bound catalog without changing any real manager fields."""
    role, runtime = fixture_role_runtime(root)
    o = current['orchestration']
    board = o['artifacts']['fixture-analytical-capacity-board']
    board_ref = reference(root, Path(task_path).parent / board['path'])
    baseline = {
        'objective': 'Reopen the expanded Task through the collaboration reader.',
        'requirements': ['PLAN-20261115-1065D00E r2 / TASK-007'],
        'inputs': [board_ref], 'dependencies': [], 'category': 'generic',
        'criteria': ['Use the exact selected provider and Task bytes.'],
        'rationale': 'Fixture-only actor with a catalog bound to this isolated root.',
        'reads': [board_ref['path']], 'writes': [scope], 'protected': ['Tasks'],
        'authority': 'Confined read control.',
        'implementation_required': False, 'deliverable': 'Bounded read observation.',
        'stop': 'Finish after the exact reader opens.',
        'slots': [{'slot': 'reader', 'function': 'worker', 'perspective': 'Bounded reader', 'solver_slot': None}],
    }
    current = apply(owner, root, task_path, current, 'subtask.define',
                    {'subtask_id': READER_SUBTASK, 'baseline': baseline})
    digest = current['orchestration']['subtasks'][READER_SUBTASK]['digest']
    context = [reference(root, Path(task_path).parent / f'artifacts/orchestration/baseline_{digest}.json'),
               board_ref]
    fit = {'objective': baseline['objective'], 'capabilities': ['Bounded collaboration read'],
           'reads': baseline['reads'], 'writes': [scope], 'deliverable': baseline['deliverable'],
           'tools': ['exec_command'], 'skills': ['collaborate'], 'authority': baseline['authority'],
           'risk': 'Synthetic fixture context.', 'stop': baseline['stop'], 'rationale': baseline['rationale']}
    current = apply(owner, root, task_path, current, 'assignment.reserve', {
        'assignment_id': READER_ASSIGNMENT, 'subtask_id': READER_SUBTASK, 'slot': 'reader',
        'role': role, 'fit': fit, 'runtime': runtime, 'settings': o['settings'], 'context': context})
    actor = o['writer'] + '/fixture_analytical_capacity_reader'
    current = apply(owner, root, task_path, current, 'assignment.receipt', {
        'assignment_id': READER_ASSIGNMENT, 'receipt': {'tool': 'collaboration.spawn_agent',
                                                         'result': {'task_name': actor}}})
    return apply(owner, root, task_path, current, 'assignment.reads', {
        'assignment_id': READER_ASSIGNMENT, 'role_reads': {
            'agents_sha256': role['agents_sha256'], 'role_sha256': role['role_sha256'],
            'evidence': 'Synthetic read of the exact fixture role bundle.'}})


def capacity_checks(owner, root, task_path, files):
    provider_modules(root)
    folder = (root / task_path).parent
    r128 = file_bytes(root, 'Inputs/task-r128.json', files['Inputs/task-r128.json'])
    require(sha(r128) == R128, 'Wrong frozen r128')
    write(root, task_path, r128, 0o600)
    anchor = read_task(owner, root, task_path)
    require(anchor['revision'] == 128 and owner.task_json_text(anchor, folder).encode() == r128,
            'r128 byte encoding changed')
    selected = owner.capacity_policy(folder)
    prior_asset = '.agents/skills/agent-task/assets/task-capacity-TASK-20261115-13533EC8-successor.json'
    prior_row = json.loads(file_bytes(root, prior_asset, files[prior_asset]))['exceptions'][0]
    require({key for key in selected if selected[key] != prior_row[key]} ==
            {'state_max_bytes', 'intent_max_bytes'}, 'Changed unrelated capacity selection')
    require((selected['state_max_bytes'], selected['intent_max_bytes']) == (STATE_MAX, INTENT_MAX),
            'Wrong independent selected capacity limits')
    for name, expected in ((owner.CAPACITY_TASK_FOLDER, (2_000_000, 2_000_000)),
                           (owner.MIGRATION_CAPACITY_TASK_FOLDER, (24_000_000, 25_000_000))):
        policy = owner.capacity_policy(root / 'Tasks' / name)
        require((policy['state_max_bytes'], policy['intent_max_bytes']) == expected,
                'Changed prior historical exception')
    o = owner.orch
    require((owner.MAX_JSON_BYTES, owner.MAX_PAYLOAD_BYTES, owner.TASK_ENCODING_CUTOVER_BYTES,
             owner.MAX_RESPONSE_BYTES, o._EDITION_METADATA_BYTES, o._EDITION_JOB_BYTES,
             o._EDITION_JOB_SECONDS, o._EDITION_WINDOW, o._EDITION_WINDOW_BYTES,
             o._EDITION_NODE_ITEMS, o._EDITION_NODE_READS) ==
            (1_000_000, 1_000_000, 1_000_000, 250_000, 250_000, 128 * 1024 * 1024, 300,
             20, 32768, 32, 256), 'Independent ordinary and edition reader limits changed')
    require(o._EDITION_TASK_BYTES == STATE_MAX, 'The edition Task bound differs')
    bounded_assignments = [f'fixture-assignment-{index}' for index in range(500)]
    o.strings(bounded_assignments)
    assigned_list = expected_error(lambda: o.strings([*bounded_assignments, 'fixture-assignment-500']),
                                   'ORCH_LIST')
    r471 = file_bytes(root, 'Inputs/task-r471.json', files['Inputs/task-r471.json'])
    write(root, task_path, r471, 0o600)
    base = read_task(owner, root, task_path)
    history = check_actual_admissions(owner, root, task_path, base, files)
    synthetic_responses(owner, root, task_path, base)
    base_orch = base['orchestration']
    manager = base_orch['manager_id']
    scope = base_orch['assignments'][manager]['fit']['writes'][1]
    reader_scope = owner.orch._EDITION_WORK + '/' + READER_ASSIGNMENT
    board_name = scope + '/fixture-analytical-capacity-board.json'
    board = {'version': 1, 'project': str(root), 'task': TASK_ID, 'execution': base_orch['execution_id'],
             'generation': base_orch['generation'], 'manager': manager,
             'participants': {
                 manager: {'namespace': scope + '/collaboration', 'subtask_id': None},
                 READER_ASSIGNMENT: {'namespace': reader_scope + '/collaboration', 'subtask_id': READER_SUBTASK}},
             'subtasks': {READER_SUBTASK: {
                 'phase': 'integration', 'audience': [READER_ASSIGNMENT],
                 'independent_first_pass': False, 'reviewer_first_pass': False,
                 'exchange_stop': 'Finish the bounded read.'}},
             'topology': 'common-store-cooperative',
             'bounds': {'output_bytes': 32768, 'page_items': 20, 'record_bytes': 65536}}
    write(root, board_name, pretty(board))
    before = operation(owner, root, base, 'artifact.register', {
        'artifact_id': 'fixture-analytical-capacity-board', 'assignment_id': manager, 'source_path': board_name},
        'Fixture-Capacity-Board')
    require(before['mutated'], 'Fixture board did not register')
    current = stage_bounded_reader(owner, root, task_path, read_task(owner, root, task_path), reader_scope)
    exact_pre = padded(owner, current, STATE_MAX - 7_000, folder)
    save_task(owner, root, task_path, exact_pre)
    recovered, exact, recovery = observe_transaction(owner, root, task_path, exact_pre)
    require(recovered['orchestration']['events'][:len(base_orch['events'])] == base_orch['events'],
            'The selected actual r471 event prefix changed')
    write(root, task_path, exact, 0o600)
    boundary, raw = owner.read_task_json(folder)
    require(raw.encode() == exact and len(exact) == STATE_MAX, 'Wrong exact state read')
    with temporary_bytes(root, task_path, exact + b' '):
        state_reader = expected_error(lambda: owner.read_task_json(folder), 'JSON_TOO_LARGE')
        edition_reader = expected_error(lambda: o._edition_read(root, task_path, limit=o._EDITION_TASK_BYTES),
                                        'ORCH_EDITION_ASSET')
    past = deepcopy(boundary)
    past['thread_refs'][-1]['title'] += 'x'
    state_writer = expected_error(lambda: owner.task_json_text(past, folder), 'ORCH_STATE_LIMIT')

    ancestry = {}
    for label, field, bad in (('writer', 'writer', '/fixture/wrong-writer'),
                              ('generation', 'generation', 1),
                              ('execution', 'execution_id', 'OTHER')):
        wrong = deepcopy(boundary)
        wrong['orchestration'][field] = bad
        ancestry[label] = expected_error(lambda: owner.state_capacity(wrong, folder), 'TASK_CAPACITY_ANCESTRY')['code']
    wrong = deepcopy(boundary)
    wrong['orchestration']['events'][0]['event_id'] += '-detached'
    ancestry['detached_prefix'] = expected_error(lambda: owner.state_capacity(wrong, folder),
                                                  'TASK_CAPACITY_ANCESTRY')['code']
    wrong = deepcopy(anchor)
    wrong['current_summary'] = 'Fixture stale r128 body.'
    ancestry['wrong_r128_preimage'] = expected_error(lambda: owner.state_capacity(wrong, folder),
                                                      'TASK_CAPACITY_PREIMAGE')['code']
    wrong_root = root / 'unrelated' / folder.name
    require(owner.state_capacity(boundary, wrong_root) == owner.MAX_JSON_BYTES, 'Widened unrelated Task')
    with temporary_bytes(root, 'project.json', b'{"project_id":"fixture-other"}\n'):
        wrong_project = expected_error(lambda: owner.read_task_json(folder), 'TASK_CAPACITY_IDENTITY')
    chosen = next(path for path in files if path.endswith('-analytical.json'))
    unchanged_policy = file_bytes(root, chosen, files[chosen])
    with temporary_bytes(root, chosen, unchanged_policy + b' '):
        bad_policy = expected_error(lambda: owner.read_task_json(folder), 'TASK_CAPACITY_POLICY')
    require(file_bytes(root, prior_asset, files[prior_asset]), 'The old capacity policy disappeared')
    readers = bounded_readers(owner, root, task_path, boundary, exact)
    return {
        'r128_sha256': sha(r128), 'r471_sha256': sha(r471), 'actual_retained_admissions': history,
        'state_bytes': len(exact), 'state_plus_one_reader': state_reader['code'],
        'state_plus_one_writer': state_writer['code'], 'edition_plus_one_reader': edition_reader['code'],
        'wrong_project': wrong_project['code'], 'wrong_policy_bytes': bad_policy['code'],
        'state_ancestry_refusals': ancestry, 'ordinary_and_other_contract_limits_exact': True,
        'distinct_500_assignment_entries_allowed': assigned_list['code'],
        'fixture_response_series_is_synthetic': True, 'genuine_interrupted_intent': recovery,
        'bounded_readers': readers,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('kind', choices=('predecessor', 'compatibility', 'capacity'))
    parser.add_argument('project', type=Path)
    parser.add_argument('root', type=Path)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('manifest_sha256')
    options = parser.parse_args()
    root = options.root
    require(root == root.resolve() and root.is_relative_to(options.project), 'Wrong fixture root')
    manifest_raw = options.manifest.read_bytes()
    require(sha(manifest_raw) == options.manifest_sha256, 'Closed fixture manifest differs')
    manifest = json.loads(manifest_raw)
    require(Path(manifest['project']) == options.project, 'Manifest from different project')
    task_path = manifest['selected_task_path']
    files = manifest['fixture_roots']['predecessor' if options.kind == 'predecessor' else 'candidate']
    check_closed(root, files)
    opened, compiled = confine(options.project, root, task_path, files)
    os.chdir(root)
    tempfile.tempdir = str(root)
    owner = load(root, TASK_FILE, 'confined_task_owner')
    require(Path(owner.orch.__file__) == root / ORCH_FILE, 'Wrong loaded orchestration owner')
    initial = read_task(owner, root, task_path)
    require(initial['revision'] == 395, 'Wrong sealed predecessor revision')
    if options.kind == 'predecessor':
        result = {'original_verifications': verify_original(owner, root, task_path, initial),
                  'ordinary_verified': owner.orch.hash_json(inspect(owner, root, task_path, initial, ORDINARY))}
        check_closed(root, files)
    elif options.kind == 'compatibility':
        result = compatibility_checks(owner, root, task_path, initial)
    else:
        result = capacity_checks(owner, root, task_path, files)
    result.update(status='passed', qualification=options.kind, checked_open_root=str(root),
                  initial_manifest_sha256=options.manifest_sha256, initial_closed_membership=len(files),
                  host_denied_live_task_read=True, observed_absolute_fixture_opens=len(opened),
                  checked_code_before_execution=sorted(compiled))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
