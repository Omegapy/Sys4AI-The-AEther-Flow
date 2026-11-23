"""Read back the unchanged inputs and exact selected static provider closure."""

import ast
import json

from stage_package import (
    APP_PINS, COLLAB_INSTALL, COLLAB_TASK, FORMER, ORCH, SELECTED, TASK, WORK,
    compact, digest, encode, members, put, read, require, symbol,
)


def assignment(root, path, name):
    return symbol((root / path).read_bytes(), name)[1]


def expression(root, path, name):
    return next(ast.dump(node.value) for node in ast.parse((root / path).read_bytes()).body
                if isinstance(node, ast.Assign)
                and any(getattr(target, 'id', None) == name for target in node.targets))


def main():
    stage = json.loads(read(WORK, 'staged-adoption.json', {
        'sha256': '41fe99917e2f0184c4390ab2ee9473c14c9c066664922abdc86ce17949336cae'}))
    full = json.loads(read(WORK, 'owner-fixture-manifest.json', {
        'sha256': '606da333b07bb767a6e5709ff479d6f7663c8a3870cb0ca33fe026d19bca6ab5'}))
    checks = json.loads(read(WORK, 'owner-run-2.json', {
        'sha256': 'bb77f542142c352b9f2f7886b7e8d933d0efc60725e5b29e5c902f013913d4f2'}))
    original = WORK / 'isolated-r728'
    exercised = WORK / 'isolated-owner-r728'
    require(members(original) == set(stage['isolated_files']), 'The first fixture membership changed')
    for path, attrs in stage['isolated_files'].items():
        read(original, path, attrs)
    recovered = checks['combined_recovery']['combined']['published_state']
    for path, attrs in full['files'].items():
        read(exercised, path, recovered if path == recovered['path'] else attrs)
    preimages, postimages = WORK / 'preimages', WORK / 'postimages'
    for root, inventory in ((preimages, stage['preimages']), (postimages, stage['postimages'])):
        for path, attrs in inventory.items():
            read(root, path, attrs)

    before_app = json.loads((preimages / APP_PINS).read_bytes())
    after_app = json.loads((postimages / APP_PINS).read_bytes())
    other_owners = [name for name in before_app['owners'] if name != 'task']
    require(all(before_app['owners'][name] == after_app['owners'][name] for name in other_owners)
            and before_app['budgets'] == after_app['budgets'], 'Unrelated App owner or budget changed')
    before_policy = json.loads((preimages / FORMER).read_bytes())
    before_policy['exceptions'][0].update(state_max_bytes=6750000, intent_max_bytes=7100000)
    require(before_policy == json.loads((postimages / SELECTED).read_bytes()), 'Selected capacity ancestry changed')
    before_profiles = assignment(preimages, COLLAB_TASK, 'OWNER_PROFILES')
    after_profiles = assignment(postimages, COLLAB_TASK, 'OWNER_PROFILES')
    require(before_profiles['depot-v1'] == after_profiles['depot-v1']
            and after_profiles['current']['versions'] == before_profiles['current']['versions']
            and assignment(postimages, COLLAB_INSTALL, 'PROFILES_SHA256') == digest(compact(after_profiles)),
            'Collaboration provider scope or fingerprint differs')
    for profile in (after_profiles['current']['files'], after_app['owners']['task']['files']):
        for path, pin in profile.items():
            read(exercised, path, {'sha256': pin})

    bounds = {
        TASK: ('MAX_PAYLOAD_BYTES', 'MAX_JSON_BYTES', 'MAX_RESPONSE_BYTES', 'TASK_ENCODING_CUTOVER_BYTES',
               'CAPACITY_POLICY_SHA256', 'MIGRATION_CAPACITY_POLICY_SHA256'),
        ORCH: ('_EDITION_METADATA_BYTES', '_EDITION_JOB_BYTES', '_EDITION_JOB_SECONDS', '_EDITION_WINDOW',
               '_EDITION_WINDOW_BYTES', '_EDITION_NODE_ITEMS', '_EDITION_NODE_READS'),
    }
    for path, names in bounds.items():
        for name in names:
            require(expression(preimages, path, name) == expression(postimages, path, name),
                    f'Unchanged bound differs: {name}')
    task_folder = recovered['path'].rsplit('/', 1)[0]
    directory = WORK.parent.parent.relative_to(WORK.parents[4]).as_posix()
    allowed = (f'{task_folder}/responses/', f'{task_folder}/artifacts/orchestration/', 'Tasks/.tmp/',
               '_fixture_evidence/', f'{directory}/work/edition-family-capacity-check/')
    generated = members(exercised) - set(full['files'])
    require(all(path.startswith(allowed) or path in {'Tasks/INDEX.md', f'{task_folder}/TASK.md'}
                for path in generated), 'Isolated owner wrote an unregistered namespace')
    report = {'scope': 'Staged and exercised fixture files only',
              'original_fixture_exact_leaves': len(stage['isolated_files']),
              'exercised_initial_leaves_checked': len(full['files']),
              'expected_changed_initial_leaf': recovered,
              'new_leaves_in_authorized_fixture_namespaces': len(generated),
              'older_capacity_assets_preserved': stage['preserved_capacity_assets'],
              'capacity_ancestry_and_identity_equal': True,
              'collaboration_provider_and_inventory_fingerprint_match': True,
              'unrelated_app_owners_equal': other_owners,
              'app_budgets_equal': True,
              'ordinary_and_edition_bounds_equal': bounds,
              'live_app_manifest': 'Independent checked App build and runtime publication required.'}
    info = put(WORK, 'preservation-readback.json', encode(report))
    print(json.dumps(info, sort_keys=True))


if __name__ == '__main__':
    main()

