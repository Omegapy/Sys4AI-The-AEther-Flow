"""Stage the ordinary exact guard bridge and final repair for the capacity owner."""

from copy import deepcopy
from pathlib import Path
import difflib
import json
import sys
import time

from prepare import HELPER, PLAN, POLICY, ROOT, STAGE, TASK, encoded, exact, ref, save, sha


CONFIG = 'ontology-advanced.yaml'
ENGINE = '.agents/skills/ontology/scripts/ontology_guards.py'
GUARD_SETUP = '.agents/skills/ontology/scripts/ontology_guard_setup.py'
CONTROL = 'control_records/ontology/guard-bootstrap'


def inputs():
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    tests = ref(STAGE / 'owner-tests.json')
    checked = json.loads(exact(tests))
    assert checked['status'] == 'passed_isolated_existing_and_current_capacity_consumers'
    assert checked['manifest'] == ref(STAGE / 'candidate-manifest.json')
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    for row in manifest['changes']:
        assert exact(row['preimage']) == (ROOT / row['target']).read_bytes()
        exact(row['candidate'])
    for binding in manifest['installed_preimages']:
        exact(binding)
    return manifest, tests


def config_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def render_diff(path, previous, candidate):
    return ''.join(difflib.unified_diff((previous or b'').decode().splitlines(True),
                                        candidate.decode().splitlines(True),
                                        fromfile=('a/' + path) if previous is not None else '/dev/null',
                                        tofile='b/' + path))


def prepare():
    manifest, tests = inputs()
    before_config = (ROOT / CONFIG).read_bytes()
    config = json.loads(before_config)
    selected = config['profiles']['guards']
    assert selected['enabled'] is True
    guard_adapters = json.loads(exact(selected['adapters']))
    guard_bootstrap = json.loads(exact(selected['bootstrap']))
    assert guard_bootstrap['engine'] == ref(ENGINE) and guard_bootstrap['setup'] == ref(GUARD_SETUP)
    assert guard_bootstrap['contract'] == selected['contract']
    old_helper = (ROOT / HELPER).read_bytes()
    guard_editions = {}
    verification = save('guard-verification-input.json', encoded({
        'status': 'verified_staged_owner_and_companion_inputs',
        'owner_tests': tests, 'numeric_and_ancestry_manifest': ref(STAGE / 'candidate-manifest.json'),
        'unchanged_guard_engine': ref(ENGINE), 'unchanged_guard_setup': ref(GUARD_SETUP),
        'scope': 'Bounded owner fixture tests and exact pinned source selection for the ordinary guard repair. Full staged guard and application validation are separate actual receipts.',
    }))
    previous_helper = old_helper
    previous_config = before_config
    for edition in ('bridge', 'final'):
        operation = f'ONTGUARD-AETHER-CAPACITY-R1751-{edition.upper()}-G6'
        changes = []

        def change(path, body, previous):
            staged = save(f'guard-editions/{edition}/{path}', body)
            old = save(f'guard-preimages/{edition}/{path}', previous) if previous is not None else None
            changes.append({'path': path, 'expected_sha256': sha(previous) if previous is not None else None,
                            'sha256': staged['sha256'], 'candidate': staged, 'preimage': old})
            return {'path': path, 'sha256': staged['sha256']}

        owner = next(row for row in manifest['changes'] if row['target'] == HELPER and row['edition'] == edition)
        next_helper = exact(owner['candidate'])
        change(HELPER, next_helper, previous_helper)
        adapters = deepcopy(guard_adapters)
        bound = [row for family in adapters['families'].values() for row in family if row['path'] == HELPER]
        assert len(bound) == 1 and bound[0]['sha256'] == sha(old_helper)
        bound[0]['sha256'] = sha(next_helper)
        adapters_ref = change(f'{CONTROL}/{operation}-adapters.json', config_bytes(adapters), None)
        bootstrap = deepcopy(guard_bootstrap)
        bootstrap.update(operation_id=operation, adapters=adapters_ref, verification=verification)
        bootstrap_ref = change(f'{CONTROL}/{operation}-bootstrap.json', config_bytes(bootstrap), None)
        next_config = deepcopy(config)
        next_config['profiles']['guards'].update(adapters=adapters_ref, bootstrap=bootstrap_ref)
        next_config_bytes = config_bytes(next_config)
        change(CONFIG, next_config_bytes, previous_config)
        assert all(not (ROOT / row['path']).exists() for row in changes if row['expected_sha256'] is None)
        patch = ''.join(render_diff(row['path'], exact(row['preimage']) if row['preimage'] else None,
                                    exact(row['candidate'])) for row in changes)
        guard_editions[edition] = {'operation_id': operation, 'changes': changes,
                                   'patch': save(f'guard-editions/{edition}.diff', patch.encode())}
        previous_helper = next_helper
        previous_config = next_config_bytes

    companions = [row for row in manifest['changes'] if row['target'] != HELPER]
    patch = ''.join(render_diff(row['target'], exact(row['preimage']), exact(row['candidate'])) for row in companions)
    companion_patch = save('companions.diff', patch.encode())
    result = save('guard-bundle.json', encoded({
        'status': 'exact_ordinary_guard_and_companion_editions_staged', 'manifest': ref(STAGE / 'candidate-manifest.json'),
        'task_boundary': manifest['task'], 'plan_boundary': manifest['plan'], 'guard_verification_input': verification,
        'editions': guard_editions, 'companions': companions, 'companions_patch': companion_patch,
        'first_live_bridge_preview_pending': True, 'installation_boundary': 'A stopped compatible native boundary and separate exact reviews precede any installation.',
        'order': manifest['order'],
    }))
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    print(json.dumps(result), flush=True)


def changes(edition):
    return [{key: row[key] for key in ('path', 'expected_sha256', 'sha256')} |
            {'content': exact(row['candidate']).decode()} for row in edition['changes']]


def live_preview():
    manifest, _ = inputs()
    bundle = json.loads((STAGE / 'guard-bundle.json').read_bytes())
    edition = bundle['editions']['bridge']
    sys.path.insert(0, str((ROOT / ENGINE).parent))
    from ontology_guard_setup import preview_repair

    start = time.monotonic()
    preview = preview_repair(ROOT, operation_id=edition['operation_id'], changes=changes(edition))
    assert preview['old_config_sha256'] == ref(CONFIG)['sha256']
    inputs()
    observed = save('live-bridge-preview.json', encoded(preview))
    receipt = save('live-bridge-preview-result.json', encoded({
        'status': 'ordinary_live_bridge_preview_conformant', 'actual_preview': observed,
        'actual_preview_sha256': preview['preview_sha256'], 'task': manifest['task'], 'plan': manifest['plan'],
        'seconds': round(time.monotonic() - start, 5), 'applied': False,
    }))
    print(json.dumps(receipt), flush=True)


if __name__ == '__main__':
    action = sys.argv[1]
    if action == 'prepare':
        prepare()
    elif action == 'live-preview':
        live_preview()
    else:
        raise ValueError(action)
