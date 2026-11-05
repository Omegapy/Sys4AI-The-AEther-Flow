"""Prepare exact normal guard and separately owned compatibility changes only."""
from pathlib import Path
import ast
import copy
import difflib
import hashlib
import json

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
BASE = STAGE.parent
TASK_SOURCE = '.agents/skills/agent-task/scripts/task_state.py'
NEW_TASK_SHA = '68fda1b3ce16b0154d5254954de52df7bc2440176531f095fb9f9c6e313c6e57'
OLD_TASK_SHA = '2919cdce07167ce98018d1a03de48dad293a7c409cf21f3f470ac99cf95cc246'
OP = 'ONTGUARD-AETHER-TASK-ENCODING-R1381-G5'

def sha(raw): return hashlib.sha256(raw).hexdigest()
def encoded(value): return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
def ref(path): return {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha(path.read_bytes())}
def save(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream: stream.write(raw)
    return ref(path)
def save_json(name, value): return save(STAGE / name, encoded(value))

original = json.loads((STAGE / 'manifest.json').read_bytes())
for key in ('source', 'candidate', 'task', 'plan'):
    row = original[key]
    assert sha((ROOT / row['path']).read_bytes()) == row['sha256'], key
assert ref(STAGE / 'pure-helper-result.json')['sha256'] == '88a91f7f5c58c1a367710aba3d59ba58bbe15e26c933df4d072e65575bd0564d'
assert ref(STAGE / 'historical-fixture-correction-result.json')['sha256'] == 'c621317aa6762e751726dd1508d89d09c206058ac8ca305087a6d76b0349a1a2'
changes = []
def change(target, raw, phase):
    path = ROOT / target
    old = path.read_bytes() if path.exists() else None
    before = save(STAGE / 'preimages' / target, old) if old is not None else None
    candidate = save(STAGE / 'bundle' / target, raw)
    if target.endswith('.py'): ast.parse(raw)
    diff = ''.join(difflib.unified_diff((old or b'').decode().splitlines(True), raw.decode().splitlines(True),
                                      fromfile='installed/' + target, tofile='candidate/' + target))
    diffref = save(STAGE / 'diffs' / (str(len(changes)) + '.diff'), diff.encode())
    row = {'path': target, 'expected_sha256': sha(old) if old is not None else None,
           'sha256': sha(raw), 'candidate': candidate, 'preimage': before, 'diff': diffref, 'phase': phase}
    changes.append(row)
    return {'path': target, 'sha256': sha(raw)}

change(TASK_SOURCE, (STAGE / 'task_state.candidate.py').read_bytes(), 'normal_guard_repair')
task_adapter_path = '.agents/skills/collaborate/scripts/collaboration_task.py'
source = (ROOT / task_adapter_path).read_text()
assert source.count(OLD_TASK_SHA) == 1
next_adapter = source.replace(OLD_TASK_SHA, NEW_TASK_SHA)
change(task_adapter_path, next_adapter.encode(), 'companion_publication')
tree = ast.parse(next_adapter)
profiles = next(ast.literal_eval(node.value) for node in tree.body if isinstance(node, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == 'OWNER_PROFILES' for t in node.targets))
profile_sha = sha(json.dumps(profiles, sort_keys=True, separators=(',', ':')).encode())
install_path = '.agents/skills/collaborate/scripts/collaboration_install.py'
install = (ROOT / install_path).read_text()
old_profiles_sha = 'd9ccd1fae5ea59b647f3a81ad6ef916e4bd24da6d5a82a144425d96b81fdb307'
assert install.count(old_profiles_sha) == 1
change(install_path, install.replace(old_profiles_sha, profile_sha).encode(), 'companion_publication')
app_path = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
app = json.loads((ROOT / app_path).read_bytes())
assert app['owners']['task']['files'][TASK_SOURCE] == OLD_TASK_SHA
new_app = copy.deepcopy(app)
new_app['owners']['task']['files'][TASK_SOURCE] = NEW_TASK_SHA
change(app_path, encoded(new_app), 'app_input_publication')

config = json.loads((ROOT / 'ontology-advanced.yaml').read_bytes())
selected = config['profiles']['guards']
for row in (selected['adapters'], selected['bootstrap'], selected['contract']):
    assert ref(ROOT / row['path']) == row
adapters = json.loads((ROOT / selected['adapters']['path']).read_bytes())
new_adapters = copy.deepcopy(adapters)
hits = 0
for entries in new_adapters['families'].values():
    for row in entries:
        if row['path'] == TASK_SOURCE:
            assert row['sha256'] == OLD_TASK_SHA
            row['sha256'] = NEW_TASK_SHA
            hits += 1
assert hits == 1
control = 'control_records/ontology/guard-bootstrap/'
adapters_ref = change(control + OP + '-adapters.json', encoded(new_adapters), 'normal_guard_repair')
verification = save_json('verification.json', {
    'status': 'passed_scoped_encoding_and_capacity_checks',
    'pure_helper': ref(STAGE / 'pure-helper-result.json'),
    'whole_module_retained_passes_and_fixture_failure': ref(STAGE / 'whole-module-result.json'),
    'missing_fixture_case_correction': ref(STAGE / 'historical-fixture-correction-result.json'),
    'actual_terminals': [{'session_id': 70934, 'initial_chunk': 'e6000b', 'final_chunk': '9d11c7', 'exit_code': 0},
                        {'session_id': 17384, 'initial_chunk': '87683f', 'final_chunk': 'b8df42', 'exit_code': 1},
                        {'session_id': None, 'final_chunk': 'f0943d', 'exit_code': 0}],
    'all_11_capacity_cases': 'Six migration plus four older cases retained; only the missing historical case rerun and passed.',
    'scope': 'Exact encoding output/error/format tests and selected capacity semantics; no new whole-guard or native/scientific result.',
    'retained_old_bootstrap': selected['bootstrap'],
    'unchanged_guard_engine_and_rules': True})
bootstrap = json.loads((ROOT / selected['bootstrap']['path']).read_bytes())
new_bootstrap = copy.deepcopy(bootstrap)
new_bootstrap.update(adapters=adapters_ref, operation_id=OP, verification=verification)
bootstrap_ref = change(control + OP + '-bootstrap.json', encoded(new_bootstrap), 'normal_guard_repair')
new_config = copy.deepcopy(config)
new_config['profiles']['guards'].update(adapters=adapters_ref, bootstrap=bootstrap_ref)
change('ontology-advanced.yaml', encoded(new_config), 'normal_guard_repair')

changed_paths = {row['path'] for row in changes}
common_path = BASE / 'inputs-G5-FOUNDATIONS-round3.json'
common = json.loads(common_path.read_bytes())
def references(value):
    result = []
    if type(value) is dict:
        if type(value.get('path')) is str and type(value.get('sha256')) is str:
            result.append({'path': value['path'], 'sha256': value['sha256']})
        for item in value.values(): result.extend(references(item))
    elif type(value) is list:
        for item in value: result.extend(references(item))
    return result
common_refs = references(common)
assert not [row for row in common_refs if row['path'] in changed_paths]
observation_path = BASE / 'corpus-round4-common-reader/common-observation.json'
observation = json.loads(observation_path.read_bytes())
assert ref(observation_path)['sha256'] == '9be783cbf724fc2009cd92d0b8fab30f21982e8a564e797636b23af87e88223a'
declared = {row['path']: row['sha256'] for row in references(observation)}
identity_rows = []
identity_refs = []
for i in range(10):
    path = observation_path.parent / ('identities-' + f'{i:02d}' + '.json')
    binding = ref(path)
    assert declared.get(binding['path']) == binding['sha256']
    identity_refs.append(binding)
    identity_rows.extend(json.loads(path.read_bytes()))
affected = [row for row in identity_rows if row['path'] in changed_paths]
impact = save_json('affected-input-scope.json', {
    'common_packet': ref(common_path), 'recursive_explicit_common_reference_count': len(common_refs),
    'changed_path_matches_in_explicit_common_refs': [], 'common_observation': ref(observation_path),
    'identity_shards': identity_refs, 'identity_count': len(identity_rows), 'affected_observed_rows': affected,
    'scope': 'Reference metadata only; no private candidate, source, export, diagnostic or page body was opened. No whole-runtime byte pass.',
    'provider_impact': 'Current exact Task provider and package/app pins require coherent successor adoption; unchanged producer admission bytes remain historical evidence, never a current lease.',
    'physics_impact': 'Physics source implementation tuples are unchanged. This finite path scan alone is not future current-reader acceptance; each actual consumer retains current provider checks and affected-input checks.',
    'common_reuse': 'No relabeling of the prior G5 invocation. Reuse remains limited to exact covered checks allowed by its contract.'})
bundle = {'status': 'prepared_not_published', 'operation_id': OP, 'changes': changes,
          'task_boundary': {k: original['task'][k] for k in ('path', 'sha256')},
          'plan_boundary': {k: original['plan'][k] for k in ('path', 'sha256')},
          'verification': verification, 'impact': impact, 'preparer': ref(Path(__file__)),
          'order': ['Normal current reviewed guard-repair for Task helper and exact guard dependencies.',
                    'Separately scoped exact atomic companion bytes and supported collaboration installation renewal.',
                    'Exact app owner-compatibility input publication, then genuine coherent pure provider/read checks.',
                    'Only after real completed adoption, one ordinary uncommitted event; no replay of either committed stop.'],
          'preserved': [ref(ROOT / path) for path in ('.agents/skills/agent-task/scripts/orchestration_state.py',
                        '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json',
                        '.agents/skills/ontology/scripts/ontology_guards.py', '.agents/skills/ontology/scripts/ontology_guard_setup.py',
                        'reference-assets/ONTOLOGY-depo/actions/repair-v1.json', 'control_records/collaboration-installation.json')]}
binding = save_json('bundle-manifest.json', bundle)
print(json.dumps({'status': bundle['status'], 'manifest': binding, 'changes': len(changes), 'impact': impact,
                  'common_identity_count': len(identity_rows), 'affected_observed_rows': len(affected)}))
