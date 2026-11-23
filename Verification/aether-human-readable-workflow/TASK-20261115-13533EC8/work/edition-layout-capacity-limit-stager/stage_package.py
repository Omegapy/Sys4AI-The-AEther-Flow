"""Stage the exact bound numeric successor from the preserved r1228 fixture."""
import ast
from copy import deepcopy
import json
import os
import re
import stat
from hashlib import sha256
from pathlib import Path

WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
EVIDENCE = WORK.parents[1].relative_to(PROJECT).as_posix()
SOURCE = WORK.parents[1] / 'manager/g2-family-layout-capacity-inputs-r1228'
PRIOR = WORK.parent / 'edition-layout-capacity-stager'
DRAFT = WORK.parents[1] / 'director/capacity-layout-matcher-draft-r1386'
INPUT_SHA = 'e9dd2601d4521a6eaf01a34101a4001a5e044c0bd635c63c27191398ac9834ad'
PRIOR_SHA = 'f5f95cbeb3be2656ee3f7eeb8bae090249d31978068b44746c96e9d243729bac'
BUDGET = WORK.parents[1] / 'manager/g2-family-layout-limit-budget-r1386.json'
BUDGET_SHA = 'e923e5ceeaf698045acf4c627dae7e88b24d1e149049ede9a6f6033944819d5c'
DESCRIPTOR_SHA = '7dede5a0bea143a4089439d1a227c58dca431c1a32981800fefc590a51f711d2'
STATIC_SHA = 'df4dc4f158e4a2220d208103b03b1293d857a70b442cbe281f7c2905e8947911'
CONTROLS_SHA = '04a168f5a4ade07449c2ff32ce7bab2c43b79b5fbc2d9b3fe0966690fbaadfc9'
TECH_SHA = 'ec23ce43562d27594c6d95d30f6f9dc0f3685d95857435030a5d0b21c87b62a1'
STATE_MAX = 11_000_000
INTENT_MAX = 11_350_000
MAX_EVIDENCE = 250_000
ASSIGNMENT = 'edition-layout-capacity-limit-stager'
BASELINE = '12ded8e37767393147fb0c566674c58c35361652500bf87f72200397333d5ea8'
CANONICAL_SHA = 'bae026f2b7cbddf64a7f8c2fd8743deeef305583ce018a62a24d4f53094fd936'
ARCHIVE = f'{EVIDENCE}/director/capacity-layout-cutover'
PROOF_ORDER = ('EDITION-ADMISSION', 'EDITION-CAPACITY-ANALYTICAL-READBACK',
               'EDITION-CAPACITY-FAMILY-READBACK', 'EDITION-CAPACITY-FINAL-READBACK',
               'EDITION-CAPACITY-CLOSEOUT-READBACK')
EVENT_ORDER = ('subtask.define', 'assignment.reserve', 'assignment.receipt', 'assignment.reads',
               'assignment.observe', 'artifact.register', 'result.record', 'subtask.verify')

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


def ref(path):
    raw = path.read_bytes()
    return {'path': path.relative_to(PROJECT).as_posix(), 'sha256': digest(raw)}


def meta(path):
    raw = path.read_bytes()
    return {'sha256': digest(raw), 'bytes': len(raw), 'mode': stat.S_IMODE(path.stat().st_mode)}


def main():
    manifest = json.loads(read(SOURCE, 'manifest.json', {'sha256': INPUT_SHA}))
    prior = json.loads(read(PRIOR, 'staged-adoption.json', {'sha256': PRIOR_SHA}))
    budget = json.loads(read(BUDGET.parent, BUDGET.name, {'sha256': BUDGET_SHA}))
    descriptor = json.loads(read(DRAFT, 'staged-numeric-variant.json', {'sha256': DESCRIPTOR_SHA}))
    manager = WORK.parents[1] / 'manager'
    static = json.loads(read(manager, 'g2-layout-capacity-static-readback.json', {'sha256': STATIC_SHA}))
    controls = json.loads(read(manager, 'g2-layout-capacity-isolated-controls-readback.json', {'sha256': CONTROLS_SHA}))
    technical = json.loads(read(PRIOR, 'technical-proof-bindings.json', {'sha256': TECH_SHA}))
    fixture = SOURCE / 'fixture'
    inventory = manifest['files']
    require(fixture == PROJECT / manifest['fixture'] and len(inventory) == 281, 'Wrong sealed r1228 fixture.')
    actual = members(fixture)
    if actual - inventory.keys():
        raise ValueError('Unadmitted fixture source: ' + min(actual - inventory.keys()))
    if inventory.keys() - actual:
        raise ValueError('Missing fixture operand: ' + min(inventory.keys() - actual))

    def source(name):
        return read(fixture, name, inventory.get(name))

    # Check every named fixture operand before copying, never discover a new operand.
    frozen = {name: source(name) for name in inventory}
    require(prior['input_manifest'] == ref(SOURCE / 'manifest.json')
            and prior['input_revision'] == manifest['revision'] == 1228
            and prior['verified_lineage'] == manifest['verified']
            and prior['retained_admissions'] == manifest['retained_admissions'], 'Prior fixture binding differs.')
    require(descriptor['budget'] == ref(BUDGET)
            and descriptor['limits'] == budget['minimum_rounded_candidate'] == {'state': STATE_MAX, 'intent': INTENT_MAX}
            and budget['ordinary_bounds'] == {'app_raw_result': 2000000, 'evidence': 250000,
                                              'read_collection': 500, 'state_and_payload': 1000000}
            and budget['independent_intent_margin'] == INTENT_MAX - STATE_MAX == 350000
            and budget['projected_with_bounded_retry'] <= STATE_MAX, 'Selected measured budget differs.')
    require(controls['staged_adoption'] == ref(PRIOR / 'staged-adoption.json')
            and controls['fixture'] == ref(SOURCE / 'manifest.json')
            and controls['controls_count'] == 60 and controls['recovery']['recovery_retry'] == 'already_reconciled'
            and controls['recovery']['intent_overhead'] == budget['measured_combined_overhead'] == 341684,
            'Retained measured combined control differs.')
    task_name = manifest['task']['path']
    canonical = read(PROJECT, task_name, {'sha256': CANONICAL_SHA, 'bytes': 8766476})
    live = json.loads(canonical)
    assignment = live['orchestration']['assignments'][ASSIGNMENT]
    require(live['revision'] == 1391 and live['status'] == 'open'
            and live['orchestration']['execution_id'] == manifest['execution']
            and live['orchestration']['writer'] == manifest['manager']
            and assignment['generation'] == 2 and assignment['state'] == 'active'
            and assignment['baseline'] == BASELINE and assignment['round'] == 1
            and assignment['native_id'] == '/root/human_readable_manager_g2/edition_layout_capacity_limit_stager'
            and assignment['fit']['writes'] == [WORK.relative_to(PROJECT).as_posix()], 'Live lease changed.')
    for selected in assignment['context']:
        read(PROJECT, selected['path'], {'sha256': selected['sha256']})
    release = {'schema_version': 1, 'task': task_name, 'task_sha256': digest(canonical),
               'task_bytes': len(canonical), 'revision': live['revision'], 'execution': manifest['execution'],
               'generation': 2, 'assignment': ASSIGNMENT, 'baseline': BASELINE, 'round': 1,
               'state': assignment['state'], 'native_id': assignment['native_id'],
               'native_receipt': assignment['native_receipt'], 'role_reads': assignment['role_reads'],
               'fit': assignment['fit'], 'bound_inputs': assignment['context']}
    put(WORK, 'release-r1391.json', encode(release))

    task = json.loads(frozen[task_name])
    events = {event['revision']: event for event in task['orchestration']['events']}
    for sid, lineage in manifest['verified'].items():
        result = task['orchestration']['results'][lineage['result_id']]
        verification = task['orchestration']['subtasks'][sid]['verified'][-1]
        for kind, body in (('result.record', result), ('subtask.verify', verification)):
            pin = lineage['proof_events'][kind]
            event = events[pin['revision']]
            envelope = {k: v for k, v in event.items() if k not in ('revision', 'sha256')}
            require(event['kind'] == kind and event['data'] == body
                    and digest(compact(body)) == pin['body_sha256']
                    and event['sha256'] == digest(compact(envelope)) == pin['sha256'],
                    'Original exact proof lineage differs: ' + sid + ' ' + kind)
    pins = prior['orchestration_scope']['r1152_r1159_events']
    require(technical['history_pins'] == {sid: manifest['verified'][sid]['proof_events'] for sid in PROOF_ORDER}
            and technical['r1152_r1159_event_pins'] == pins
            and [pin['kind'] for pin in pins] == list(EVENT_ORDER)
            and [pin['revision'] for pin in pins] == list(range(1152, 1160)), 'Exact proof bindings differ.')
    for pin in pins:
        event = events[pin['revision']]
        require(event['kind'] == pin['kind'] and event['sha256'] == pin['sha256'], 'Closeout event pin differs.')

    order = manifest['exact_live_paths']
    task_file, orch_file, collab_file, install_file, app_file, runtime_file = order
    new_policy = manifest['expected_absent_policy']
    require(new_policy == prior['expected_absent'] and new_policy not in inventory,
            'Expected absent layout selector differs.')
    previous = {name: read(PRIOR / 'postimages', name, row) for name, row in prior['postimages'].items()}
    require(list(static['selected_targets'][i]['live_path'] for i in range(6)) == [*order[:-1], new_policy],
            'Prior selected order differs.')
    for row in static['selected_targets']:
        name = row['live_path']
        require(row['staged']['sha256'] == digest(previous[name])
                and row['target_mode'] == prior['postimages'][name]['mode'], 'Prior staged target differs: ' + name)
    for name, row in prior['preimages'].items():
        require(read(PRIOR / 'preimages', name, row) == frozen[name], 'Prior preimage differs: ' + name)
    retained_before = {p.relative_to(PROJECT).as_posix(): meta(p) for p in
                       [PRIOR / 'staged-adoption.json', PRIOR / 'technical-proof-bindings.json',
                        *[PRIOR / name for name in ('stage_package.py', 'owner_fixture.py', 'fixture_tools.py',
                                                   'run_confined_owner.py', 'finalize_stage.py')],
                        *[PRIOR / 'preimages' / name for name in prior['preimages']],
                        *[PRIOR / 'postimages' / name for name in prior['postimages']]]}
    put(WORK, 'retained-stage-before.json', encode(retained_before))

    policy = replace_once(previous[new_policy], b'"state_max_bytes": 10150000', b'"state_max_bytes": 11000000')
    policy = replace_once(policy, b'"intent_max_bytes": 10500000', b'"intent_max_bytes": 11350000')
    expected_policy = json.loads(previous[new_policy])
    expected_policy['exceptions'][0].update(state_max_bytes=STATE_MAX, intent_max_bytes=INTENT_MAX)
    require(json.loads(policy) == expected_policy, 'Policy changed beyond the two limits.')
    task_after = replace_once(previous[task_file], digest(previous[new_policy]).encode(), digest(policy).encode())
    orch_after = read(PROJECT, descriptor['candidate']['path'], {'sha256': descriptor['candidate']['sha256']})
    patch = read(PROJECT, descriptor['patch']['path'], {'sha256': descriptor['patch']['sha256']})
    require(orch_after == replace_once(previous[orch_file], b'_EDITION_TASK_BYTES = 10_150_000',
                                      b'_EDITION_TASK_BYTES = 11_000_000'), 'Director draft is not numeric-only.')
    require(apply_exact_diff(frozen[orch_file], patch, orch_file) == orch_after,
            'Director patch and candidate postimage differ.')
    _, records = symbol(orch_after, '_EDITION_INSPECTION_RECORDS')
    require([value[0] for value in records.values()] == list(PROOF_ORDER), 'Original proof sequence changed.')
    post = {new_policy: policy, task_file: task_after, orch_file: orch_after}
    profile_node, profiles = symbol(previous[collab_file], 'OWNER_PROFILES')
    old_profile_sha = digest(compact(profiles))
    app = json.loads(previous[app_file])
    require(encode(app) == previous[app_file] and app['budgets']['output_bytes'] == 2000000,
            'Prior App metadata differs.')
    for reader_pins in (profiles['current']['files'], app['owners']['task']['files']):
        require(all(digest(previous[name] if name in previous else frozen[name]) == pin
                    for name, pin in reader_pins.items()), 'A prior coupled reader pin differs.')
        for name in (task_file, orch_file, new_policy):
            reader_pins[name] = digest(post[name])
    old_line = previous[collab_file].splitlines(keepends=True)[profile_node.lineno - 1]
    post[collab_file] = replace_once(previous[collab_file], old_line, f'OWNER_PROFILES = {profiles!r}\n'.encode())
    _, installed_profile = symbol(previous[install_file], 'PROFILES_SHA256')
    require(installed_profile == old_profile_sha, 'Prior installer profile differs.')
    post[install_file] = replace_once(previous[install_file], installed_profile.encode(), digest(compact(profiles)).encode())
    post[app_file] = encode(app)
    for name, raw in post.items():
        require(len(raw) <= MAX_EVIDENCE, 'Direct Task evidence exceeds unchanged bound: ' + name)
        if name.endswith('.py'):
            ast.parse(raw, filename=name)
    runtime = json.loads(frozen[runtime_file])
    runtime['build_id'] = digest(b'layout capacity fixture\n' + post[app_file])
    fixture_post = post | {runtime_file: encode(runtime)}
    preimages, postimages, mirror, private = (WORK / name for name in
        ('preimages', 'postimages', 'isolated-r1228', 'sys4ai-app-owner-layout-fixture'))
    for root in (preimages, postimages, mirror):
        root.mkdir()
    private.mkdir(mode=0o700)
    mode = lambda name: inventory.get(name, {}).get('mode', 0o644)
    retained = {name: put(preimages, name, frozen[name], mode(name)) for name in prior['preimages']}
    authored = {name: put(postimages, name, raw, mode(name)) for name, raw in post.items()}
    isolated = {name: put(mirror, name, fixture_post.get(name, raw), mode(name)) for name, raw in frozen.items()}
    isolated[new_policy] = put(mirror, new_policy, policy)
    for name in order:
        for directory, raw in (('preimages', frozen[name]), ('postimages', fixture_post[name])):
            destination = f'{ARCHIVE}/{directory}/{name}'
            require(destination not in inventory, 'Selected archive overlaps a sealed input: ' + destination)
            isolated[destination] = put(mirror, destination, raw, mode(name))
    require(members(mirror) == set(isolated), 'Unaccounted isolated mirror operand.')
    private_files = {}
    for name, pin in app['owners']['task']['files'].items():
        raw = post[name] if name in post else frozen.get(name)
        require(raw is not None, 'Unadmitted fixture source: ' + name)
        require(digest(raw) == pin, 'Private App mirror pin differs: ' + name)
        private_files[name] = put(private, name, raw, mode(name))
    scope = deepcopy(prior['orchestration_scope'])
    scope.update(separate_capacity_line=['_EDITION_TASK_BYTES = 8_800_000', '_EDITION_TASK_BYTES = 11_000_000'],
                 exact_pinned_diff={**descriptor['patch'], 'bytes': len(patch), 'mode': '0600'},
                 exact_director_postimage={**descriptor['candidate'], 'bytes': len(orch_after), 'mode': '0600'})
    report = {**prior, 'isolated_root': mirror.relative_to(PROJECT).as_posix(), 'isolated_files': isolated,
              'limits': {**prior['limits'], 'state_bytes': STATE_MAX, 'intent_bytes': INTENT_MAX},
              'bound_budget': {'selected': ref(BUDGET), 'numeric_director_descriptor': ref(DRAFT / 'staged-numeric-variant.json'),
                               'prior_verified_stage': ref(PRIOR / 'staged-adoption.json'),
                               'prior_observed_overhead_bytes': budget['measured_combined_overhead'],
                               'worst_case_remaining_headroom_bytes': INTENT_MAX - STATE_MAX - budget['measured_combined_overhead']},
              'preimages': retained, 'postimages': authored, 'orchestration_scope': scope,
              'collaboration_provider_profiles_sha256': digest(compact(profiles)),
              'app': {'private_root': private.relative_to(PROJECT).as_posix(), 'private_files': private_files,
                      'fixture_runtime_manifest': isolated[runtime_file], 'runtime_manifest_requires_live_owner': True}}
    put(WORK, 'staged-adoption.json', encode(report))
    require(retained_before == {name: meta(PROJECT / name) for name in retained_before}, 'Earlier stage changed.')
    require((PROJECT / task_name).read_bytes() == canonical, 'Live canonical Task changed during staging.')
    print(json.dumps({key: report[key] for key in ('input_revision', 'input_file_count', 'limits', 'postimages')}, sort_keys=True))


if __name__ == '__main__':
    main()
