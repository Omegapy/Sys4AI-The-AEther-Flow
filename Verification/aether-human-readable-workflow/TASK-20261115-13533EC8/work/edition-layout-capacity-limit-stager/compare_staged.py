"""Independently reopen and compare the six exact staged target byte sets."""

import ast
import difflib
import json
import stat
from pathlib import Path
from hashlib import sha256


WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
PRIOR = WORK.parent / 'edition-layout-capacity-stager'


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def meta(path):
    raw = path.read_bytes()
    require(stat.S_ISREG(path.lstat().st_mode), 'Non-regular selected operand: ' + str(path))
    return {'sha256': digest(raw), 'bytes': len(raw), 'mode': stat.S_IMODE(path.stat().st_mode)}


def ref(path):
    return {'path': path.relative_to(PROJECT).as_posix(), 'sha256': digest(path.read_bytes())}


def assignment(raw, name):
    nodes = [node for node in ast.parse(raw).body if isinstance(node, ast.Assign)
             and any(isinstance(target, ast.Name) and target.id == name for target in node.targets)]
    require(len(nodes) == 1, 'Expected one assignment: ' + name)
    return nodes[0], ast.literal_eval(nodes[0].value)


def without_assignment_line(raw, node):
    require(node.lineno == node.end_lineno, 'Unexpected multiline pin assignment.')
    lines = raw.splitlines(keepends=True)
    return b''.join(lines[:node.lineno - 1] + [b'PIN_ASSIGNMENT\n'] + lines[node.lineno:])


def delta(left, right, path=()):
    if isinstance(left, dict) and isinstance(right, dict):
        require(left.keys() == right.keys(), 'Metadata key set changed: ' + repr(path))
        return [change for key in left for change in delta(left[key], right[key], (*path, key))]
    if isinstance(left, list) and isinstance(right, list):
        require(len(left) == len(right), 'Metadata list length changed: ' + repr(path))
        return [change for index, (old, new) in enumerate(zip(left, right, strict=True))
                for change in delta(old, new, (*path, index))]
    return [] if left == right else [{'path': list(path), 'before': left, 'after': right}]


def main():
    stage = json.loads((WORK / 'staged-adoption.json').read_bytes())
    prior = json.loads((PRIOR / 'staged-adoption.json').read_bytes())
    fixture_manifest_path = PROJECT / stage['input_manifest']['path']
    manifest = json.loads(fixture_manifest_path.read_bytes())
    require(ref(fixture_manifest_path) == stage['input_manifest'] == prior['input_manifest'],
            'Sealed source manifest changed.')
    order = [*manifest['exact_live_paths'][:-1], stage['expected_absent']]
    require(set(order) == set(stage['postimages']) == set(prior['postimages']), 'Six-target selection changed.')
    old = {name: (PRIOR / 'postimages' / name).read_bytes() for name in order}
    new = {name: (WORK / 'postimages' / name).read_bytes() for name in order}
    task, orch, collab, install, app, policy = order
    require(new[orch] == old[orch].replace(b'_EDITION_TASK_BYTES = 10_150_000\n',
                                         b'_EDITION_TASK_BYTES = 11_000_000\n', 1)
            and old[orch].count(b'_EDITION_TASK_BYTES = 10_150_000\n') == 1,
            'Non-numeric orchestration delta.')
    policy_delta = delta(json.loads(old[policy]), json.loads(new[policy]))
    require({tuple(row['path']): (row['before'], row['after']) for row in policy_delta} == {
        ('exceptions', 0, 'state_max_bytes'): (10150000, 11000000),
        ('exceptions', 0, 'intent_max_bytes'): (10500000, 11350000)},
        'Policy metadata differs beyond the selected state/intent numbers.')
    require(new[policy] == old[policy].replace(b'10150000', b'11000000', 1).replace(b'10500000', b'11350000', 1),
            'Policy formatting or other bytes changed.')
    _, old_pin = assignment(old[task], 'EDITION_CAPACITY_POLICY_SHA256')
    _, new_pin = assignment(new[task], 'EDITION_CAPACITY_POLICY_SHA256')
    require(old_pin == digest(old[policy]) and new_pin == digest(new[policy])
            and new[task] == old[task].replace(old_pin.encode(), new_pin.encode(), 1),
            'Task provider changed beyond the direct policy digest.')
    old_node, old_profiles = assignment(old[collab], 'OWNER_PROFILES')
    new_node, new_profiles = assignment(new[collab], 'OWNER_PROFILES')
    changed_pins = {task, orch, policy}
    profiles_delta = delta(old_profiles, new_profiles)
    require({tuple(row['path']) for row in profiles_delta}
            == {('current', 'files', name) for name in changed_pins}
            and all(row['after'] == digest(new[row['path'][-1]]) for row in profiles_delta)
            and without_assignment_line(old[collab], old_node) == without_assignment_line(new[collab], new_node),
            'Collaboration provider changed beyond the three direct digests.')
    _, old_profile_pin = assignment(old[install], 'PROFILES_SHA256')
    _, new_profile_pin = assignment(new[install], 'PROFILES_SHA256')
    compact = lambda data: json.dumps(data, sort_keys=True, separators=(',', ':')).encode()
    require(old_profile_pin == digest(compact(old_profiles)) and new_profile_pin == digest(compact(new_profiles))
            and new[install] == old[install].replace(old_profile_pin.encode(), new_profile_pin.encode(), 1),
            'Installer changed beyond the direct provider profile digest.')
    app_delta = delta(json.loads(old[app]), json.loads(new[app]))
    require({tuple(row['path']) for row in app_delta}
            == {('owners', 'task', 'files', name) for name in changed_pins}
            and all(row['after'] == digest(new[row['path'][-1]]) for row in app_delta)
            and json.loads(new[app])['budgets']['output_bytes'] == 2000000,
            'App metadata changed beyond the three direct digests.')
    rows = []
    for name in order:
        old_meta = meta(PRIOR / 'postimages' / name)
        new_meta = meta(WORK / 'postimages' / name)
        require(old_meta == prior['postimages'][name] and new_meta == stage['postimages'][name]
                and old_meta['mode'] == new_meta['mode'] and new_meta['bytes'] <= 250000,
                'Staged file hash, size or mode differs: ' + name)
        retained = stage['preimages'].get(name)
        if retained:
            require(meta(WORK / 'preimages' / name) == retained == prior['preimages'][name]
                    and (WORK / 'preimages' / name).read_bytes() == (PRIOR / 'preimages' / name).read_bytes(),
                    'Retained predecessor differs: ' + name)
        rows.append({'live_path': name, 'prior_staged': {**ref(PRIOR / 'postimages' / name), **old_meta},
                     'staged': {**ref(WORK / 'postimages' / name), **new_meta},
                     'preimage': ref(WORK / 'preimages' / name) if retained else None,
                     'expected': 'present' if retained else 'absent'})
    descriptor_path = PROJECT / stage['bound_budget']['numeric_director_descriptor']['path']
    descriptor = json.loads(descriptor_path.read_bytes())
    director = PROJECT / descriptor['candidate']['path']
    require(ref(director) == descriptor['candidate'] and director.read_bytes() == new[orch]
            and meta(director)['mode'] == stage['postimages'][orch]['mode'], 'Exact Director source metadata differs.')
    before = json.loads((WORK / 'retained-stage-before.json').read_bytes())
    require(before == {name: meta(PROJECT / name) for name in before}, 'Earlier allowed stage bytes or modes changed.')
    budget_path = PROJECT / stage['bound_budget']['selected']['path']
    budget = json.loads(budget_path.read_bytes())
    require(stage['limits'] == {'state_bytes': 11000000, 'intent_bytes': 11350000,
                                'ordinary_task_bytes': 1000000, 'evidence_bytes': 250000,
                                'app_raw_result_bytes': 2000000}
            and budget['ordinary_bounds']['read_collection'] == 500
            and stage['preserved_capacity_assets'] == prior['preserved_capacity_assets'],
            'A protected ordinary or independent budget changed.')
    report = {'schema_version': 1, 'status': 'exact_numeric_and_direct_digest_delta_passed',
              'selected_targets': rows, 'policy_delta': policy_delta, 'collaboration_delta': profiles_delta,
              'app_delta': app_delta, 'limits': stage['limits'], 'read_collection': 500,
              'retained_stage': ref(PRIOR / 'staged-adoption.json'), 'retained_stage_unchanged_files': len(before),
              'selected_budget': ref(budget_path), 'director_descriptor': ref(descriptor_path),
              'director_candidate_metadata': meta(director),
              'orchestration_numeric_diff': ''.join(difflib.unified_diff(
                  old[orch].decode().splitlines(keepends=True), new[orch].decode().splitlines(keepends=True),
                  fromfile='earlier reviewed stage', tofile='selected numeric stage'))}
    output = WORK / 'static-readback.json'
    output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': report['status'], 'readback': ref(output), 'selected_targets': rows}, sort_keys=True))


if __name__ == '__main__':
    main()
