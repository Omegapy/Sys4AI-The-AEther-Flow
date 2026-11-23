"""Prepare selected provider postimages and hash-checked, closed test mirrors."""

import ast
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import stat

WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
TASK_DIR = WORK.parents[1]
INPUTS = TASK_DIR / 'manager/g2-analytical-capacity-inputs'
CURATED = TASK_DIR / 'manager/g2-capacity-proof-curated-r395'
SUPPLEMENT = INPUTS / 'retained-admissions/closed-manifest.json'
PREIMAGES = WORK / 'preimages'
POSTIMAGES = WORK / 'postimages'
FIXTURES = WORK / 'fixtures'

SCRIPTS = '.agents/skills/agent-task/scripts'
TASK = f'{SCRIPTS}/task_state.py'
ORCH = f'{SCRIPTS}/orchestration_state.py'
NATIVE = f'{SCRIPTS}/native_observations.py'
CONTRACT = '.agents/skills/agent-task/references/task-system-contract.md'
COLLAB = '.agents/skills/collaborate'
COLLAB_TASK = f'{COLLAB}/scripts/collaboration_task.py'
COLLAB_INSTALL = f'{COLLAB}/scripts/collaboration_install.py'
ROLE_CATALOG = '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'
APP = '.agents/skills/ontology'
APP_PINS = f'{APP}/assets/project-app/owner-compatibility.json'
RUNTIME_MANIFEST = f'{APP}/explorer/assets/manifest.json'
CHANGED = (TASK, ORCH, COLLAB_TASK, COLLAB_INSTALL, APP_PINS)
SELECTED_STATE = 5_100_000
SELECTED_INTENT = 5_450_000

PIN_TICKET = '6a642ddc2dce40bbf9a12265cb8ea865de9d797955ba965362aead11472b6f82'
PIN_CURATED = '0f7278aae6fdc84956eab24f637e41d1bd5f963d86996be69cf4e6e0a5021dfa'
PIN_SUPPLEMENT = '65dd67911d2ab43e9273adfb678516737d636cf47269b00c005f7b239dbc0b2f'
PIN_CONTRACT = '7ac43782836e08a4f685b7b2f155d665d84578aa95e62dcffb5180d2e3180a4f'


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def sha(raw):
    return sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def posix(relative):
    path = PurePosixPath(relative)
    require(path.parts and not path.is_absolute() and '..' not in path.parts
            and path.as_posix() == str(relative), f'Unsafe relative path: {relative}')
    return path


def read(root, relative, expected=None):
    """Validate every component before reading a checked regular leaf."""
    path = root
    require(root.resolve() == root and root.is_dir(), f'Invalid root: {root}')
    parts = posix(relative).parts
    for part in parts[:-1]:
        path /= part
        require(stat.S_ISDIR(path.lstat().st_mode), f'Unsafe source directory: {path}')
    path /= parts[-1]
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb') as stream:
        initial = path.lstat()
        before = os.fstat(stream.fileno())
        require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1
                and os.path.samestat(initial, before), f'Unsafe source leaf: {path}')
        mode = stat.S_IMODE(before.st_mode)
        if expected:
            require(before.st_size == expected.get('bytes', before.st_size)
                    and mode == expected.get('mode', mode), f'Source size or mode changed: {path}')
        raw = stream.read(before.st_size + 1)
        after = os.fstat(stream.fileno())
    require(len(raw) == before.st_size and after.st_size == before.st_size
            and after.st_mtime_ns == before.st_mtime_ns and after.st_ctime_ns == before.st_ctime_ns
            and os.path.samestat(path.lstat(), after), f'Source changed: {path}')
    record = {'sha256': sha(raw), 'mode': mode, 'bytes': len(raw)}
    if expected:
        require(record['sha256'] == expected['sha256'], f'Source digest changed: {path}')
    return raw, record


def put(root, relative, raw, mode=0o644):
    rel = posix(relative)
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(raw)
    path.chmod(mode)
    return read(root, rel)[1]


def pinned(relative, checksum):
    return read(PROJECT, relative, {'sha256': checksum})[0]


def load(path, sha256):
    return json.loads(pinned(path.relative_to(PROJECT), sha256))


def replace_once(raw, old, new):
    require(raw.count(old) == 1, f'Expected one exact source anchor: {old[:100]!r}')
    return raw.replace(old, new, 1)


def assignment(raw, name):
    tree = ast.parse(raw)
    node, = [n for n in tree.body if isinstance(n, ast.Assign) and any(
        isinstance(t, ast.Name) and t.id == name for t in n.targets)]
    return node, ast.literal_eval(node.value)


def package(ticket, curated):
    before = {}
    for row in ticket['nominated_preimages']:
        path = row['source']['path']
        raw, info = read(PROJECT, row['retained']['path'], row['retained'] | {
            key: row[key] for key in ('mode', 'bytes')})
        require(info == curated['files'][path], f'r242 and nominated installed preimage differ: {path}')
        require(read(PROJECT, path, info)[0] == raw, f'Installed preimage differs: {path}')
        put(PREIMAGES, path, raw, info['mode'])
        before[path] = raw, info
    contracts = [
        {'path': CONTRACT, 'sha256': PIN_CONTRACT},
        *ticket['preserve_assets'],
    ]
    for ref in contracts:
        path = ref['path']
        raw, info = read(PROJECT, path, ref)
        put(PREIMAGES, path, raw, info['mode'])
    asset_name = ticket['expected_absent_asset']
    dest = PROJECT / asset_name
    require(not dest.exists() and not dest.is_symlink(), f'Expected absent live asset: {dest}')
    old_asset = ticket['previous_asset']
    raw = pinned(old_asset['path'], old_asset['sha256'])
    new_asset = replace_once(raw, b'"state_max_bytes": 2600000', b'"state_max_bytes": 5100000')
    new_asset = replace_once(new_asset, b'"intent_max_bytes": 2750000', b'"intent_max_bytes": 5450000')
    expected = json.loads(raw)
    expected['exceptions'][0].update(state_max_bytes=SELECTED_STATE, intent_max_bytes=SELECTED_INTENT)
    require(json.loads(new_asset) == expected, 'Unexpected capacity policy delta')
    post = {asset_name: put(POSTIMAGES, asset_name, new_asset)}
    task = replace_once(before[TASK][0],
        f'EDITION_CAPACITY_POLICY_SHA256 = "{old_asset["sha256"]}"'.encode(),
        f'EDITION_CAPACITY_POLICY_SHA256 = "{post[asset_name]["sha256"]}"'.encode())
    task = replace_once(task, ('"' + Path(old_asset['path']).name + '"').encode(),
                        ('"' + Path(asset_name).name + '"').encode())

    orch = replace_once(before[ORCH][0], b'_EDITION_TASK_BYTES = 2_600_000', b'_EDITION_TASK_BYTES = 5_100_000')
    branch = (WORK / 'inspection-compatibility.py.inc').read_bytes()
    marker = b'def _current_result_references(values, result, task, o, root, folder, *, field, nonempty=False):\n'
    orch = replace_once(orch, marker, branch + marker)
    marker = b"    if not _final_source_references(values, result, task, o, root, folder, field=field, nonempty=nonempty):\n"
    orch = replace_once(orch, marker,
        b"    if field == 'inspection' and _edition_admission_inspection(values, result, task, o, root, folder, nonempty):\n"
        b"        return\n" + marker)
    for path, data in ((TASK, task), (ORCH, orch)):
        post[path] = put(POSTIMAGES, path, data, before[path][1]['mode'])

    raw = before[COLLAB_TASK][0]
    node, profiles = assignment(raw, 'OWNER_PROFILES')
    collab_files = profiles['current']['files']
    for path in (TASK, ORCH):
        require(collab_files[path] == before[path][1]['sha256'], 'Unexpected prior collaboration provider pin')
        collab_files[path] = post[path]['sha256']
    collab_files[asset_name] = post[asset_name]['sha256']
    old_line = raw.splitlines(keepends=True)[node.lineno - 1]
    collab = replace_once(raw, old_line, f'OWNER_PROFILES = {profiles!r}\n'.encode())
    post[COLLAB_TASK] = put(POSTIMAGES, COLLAB_TASK, collab, before[COLLAB_TASK][1]['mode'])
    raw = before[COLLAB_INSTALL][0]
    _, prior_hash = assignment(raw, 'PROFILES_SHA256')
    profile_hash = sha(json.dumps(profiles, sort_keys=True, separators=(',', ':')).encode())
    collab = replace_once(raw, prior_hash.encode(), profile_hash.encode())
    post[COLLAB_INSTALL] = put(POSTIMAGES, COLLAB_INSTALL, collab, before[COLLAB_INSTALL][1]['mode'])

    app = json.loads(before[APP_PINS][0])
    files = app['owners']['task']['files']
    require(app['budgets']['output_bytes'] == 2_000_000, 'Independent App raw-result budget differs')
    for path in (TASK, ORCH):
        require(files[path] == before[path][1]['sha256'], 'Unexpected prior App provider pin')
        files[path] = post[path]['sha256']
    files[asset_name] = post[asset_name]['sha256']
    post[APP_PINS] = put(POSTIMAGES, APP_PINS, encode(app), before[APP_PINS][1]['mode'])
    return before, post, app, profiles


def leaves(root):
    result = set()
    for parent, dirs, files in os.walk(root, followlinks=False):
        for name in dirs:
            p = Path(parent) / name
            require(stat.S_ISDIR(p.lstat().st_mode), f'Unsafe fixture directory: {p}')
        for name in files:
            p = Path(parent) / name
            require(stat.S_ISREG(p.lstat().st_mode), f'Unsafe fixture leaf: {p}')
            result.add(p.relative_to(root).as_posix())
    return result


def verified_membership(root, files):
    require(leaves(root) == set(files), 'Mirror differs from its closed file manifest')
    for relative, info in files.items():
        read(root, relative, info)


def fixture(work, curated, ticket, before, post, app, profiles):
    root = FIXTURES / work
    root.mkdir(parents=True)
    written = {}

    def clone(destination, source, relative, expected, provenance):
        if destination in written:
            require(written[destination]['sha256'] == expected['sha256'],
                    f'Conflicting mirror destinations: {destination}')
            return
        raw, record = read(source, relative, expected)
        written[destination] = put(root, destination, raw, record['mode']) | {'provenance': provenance}

    curated_root = PROJECT / curated['fixture']
    verified_membership(curated_root, curated['files'])
    for path, info in curated['files'].items():
        if path not in (post if work == 'candidate' else ()):
            clone(path, curated_root, path, info, {'sealed_r395': info['sha256']})
    if work == 'candidate':
        for path, info in post.items():
            clone(path, POSTIMAGES, path, info, {'staged': path})
        for row in ticket['nominated_preimages']:
            path = row['source']['path']
            archive = TASK_DIR.relative_to(PROJECT).as_posix() + '/director/capacity-analytical-cutover'
            clone(archive + '/preimages/' + path, PREIMAGES, path, before[path][1], {'retained': path})
            if path in post:
                clone(archive + '/postimages/' + path, POSTIMAGES, path, post[path], {'staged': path})
    if work == 'predecessor':
        verified_membership(root, written)
        return written

    # Exact reviewed provider closures, and the direct installed runner plus templates.
    extras = dict(profiles['current']['files'])
    extras.update(app['owners']['task']['files'])
    extras.update(app['owners']['roles']['files'])
    extras.update(app['owners']['memory']['files'])
    for path, checksum in extras.items():
        if path not in written:
            clone(path, PROJECT, path, {'sha256': checksum}, {'declared_provider_pin': checksum})
    for path in ('AGENTS.md', 'SOUL.md', 'ROLE.md', 'Roles/INDEX.md',
                 'Roles/project-sub-agent/AGENTS.md', 'Roles/project-sub-agent/ROLE.md',
                 '.agents/skills/task/SKILL.md', '.agents/skills/agent-task/SKILL.md',
                 f'{APP}/scripts/project_app_sources.py', f'{APP}/scripts/project_app_work.py',
                 '.agents/skills/agent-task/assets/INDEX.md.template',
                 '.agents/skills/agent-task/assets/TASK.md.template',
                 '.agents/skills/agent-task/assets/Task-Response.md.template'):
        clone(path, PROJECT, path, read(PROJECT, path)[1], {'explicit_installed_operand': path})
    # The full current role catalog must agree with each active paired bundle.
    # Its fixed discovery namespace is already granted. Copy only each pair.
    for role in sorted((PROJECT / 'Roles').iterdir()):
        if role.is_dir() and (role / 'AGENTS.md').is_file() and (role / 'ROLE.md').is_file():
            for name in ('AGENTS.md', 'ROLE.md'):
                path = (role / name).relative_to(PROJECT).as_posix()
                clone(path, PROJECT, path, read(PROJECT, path)[1], {'explicit_current_role_pair': path})

    # A complete collaboration install can be assessed against explicit inventory
    # without opening the live control-record owner.
    install = (POSTIMAGES / COLLAB_INSTALL).read_bytes()
    _, collab_files = assignment(install, 'REQUIRED_FILES')
    for relative in (*collab_files, 'tests/test_installation.py'):
        path = COLLAB + '/' + relative
        if path not in written:
            clone(path, PROJECT, path, read(PROJECT, path)[1], {'explicit_collaboration_member': path})
    for ref in ticket['preserve_assets']:
        path = ref['path']
        if path not in written:
            clone(path, PREIMAGES, path, ref, {'preserved_asset': path})

    supplement = load(SUPPLEMENT, PIN_SUPPLEMENT)
    for row in supplement['rows']:
        clone(row['source']['path'], PROJECT, row['frozen']['path'], row['frozen'] | {
            name: row[name] for name in ('mode', 'bytes')}, {'retained_admission': row['revision']})
    for name, record in (('r128', ticket['retained_anchor']), ('r471', ticket['snapshot']['retained'])):
        clone(f'Inputs/task-{name}.json', PROJECT, record['path'], record, {'exact_frozen_task': name})
    settings = load(INPUTS / 'fixture-references/g2-bootstrap-native-capability-copy.json',
                    '44514fa471766fbb7d77ff9f4d10e5351ec1a265672dfb44d0caf40d2bbc32ce')
    ref = settings['frozen_copy']
    clone(settings['exact_current_settings_ref']['path'], PROJECT, ref['path'],
          ref | {'mode': settings['source_mode'], 'bytes': settings['bytes']},
          {'retained_manager_settings': ref['path']})
    verified_membership(root, written)
    return written


def main():
    require(PROJECT.name == 'Sys4AI-The-AEther-Flow' and WORK.is_relative_to(PROJECT), 'Wrong work location')
    ticket = load(INPUTS / 'reconciled-selected-task.json', PIN_TICKET)
    budget = json.loads(pinned(ticket['budget']['path'], ticket['budget']['sha256']))
    require((budget['rounded_state_candidate'], budget['rounded_intent_candidate']) ==
            (SELECTED_STATE, SELECTED_INTENT), 'Selected budget differs')
    curated = load(CURATED / 'manifest.json', PIN_CURATED)
    PREIMAGES.mkdir()
    POSTIMAGES.mkdir()
    FIXTURES.mkdir()
    before, post, app, profiles = package(ticket, curated)
    fixtures = {name: fixture(name, curated, ticket, before, post, app, profiles)
                for name in ('predecessor', 'candidate')}
    report = {'schema_version': 1, 'project': str(PROJECT), 'selected_task_path': ticket['task_path'],
              'retained_manifest': PIN_CURATED, 'fixture_roots': fixtures,
              'staged_files': post, 'prior_settings_adopted': False}
    put(WORK, 'fixture-manifest.json', encode(report))
    print(json.dumps({'fixture_files': {key: len(value) for key, value in fixtures.items()},
                      'postimages': post}, sort_keys=True))


if __name__ == '__main__':
    main()
