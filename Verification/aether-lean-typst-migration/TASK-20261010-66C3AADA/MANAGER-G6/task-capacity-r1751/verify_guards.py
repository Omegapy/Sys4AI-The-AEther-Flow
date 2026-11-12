"""Exercise actual guard decisions and the app owner in a bounded fixture."""

from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
import json
import shutil
import subprocess
import sys
import tempfile
import time

from guard_bundle import CONFIG, ENGINE, changes
from prepare import APP, HELPER, MANAGER, NEW_STATE, PLAN, POLICY, ROOT, STAGE, TASK, encoded, exact, ref, save, sha
from verify_owners import load, make_larger, put


SELECTOR = 'TASK-20261010-66C3AADA'
ONTOLOGY = '.agents/skills/ontology'
VENV = '.venv-ontology-standards'


def owner_request(root, label):
    exact_request = MANAGER / 'r1750-assignment.reads-attempt1.request.json'
    payload = json.loads(exact_request.read_bytes())
    payload['event']['event_id'] = f'G6-CAPACITY-PROBE-{label}'
    return {'command': 'orchestrate', 'project_root': root, 'tasks_root': root / 'Tasks', 'selector': SELECTOR,
            'expected_revision': 1751, 'raw_payload': payload}


def measure(root, guard, owner, label):
    argument = owner_request(root, label)
    start = time.monotonic()
    facts = guard.schema_check(vars(owner), 'task', 'response_transaction', root, argument)
    schema_seconds = time.monotonic() - start
    before = (root / TASK).read_bytes()
    assert facts['input_valid'] and facts['transition_valid']
    try:
        decision = guard.begin_action(root, 'task', 'response_transaction', argument, ['Tasks'], _observed=facts)
        guard.require_adapter(decision, owner.__file__)
        assert decision.selected and decision.backend['complete'] is True and decision.backend['status'] == 'conformant'
        assert decision.evaluation_budget_seconds == 5 and decision.evaluation_seconds < 5
        observed = {'status': 'conformant', 'seconds': decision.evaluation_seconds,
                    'budget_seconds': decision.evaluation_budget_seconds, 'authority_entries': len(decision.pre),
                    'context_entries': len(decision.context), 'backend': decision.backend['status'],
                    'action_id': decision.action_id, 'actual_facts_sha256': guard.digest(facts),
                    'original_engine_sha256': guard.ENGINE_SOURCE_SHA256}
    except guard.GuardError as error:
        observed = {'status': error.code, 'message': str(error), 'details': error.details}
    assert (root / TASK).read_bytes() == before
    return {**observed, 'case': label, 'canonical_bytes': len(before), 'canonical_sha256': sha(before),
            'schema_seconds': round(schema_seconds, 5), 'owner_dispatches': 0}


def live_measure():
    sys.path.insert(0, str((ROOT / ENGINE).parent))
    import ontology_guards as guard

    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    exact(manifest['task'])
    exact(manifest['plan'])
    owner = load(ROOT / HELPER, 'capacity_live_1751_guard_owner')
    observation = measure(ROOT, guard, owner, 'CURRENT1751')
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    outcome = save('live-full-guard-decision.json', encoded(observation))
    print(json.dumps({'evidence': outcome, 'observation': observation}), flush=True)
    assert observation['status'] == 'conformant'


def mirror_snapshot(root, snapshot):
    total = 0
    for name, value in snapshot.items():
        source = ROOT / name
        target = root / name
        if isinstance(value, str):
            raw = source.read_bytes()
            assert sha(raw) == value, name
            put(root, name, raw)
            total += len(raw)
        elif isinstance(value, dict):
            assert value['kind'] == 'task-work-directory'
            target.mkdir(parents=True, exist_ok=True)
            for child, kind in value.get('members', []):
                if kind == 'directory':
                    (target / child).mkdir(exist_ok=True)
                else:
                    (target / child).touch(exist_ok=True)
        elif source.is_dir():
            target.mkdir(parents=True, exist_ok=True)
    return total


def copy_fixture(root, manifest, bundle):
    sys.path.insert(0, str((ROOT / ENGINE).parent))
    import ontology_guards as guard

    policy = guard.profile(ROOT)
    contract, adapters, context = guard._context(ROOT, policy, {})
    target = guard._snapshot(ROOT, ['Tasks'], task_store=True)
    copied = mirror_snapshot(root, {**context, **target})
    assert len(context) <= guard.MAX_FILES and copied <= guard.MAX_BYTES
    config = json.loads((ROOT / 'ontology.yaml').read_bytes())
    explicit = {item['path'] for family in adapters['families'].values() for item in family}
    bootstrap = json.loads(exact(policy['bootstrap']))
    explicit.update(bootstrap[key]['path'] for key in ('repair', 'engine', 'setup'))
    explicit.update(config['source_allowlist'])
    explicit.update({'project.json', contract['shapes']['path'], config['context']['path'],
                     f'{ONTOLOGY}/requirements-standards.txt', bundle['guard_verification_input']['path']})
    app = json.loads((ROOT / APP).read_bytes())['owners']['task']
    explicit.update(app['files'])
    explicit.add(APP)
    for name in explicit:
        origin = ROOT / name
        if origin.is_file() and not origin.is_symlink():
            put(root, name, origin.read_bytes())
    for name in (f'{ONTOLOGY}/scripts', f'{ONTOLOGY}/profiles', 'ONTOLOGY', 'reference-assets/ONTOLOGY-depo', VENV):
        shutil.copytree(ROOT / name, root / name, dirs_exist_ok=True, symlinks=True,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store'))
    selected = json.loads((ROOT / POLICY).read_bytes())['exceptions'][0]
    predecessor = selected['successor']['predecessor']
    put(root, predecessor['path'], exact(predecessor))
    assert (root / TASK).read_bytes() == exact(manifest['retained_task'])
    assert (root / CONFIG).read_bytes() == (ROOT / CONFIG).read_bytes()
    return {'authority_entries': len(target), 'context_entries': len(context), 'snapshot_bytes_copied': copied,
            'guard_inventory_file_limit': guard.MAX_FILES, 'guard_inventory_byte_limit': guard.MAX_BYTES}


def install_fixture_edition(root, preview):
    for row in preview['payload']['changes']:
        path = root / row['path']
        expected = sha(path.read_bytes()) if path.exists() else None
        assert expected == row['expected_sha256'], row['path']
        raw = row['content'].encode()
        assert sha(raw) == row['sha256']
        put(root, row['path'], raw)


def fixture_worker(root):
    assert root.is_relative_to(STAGE) and root.name.startswith('guard-fixture-')
    bundle = json.loads((STAGE / 'guard-bundle.json').read_bytes())
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    sys.path.insert(0, str(root / ONTOLOGY / 'scripts'))
    import ontology_guards as guard
    from ontology_guard_setup import preview_repair
    from project_app_work import owner_read

    assert Path(guard.__file__) == root / ENGINE
    assert guard.ENGINE_SOURCE_SHA256 == ref(ENGINE)['sha256']
    policy_row = next(row for row in bundle['companions'] if row['target'] == POLICY)
    previews = {}
    for name in ('bridge', 'final'):
        edition = bundle['editions'][name]
        start = time.monotonic()
        preview = preview_repair(root, operation_id=edition['operation_id'], changes=changes(edition))
        previews[name] = {'preview_sha256': preview['preview_sha256'], 'seconds': round(time.monotonic() - start, 5),
                          'file_count': len(preview['payload']['changes'])}
        install_fixture_edition(root, preview)
        if name == 'bridge':
            assert (root / POLICY).read_bytes() == exact(policy_row['preimage'])
            put(root, POLICY, exact(policy_row['candidate']))
    for row in bundle['companions']:
        if row['target'] == POLICY:
            continue
        origin = root / row['target']
        if not origin.exists():
            put(root, row['target'], exact(row['preimage']))
        assert origin.read_bytes() == exact(row['preimage'])
        put(root, row['target'], exact(row['candidate']))
    assert sha((root / HELPER).read_bytes()) == manifest['final_helper']
    owner = load(root / HELPER, 'capacity_fixture_guard_owner')
    reader = SimpleNamespace(root=root, package_root=root / ONTOLOGY, project_id='sys4ai-the-aether-flow')
    initial = (root / TASK).read_bytes()
    original = json.loads(initial)
    large, _ = make_larger(owner, original, (root / TASK).parent, NEW_STATE)
    assert sha(large) == '77eb59dcb81e2e3fb2756d3ed24111ee49ed43fbe39807ea5a730e977168a35d'
    results = []
    for label, raw in [('FIXTURECURRENT1751', initial), ('FIXTURE14000000', large)]:
        (root / TASK).write_bytes(raw)
        guard_result = measure(root, guard, owner, label)
        start = time.monotonic()
        try:
            app = owner_read(reader, 'task', 'continue', SELECTOR)
            continuation = app['continuation']
            assert continuation['canonical_bytes'] == len(raw) and continuation['sha256'] == sha(raw)
            assert continuation['task_id'] == SELECTOR and continuation['revision'] == 1751
            assert 'orchestration' not in continuation
            app_result = {'status': 'current', 'canonical_bytes': len(raw), 'sha256': sha(raw),
                          'seconds': round(time.monotonic() - start, 5)}
        except Exception as error:
            app_result = {'status': getattr(error, 'code', type(error).__name__), 'message': str(error)}
        assert (root / TASK).read_bytes() == raw
        results.append({'guard': guard_result, 'actual_app_continue': app_result})
    (root / TASK).write_bytes(initial)
    print(json.dumps({'fixture_previews': previews, 'results': results}), flush=True)


def fixture_measure():
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    bundle = json.loads((STAGE / 'guard-bundle.json').read_bytes())
    exact(manifest['task'])
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='guard-fixture-') as temporary:
        root = Path(temporary).resolve()
        inventory = copy_fixture(root, manifest, bundle)
        command = [sys.executable, '-B', '-u', str(Path(__file__).resolve()), 'fixture-worker', str(root)]
        executed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=60, check=False)
        details = json.loads(executed.stdout) if executed.returncode == 0 else None
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    assert not root.exists()
    evidence = save('staged-guard-and-app-decisions.json', encoded({
        'at': datetime.now(timezone.utc).isoformat(), 'manifest': ref(STAGE / 'guard-bundle.json'),
        'fixture_inventory': inventory, 'actual_fixture_worker_exit': executed.returncode,
        'actual_fixture_worker_stderr': executed.stderr, 'observations': details,
        'installed_changes': 0, 'owner_dispatches': 0, 'fixture_removed': True,
    }))
    print(json.dumps({'evidence': evidence, 'results': details, 'stderr': executed.stderr[-1400:]}), flush=True)
    assert executed.returncode == 0
    assert all(item['guard']['status'] == 'conformant' and item['actual_app_continue']['status'] == 'current'
               for item in details['results'])


if __name__ == '__main__':
    command = sys.argv[1]
    if command == 'live':
        live_measure()
    elif command == 'fixture':
        fixture_measure()
    elif command == 'fixture-worker':
        fixture_worker(Path(sys.argv[2]))
    else:
        raise ValueError(command)
