"""Prospective predicate provider/package/app checks only; no live publication authority."""
from pathlib import Path
from types import SimpleNamespace
import hashlib
import json
import sys

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
MIRROR = STAGE / 'provider-fixture'
assert not MIRROR.exists()
MIRROR.mkdir()
def ref(path): return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
manifest_path = STAGE / 'proposal.json'
assert ref(manifest_path)['sha256'] == 'b5149a44c7c86076680cfb97a44a4066a6e7d9504946e6d8bfa9bf49630096fe'
manifest = json.loads(manifest_path.read_bytes())
changes = {row['path']: row for row in manifest['changes']}
inputs = []
copied = set()
def copy(raw):
    if raw in copied: return
    copied.add(raw)
    source = ROOT / (changes[raw]['candidate']['path'] if raw in changes else raw)
    if raw in changes: assert ref(source) == changes[raw]['candidate']
    inputs.append(ref(source))
    target = MIRROR / raw
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream: stream.write(source.read_bytes())

package = '.agents/skills/collaborate'
for path in sorted((ROOT / package).rglob('*')):
    assert not path.is_symlink()
    if path.is_file() and '__pycache__' not in path.parts:
        copy(path.relative_to(ROOT).as_posix())
sys.path.insert(0, str(MIRROR / package / 'scripts'))
import collaboration_install as installation
profiles = installation.owner_profiles((MIRROR / package / 'scripts/collaboration_task.py').read_bytes())
for raw in profiles['current']['files']:
    copy(raw)
for raw in ('.agents/skills/task/SKILL.md', '.agents/skills/agent-task/SKILL.md', 'project.json', manifest['task_boundary']['path']):
    copy(raw)
inventory = {raw: hashlib.sha256((MIRROR / raw).read_bytes()).hexdigest() for raw in copied if raw.startswith(package + '/')}
assessment = installation.assess_project(MIRROR, expected_inventory=inventory)
assert assessment['ready'] and assessment['owner_profile'] == 'current'
import collaboration_task as provider
assert provider.provider_profile(MIRROR)[0] == 'current'
owner = provider.task_module(MIRROR)
folder = MIRROR / Path(manifest['task_boundary']['path']).parent
state, raw = owner.read_task_json(folder)
assert state['revision'] == 1388
assert hashlib.sha256(raw.encode()).hexdigest() == manifest['task_boundary']['sha256']
assert owner.validate_state_shape(state, folder, raw) == []

app_path = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
copy(app_path)
app = json.loads((MIRROR / app_path).read_bytes())
for path in app['owners']['task']['files']:
    copy(path)
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
from project_app_work import compatibility
from project_app_sources import AppError
reader = SimpleNamespace(package_root=MIRROR / '.agents/skills/ontology', root=MIRROR)
row, bodies = compatibility(reader, 'task')
assert row['entry'] == '.agents/skills/agent-task/scripts/task_state.py'
assert bodies[row['entry']] == (ROOT / '.agents/skills/agent-task/scripts/task_state.py').read_bytes()

# Deliberate stale bytes exist only in the disposable fixture, then restore.
task_path = MIRROR / '.agents/skills/agent-task/scripts/orchestration_state.py'
task_path.write_bytes((STAGE / 'orchestration_state.before.py').read_bytes())
try:
    provider.provider_profile(MIRROR)
    raise AssertionError('stale-provider-accepted')
except provider.CollaborationError as exc:
    assert str(exc) == 'COLLAB_OWNER_UNSUPPORTED'
try:
    compatibility(reader, 'task')
    raise AssertionError('stale-app-provider-accepted')
except AppError as exc:
    assert exc.code == 'owner_incompatible'
task_path.write_bytes((STAGE / 'orchestration_state.candidate.py').read_bytes())
assert provider.provider_profile(MIRROR)[0] == 'current'
assert compatibility(reader, 'task')[1]['.agents/skills/agent-task/scripts/orchestration_state.py'] == task_path.read_bytes()
for binding in inputs:
    assert ref(ROOT / binding['path']) == binding
for binding in [manifest['task_boundary'], manifest['plan_boundary'], *manifest['preserved']]:
    assert ref(ROOT / binding['path']) == binding
for change in manifest['changes']:
    path = ROOT / change['path']
    assert (ref(path)['sha256'] if path.exists() else None) == change['expected_sha256']
result = {'status': 'passed_staged_provider_only', 'manifest': ref(manifest_path), 'source': ref(Path(__file__)),
          'inputs': inputs, 'checks': {'full_package_assessment': True, 'whole_frozen_provider_load': True,
          'current_task_read_and_shape_in_fixture': True, 'app_task_compatibility': True,
          'stale_task_provider_rejected': True, 'stale_app_provider_rejected': True, 'exact_fixture_restoration': True},
          'task_revision': 1388, 'installed_and_canonical_inputs_preserved': True,
          'limitations': 'Isolated staging only; no current actor lease, guard event, native/scientific call or installation.'}
destination = STAGE / 'provider-bundle-result.json'
with destination.open('x') as stream:
    json.dump(result, stream, indent=2); stream.write('\n')
print(json.dumps({'status': result['status'], 'result': ref(destination), 'checks': result['checks']}))
