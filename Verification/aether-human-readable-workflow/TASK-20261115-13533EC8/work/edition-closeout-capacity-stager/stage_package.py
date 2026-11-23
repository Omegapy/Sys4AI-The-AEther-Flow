"""Stage the closeout provider from the closed, hash-pinned r1087 fixture."""

import ast
import json
import os
import re
import stat
from hashlib import sha256
from pathlib import Path


WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
MANAGER = WORK.parents[1] / 'manager'
SOURCE = MANAGER / 'g2-family-closeout-capacity-inputs-r1087'
INPUT_SHA = '00fbe3238c2613b8bf30d8212cbdcad773b27da72f515473e7d8f6cb23e0809a'
COMPATIBILITY = 'g2-family-guide-prose-capacity-compatibility-r1087.json'
COMPATIBILITY_SHA = 'd773f6fb89d2550989d0f743d29197de268761c2afb4063074184c219e1a6c76'
CONTRACT_SHA = 'd58f519a333dde3ad81605899077545bab0a5c4cc2c4b6a0c034837e62d72723'
DRAFT_SHA = 'f13ecb286661455b3bd65192f935f62151c02528210011392c9437c071d0a131'
STATE_MAX = 8_800_000
INTENT_MAX = 9_150_000
PROJECT_EVIDENCE = WORK.parents[1].relative_to(PROJECT).as_posix()
ARCHIVE = f'{PROJECT_EVIDENCE}/director/capacity-closeout-cutover'
PRIOR_ARCHIVE = f'{PROJECT_EVIDENCE}/director/capacity-final-cutover'
PROOF_ORDER = (
    'EDITION-ADMISSION', 'EDITION-CAPACITY-ANALYTICAL-READBACK',
    'EDITION-CAPACITY-FAMILY-READBACK', 'EDITION-CAPACITY-FINAL-READBACK',
)
EVENT_ORDER = (
    'subtask.define', 'assignment.reserve', 'assignment.receipt', 'assignment.reads',
    'assignment.observe', 'artifact.register', 'result.record', 'subtask.verify',
)
MAX_EVIDENCE = 250_000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def compact(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def encode(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def confined_path(root, name):
    path = root / name
    require(Path(name).as_posix() == name and not Path(name).is_absolute() and '..' not in Path(name).parts
            and path.resolve() == path and path.is_relative_to(root) and path != root,
            'Unsafe confined path: ' + name)
    return path


def members(root):
    require(root.is_dir() and root.resolve() == root, 'Unsafe fixture root: ' + str(root))
    paths = set()
    for base, dirs, files in os.walk(root, followlinks=False):
        for name in dirs:
            path = Path(base) / name
            require(not path.is_symlink(), 'Unexpected fixture directory: ' + str(path))
        for name in files:
            path = Path(base) / name
            require(stat.S_ISREG(path.lstat().st_mode), 'Unexpected fixture operand: ' + str(path))
            paths.add(path.relative_to(root).as_posix())
    return paths


def read(root, name, expected):
    require(expected is not None, 'Unadmitted fixture source: ' + name)
    path = confined_path(root, name)
    require(path.is_file(), 'Missing fixture operand: ' + str(path))
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as stream:
        before = os.fstat(stream.fileno())
        require(stat.S_ISREG(before.st_mode), 'Unexpected fixture operand: ' + str(path))
        if 'mode' in expected:
            require(stat.S_IMODE(before.st_mode) == expected['mode'], 'Mode changed: ' + str(path))
        if 'bytes' in expected:
            require(before.st_size == expected['bytes'], 'Size changed: ' + str(path))
        raw = stream.read()
        after = os.fstat(stream.fileno())
    require((before.st_size, before.st_mtime_ns, before.st_ctime_ns) ==
            (after.st_size, after.st_mtime_ns, after.st_ctime_ns) and len(raw) == before.st_size
            and digest(raw) == expected['sha256'], 'Fixture digest changed: ' + str(path))
    return raw


def put(root, name, raw, mode=0o644):
    path = confined_path(root, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(raw)
        os.fchmod(stream.fileno(), mode)
    return {'sha256': digest(raw), 'bytes': len(raw), 'mode': mode}


def replace_once(source, before, after):
    require(source.count(before) == 1, 'Expected one source anchor: ' + repr(before))
    return source.replace(before, after, 1)


def symbol(raw, name):
    matches = [node for node in ast.parse(raw).body if isinstance(node, ast.Assign) and
               any(isinstance(target, ast.Name) and target.id == name for target in node.targets)]
    require(len(matches) == 1, 'Expected one assignment: ' + name)
    return matches[0], ast.literal_eval(matches[0].value)


def apply_exact_diff(before, patch, name):
    source = before.splitlines(keepends=True)
    lines = patch.splitlines(keepends=True)
    require(lines[:2] == [f'--- a/{name}\n'.encode(), f'+++ b/{name}\n'.encode()],
            'The reviewed diff selected a different target.')
    output = []
    pos = 0
    offset = 2
    while offset < len(lines):
        header = re.fullmatch(rb'@@ -(\d+),(\d+) \+(\d+),(\d+) @@\n', lines[offset])
        require(header, 'Unexpected reviewed diff hunk.')
        old_start, old_count, new_start, new_count = (int(value) for value in header.groups())
        old_start -= 1
        require(pos <= old_start < len(source), 'Overlapping or detached diff hunk.')
        output.extend(source[pos:old_start])
        require(len(output) == new_start - 1, 'Diff has an unexpected postimage offset.')
        offset += 1
        old, new = [], []
        while offset < len(lines) and lines[offset][:1] in (b' ', b'+', b'-'):
            line = lines[offset]
            if line[:1] != b'+':
                old.append(line[1:])
            if line[:1] != b'-':
                new.append(line[1:])
            offset += 1
        require(len(old) == old_count and len(new) == new_count and source[old_start:old_start + old_count] == old,
                'Reviewed diff differs at its exact preimage offset.')
        pos = old_start + old_count
        output.extend(new)
    return b''.join(output + source[pos:])


def check_history(task, manifest, compatibility):
    o = task['orchestration']
    events = {event['revision']: event for event in o['events']}
    affected = compatibility['exact_affected_fields']
    require(tuple(affected) == PROOF_ORDER, 'The retained proof order changed.')
    for sid, selected in affected.items():
        lineage = manifest['verified'][sid]
        require(lineage['result_id'] == selected['result'], 'Wrong original result id: ' + sid)
        result = o['results'][selected['result']]
        verification = o['subtasks'][sid]['verified'][-1]
        for kind, body, sha in (('result.record', result, selected['result_sha256']),
                                ('subtask.verify', verification, selected['verification_sha256'])):
            pin = lineage['proof_events'][kind]
            event = events[pin['revision']]
            envelope = {key: val for key, val in event.items() if key not in ('revision', 'sha256')}
            require(event['kind'] == kind and event['data'] == body and digest(compact(body)) == sha == pin['body_sha256']
                    and event['sha256'] == digest(compact(envelope)) == pin['sha256'],
                    'The exact frozen proof differs: ' + sid + ' ' + kind)
        for field, chosen in selected['fields'].items():
            original = (result if field == 'checks' else verification)[field]
            require([row for row in original if row['path'] in manifest['exact_live_paths']] == chosen,
                    'Selected historical operands differ: ' + sid + ' ' + field)
    pins = affected[PROOF_ORDER[-1]]['events']
    require([pin['kind'] for pin in pins] == list(EVENT_ORDER)
            and [pin['revision'] for pin in pins] == list(range(989, 997)), 'Wrong final proof event order.')
    for pin in pins:
        event = events[pin['revision']]
        envelope = {k: v for k, v in event.items() if k not in ('sha256', 'revision')}
        require(event['kind'] == pin['kind'] and digest(compact(envelope)) == event['sha256'] == pin['sha256'],
                'Wrong final proof event digest at revision ' + str(pin['revision']))
    return pins


def main():
    manifest = json.loads(read(SOURCE, 'manifest.json', {'sha256': INPUT_SHA}))
    compatibility = json.loads(read(MANAGER, COMPATIBILITY, {'sha256': COMPATIBILITY_SHA}))
    draft = json.loads(read(MANAGER, 'g2-closeout-orchestration-matcher-draft.json', {'sha256': DRAFT_SHA}))
    read(MANAGER, 'g2-family-closeout-capacity-contract.md', {'sha256': CONTRACT_SHA})
    fixture = SOURCE / 'fixture'
    inventory = manifest['files']
    require(fixture == PROJECT / manifest['fixture'] and len(inventory) == 254, 'Wrong closed r1087 selection.')
    actual = members(fixture)
    if actual - inventory.keys():
        raise ValueError('Unadmitted fixture source: ' + min(actual - inventory.keys()))
    if inventory.keys() - actual:
        raise ValueError('Missing fixture operand: ' + min(inventory.keys() - actual))

    def source(name):
        return read(fixture, name, inventory.get(name))

    limits = compatibility['limits']
    overhead = compatibility['measured_intent_overhead']
    margin = INTENT_MAX - STATE_MAX - overhead
    require(limits == {'state': STATE_MAX, 'intent': INTENT_MAX}
            and compatibility['prior_combined_control']['intent_bytes'] -
            compatibility['prior_combined_control']['state_bytes'] == overhead == 341_650
            and margin == compatibility['headroom_after_exact_combined_control'] == 8_350,
            'The independent measured state and intent budgets differ.')
    task_path = manifest['task']['path']
    task = json.loads(source(task_path))
    require(task['revision'] == manifest['revision'] == compatibility['revision'] == 1087
            and manifest['task'] == compatibility['task']
            and manifest['task']['sha256'] == inventory[task_path]['sha256'], 'Wrong isolated Task.')
    pins = check_history(task, manifest, compatibility)
    task_file, orch_file, collab_file, install_file, app_file, runtime_file = manifest['exact_live_paths']
    prior_policy = manifest['active_policy']['path']
    new_policy = manifest['expected_absent_policy']
    require(new_policy not in inventory and not (fixture / new_policy).exists(), 'The closeout policy exists.')
    for live, row in zip(manifest['exact_live_paths'], compatibility['old_exact_pairs'], strict=True):
        before = source(live)
        require(row['installed'] == {'path': live, 'sha256': digest(before)}
                and len(before) == row['installed_bytes'] and inventory[live]['mode'] == row['mode']
                and source(row['reviewed']['path']) == before
                and digest(source(row['retained']['path'])) == row['retained']['sha256'] == row['original']['sha256']
                and row['reviewed']['path'] == f'{PRIOR_ARCHIVE}/postimages/{live}'
                and row['retained']['path'] == f'{PRIOR_ARCHIVE}/preimages/{live}', 'Prior cutover differs: ' + live)

    policy_before = source(prior_policy)
    require(digest(policy_before) == manifest['active_policy']['sha256'], 'Wrong selected final policy.')
    policy = replace_once(policy_before, b'"state_max_bytes": 8050000', b'"state_max_bytes": 8800000')
    policy = replace_once(policy, b'"intent_max_bytes": 8400000', b'"intent_max_bytes": 9150000')
    expected = json.loads(policy_before)
    expected['exceptions'][0].update(state_max_bytes=STATE_MAX, intent_max_bytes=INTENT_MAX)
    require(json.loads(policy) == expected, 'Policy fields outside selected capacities changed.')
    task_before = source(task_file)
    task_after = replace_once(task_before, f'EDITION_CAPACITY_POLICY_SHA256 = "{digest(policy_before)}"'.encode(),
                              f'EDITION_CAPACITY_POLICY_SHA256 = "{digest(policy)}"'.encode())
    task_after = replace_once(task_after, f'"{Path(prior_policy).name}"'.encode(), f'"{Path(new_policy).name}"'.encode())

    orch_before = source(orch_file)
    require(draft['exact_preimage'] == {'path': orch_file, 'bytes': len(orch_before), 'sha256': digest(orch_before)}
            and draft['compatibility'] == manifest['compatibility']
            and draft['patch']['path'] == f'{PROJECT_EVIDENCE}/manager/g2-closeout-orchestration-matcher-draft.patch',
            'The draft targets different review inputs.')
    patch = read(MANAGER, Path(draft['patch']['path']).name, {'sha256': draft['patch']['sha256']})
    orch_after = apply_exact_diff(orch_before, patch, orch_file)
    require(len(orch_after) == draft['candidate_bytes'] and digest(orch_after) == draft['candidate_sha256'],
            'The pinned candidate differs from its exact reviewed diff.')
    cap_before, cap_after = b'_EDITION_TASK_BYTES = 8_050_000', b'_EDITION_TASK_BYTES = 8_800_000'
    normalized = replace_once(orch_after, cap_after, cap_before)
    mark, end = b'_EDITION_INSPECTION_MANAGER =', b'def _current_result_references('
    begin, finish = orch_before.index(mark), orch_before.index(end)
    require(normalized[:begin] == orch_before[:begin] and normalized.endswith(orch_before[finish:]),
            'Orchestration bytes changed outside the selected capacity line and inspection block.')
    old_block = orch_before[begin:finish]
    new_block = normalized[begin:normalized.index(end)]
    _, records = symbol(orch_after, '_EDITION_INSPECTION_RECORDS')
    require([record[0] for record in records.values()] == list(PROOF_ORDER)
            and all(pin['sha256'].encode() in new_block for pin in pins),
            'The candidate does not bind the exact historical order and event bytes.')
    require(len(orch_after) <= MAX_EVIDENCE, 'The candidate provider exceeds direct evidence capacity.')
    unchanged = {
        'old_block_bytes': len(old_block), 'new_block_bytes': len(new_block),
        'unchanged_prefix_sha256': digest(orch_before[:begin]),
        'unchanged_suffix_sha256': digest(orch_before[finish:]),
        'separate_capacity_line': [cap_before.decode(), cap_after.decode()],
        'exact_pinned_diff': draft['patch'], 'r989_r996_events': pins,
    }
    post = {new_policy: policy, task_file: task_after, orch_file: orch_after}

    collab_before = source(collab_file)
    profile_node, profiles = symbol(collab_before, 'OWNER_PROFILES')
    old_profile_sha = digest(compact(profiles))
    files = profiles['current']['files']
    app_before = source(app_file)
    app = json.loads(app_before)
    require(encode(app) == app_before and app['budgets']['output_bytes'] == 2_000_000,
            'Unexpected App pins or raw-result budget.')
    app_files = app['owners']['task']['files']
    for reader_pins in (files, app_files):
        require(all(digest(source(name)) == pin for name, pin in reader_pins.items()), 'A prior reader pin differs.')
        for name in (task_file, orch_file, new_policy):
            reader_pins[name] = digest(post[name])
    old_line = collab_before.splitlines(keepends=True)[profile_node.lineno - 1]
    post[collab_file] = replace_once(collab_before, old_line, f'OWNER_PROFILES = {profiles!r}\n'.encode())
    installed_before = source(install_file)
    _, installed_profile = symbol(installed_before, 'PROFILES_SHA256')
    require(installed_profile == old_profile_sha, 'The prior collaboration profile differs.')
    post[install_file] = replace_once(installed_before, installed_profile.encode(), digest(compact(profiles)).encode())
    post[app_file] = encode(app)
    for name, raw in post.items():
        require(len(raw) <= MAX_EVIDENCE, 'Ordinary evidence limit rejects: ' + name)
        if name.endswith('.py'):
            ast.parse(raw, filename=name)

    runtime = json.loads(source(runtime_file))
    runtime['build_id'] = digest(b'closeout capacity fixture\n' + post[app_file])
    fixture_post = post | {runtime_file: encode(runtime)}
    preimages, postimages, mirror, private = (WORK / name for name in
        ('preimages', 'postimages', 'isolated-r1087', 'sys4ai-app-owner-closeout-fixture'))
    for root in (preimages, postimages, mirror):
        root.mkdir()
    private.mkdir(mode=0o700)

    def mode(name):
        return inventory.get(name, {}).get('mode', 0o644)

    retained = {name: put(preimages, name, source(name), mode(name))
                for name in (*manifest['exact_live_paths'], prior_policy)}
    authored = {name: put(postimages, name, raw, mode(name)) for name, raw in post.items()}
    isolated = {}
    for name in inventory:
        raw = source(name)
        isolated[name] = put(mirror, name, fixture_post.get(name, raw), mode(name))
    isolated[new_policy] = put(mirror, new_policy, policy, mode(new_policy))
    for name in manifest['exact_live_paths']:
        for directory, raw in (('preimages', source(name)), ('postimages', fixture_post[name])):
            destination = f'{ARCHIVE}/{directory}/{name}'
            require(destination not in inventory, 'The archive would overwrite an input: ' + destination)
            isolated[destination] = put(mirror, destination, raw, mode(name))
    require(members(mirror) == set(isolated), 'The staged mirror contains an unaccounted file.')
    private_files = {}
    for name, pin in app_files.items():
        raw = post[name] if name in post else source(name)
        require(digest(raw) == pin, 'Wrong private App mirror pin: ' + name)
        private_files[name] = put(private, name, raw, mode(name))

    report = {
        'schema_version': 1, 'input_revision': 1087, 'task_snapshot': manifest['task'],
        'input_manifest': {'path': (SOURCE / 'manifest.json').relative_to(PROJECT).as_posix(), 'sha256': INPUT_SHA},
        'input_file_count': len(inventory), 'input_file_bytes': sum(row['bytes'] for row in inventory.values()),
        'isolated_root': mirror.relative_to(PROJECT).as_posix(), 'isolated_files': isolated,
        'limits': {'state_bytes': STATE_MAX, 'intent_bytes': INTENT_MAX, 'ordinary_task_bytes': 1000000,
                   'evidence_bytes': MAX_EVIDENCE, 'app_raw_result_bytes': 2000000},
        'bound_budget': {'compatibility': manifest['compatibility'], 'prior_combined_control': compatibility['prior_combined_control'],
                         'prior_observed_overhead_bytes': overhead, 'worst_case_remaining_headroom_bytes': margin},
        'expected_absent': new_policy, 'preimages': retained, 'postimages': authored,
        'preserved_capacity_assets': {name: inventory[name] for name in inventory
                                      if name.startswith('.agents/skills/agent-task/assets/task-capacity-')},
        'retained_admissions': manifest['retained_admissions'], 'verified_lineage': manifest['verified'],
        'collaboration_provider_profiles_sha256': digest(compact(profiles)), 'orchestration_scope': unchanged,
        'app': {'private_root': private.relative_to(PROJECT).as_posix(), 'private_files': private_files,
                'fixture_runtime_manifest': isolated[runtime_file], 'runtime_manifest_requires_live_owner': True},
    }
    put(WORK, 'staged-adoption.json', encode(report))
    print(json.dumps({key: report[key] for key in ('input_revision', 'input_file_count', 'limits', 'postimages')},
                     sort_keys=True))


if __name__ == '__main__':
    main()
