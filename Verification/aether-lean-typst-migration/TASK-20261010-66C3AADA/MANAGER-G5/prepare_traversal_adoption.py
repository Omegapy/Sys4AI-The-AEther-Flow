"""Prepare exact ordinary repair/companion artifacts; never publish live bytes."""
from operate import *
import ast
import copy
import difflib
from pathlib import Path

stage = BASE / 'traversal-owner-adoption-v1'
stage.mkdir(exist_ok=True)
def put(name, data):
    p = stage / name
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('xb') as stream:
        stream.write(data)
    return ref(str(p.relative_to(ROOT)))
def put_json(name, data):
    return put(name, (json.dumps(data, indent=2) + '\n').encode())
core = '.agents/skills/agent-task/scripts/orchestration_state.py'
worker = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE-DELIVERY/round3/shared-owner-proposal-v2')
old_core = ref(core)
new_core = ref(str((worker / 'candidate/orchestration_state.py').relative_to(ROOT)))
assert old_core['sha256'] == '6279ab8838178ec9aa88fd910269abd520f52078fe2d0cd1f3e544782c41c809'
assert new_core['sha256'] == '4558413785f2135e4103a18dc7d140059af53a27928cabf71beeba13a3d7fcc9'
adapter = '.agents/skills/collaborate/scripts/collaboration_task.py'
installer = '.agents/skills/collaborate/scripts/collaboration_install.py'
raw = (ROOT / adapter).read_text()
assert raw.count(old_core['sha256']) == 1
new_adapter = raw.replace(old_core['sha256'], new_core['sha256'])
def assignment(text, name):
    rows = [n for n in ast.parse(text).body if isinstance(n, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == name for t in n.targets)]
    assert len(rows) == 1
    return ast.literal_eval(rows[0].value)
old_profiles = assignment(raw, 'OWNER_PROFILES')
new_profiles = assignment(new_adapter, 'OWNER_PROFILES')
expected = copy.deepcopy(old_profiles)
expected['current']['files'][core] = new_core['sha256']
assert new_profiles == expected
profiles_sha = hashlib.sha256(json.dumps(new_profiles, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
old_installer = (ROOT / installer).read_text()
old_constant = assignment(old_installer, 'PROFILES_SHA256')
assert old_installer.count(old_constant) == 1
new_installer = old_installer.replace(old_constant, profiles_sha)
rows = []
for destination, content in [(adapter, new_adapter), (installer, new_installer)]:
    before = (ROOT / destination).read_bytes()
    candidate = put('candidates/' + Path(destination).name, content.encode())
    preimage = put('preimages/' + Path(destination).name, before)
    delta = ''.join(difflib.unified_diff(before.decode().splitlines(True), content.splitlines(True),
                                      fromfile=destination, tofile=candidate['path']))
    diff = put(Path(destination).stem + '.diff', delta.encode())
    rows.append({'destination': destination, 'preimage': preimage, 'candidate': candidate, 'diff': diff})
record = json.loads((ROOT / 'control_records/collaboration-installation.json').read_text())
for path, digest in record['package_inventory'].items():
    assert ref(path)['sha256'] == digest
inventory = dict(record['package_inventory'])
for row in rows:
    inventory[row['destination']] = row['candidate']['sha256']
put_json('companion-preparation.json', {'status': 'prepared_pending_final_tests_and_review',
    'core_preimage': old_core, 'core_candidate': new_core, 'companions': rows,
    'installation_preimage': ref('control_records/collaboration-installation.json'),
    'previous_inventory': record['package_inventory'], 'package_inventory': inventory,
    'source_profile_change': 'Only current.orchestration_state digest; every other current/depot profile member and version preserved.',
    'installer_change': 'Only canonical OWNER_PROFILES digest literal; function bodies unchanged.',
    'limits': 'No live writes, test acceptance or native admission performed by this preparation.'})
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
import ontology_guard_setup
preview = ontology_guard_setup.preview_repair(ROOT, operation_id='ONTGUARD-AETHER-TASK-TRAVERSAL-G5',
    changes=[{'path': core, 'expected_sha256': old_core['sha256'], 'sha256': new_core['sha256'],
              'content': (ROOT / new_core['path']).read_text()}])
pr = put_json('helper-only-preview.json', preview)
print(json.dumps({'preview': pr, 'preview_sha256': preview['preview_sha256'],
                  'companions': rows, 'prepared': ref(str((stage / 'companion-preparation.json').relative_to(ROOT)))}), flush=True)
