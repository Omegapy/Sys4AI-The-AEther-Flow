"""Stage a finite dual-policy transition and inspect fresh owner reads only."""
import difflib
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
OUT = BASE / 'capacity-bridge-r603-v4'
W = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CAPACITY/round2'
TASK = 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
HELPER = '.agents/skills/agent-task/scripts/task_state.py'
POLICY = '.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)

def reference(path):
    return dict(path=str(path.relative_to(ROOT)), sha256=sha(path.read_bytes()))

OUT.mkdir(exist_ok=False)
source = (ROOT / HELPER).read_bytes()
old_policy = (ROOT / POLICY).read_bytes()
final_source = (W / 'candidate-v3' / HELPER).read_bytes()
new_policy = (W / 'candidate-v3' / POLICY).read_bytes()
manifest = json.loads((W / 'consumer-checkpoint-v3.json').read_bytes())
for path, raw in ((HELPER, source), (POLICY, old_policy)):
    row = next(r for r in manifest['changes'] if r['target'] == path)
    if sha(raw) != row['expected_sha256']:
        raise RuntimeError('changed-preimage:' + path)
    final = final_source if path == HELPER else new_policy
    if sha(final) != row['sha256']:
        raise RuntimeError('changed-final-candidate:' + path)
needle = '    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() != expected:\n'
if source.decode().count(needle) != 1:
    raise RuntimeError('bridge-site-not-unique')
replacement = '''    # Temporary exact transition: this selected Task's two reviewed policies.
    # Both still undergo the original project/path/identity/ancestry checks.
    accepted = (expected,)
    if folder.name == MIGRATION_CAPACITY_TASK_FOLDER:
        accepted += ("''' + sha(new_policy) + '''",)
    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() not in accepted:
'''
bridge = source.decode().replace(needle, replacement).encode()
put(OUT / 'task_state-bridge.py', bridge)
put(OUT / 'bridge.diff', ''.join(difflib.unified_diff(source.decode().splitlines(True), bridge.decode().splitlines(True), fromfile='old/task_state.py', tofile='temporary/task_state.py')).encode())
put(OUT / 'final-from-bridge.diff', ''.join(difflib.unified_diff(bridge.decode().splitlines(True), final_source.decode().splitlines(True), fromfile='temporary/task_state.py', tofile='final/task_state.py')).encode())

# Exercise the same complete fresh-module read used by setup authorization.
# Disposable valid actual-shaped Task, no mocked owner/capacity/native receipt.
fixture = OUT / 'owner-read-fixture'
shutil.copytree(ROOT / '.agents/skills/agent-task/scripts', fixture / '.agents/skills/agent-task/scripts', ignore=shutil.ignore_patterns('__pycache__'))
shutil.copytree(ROOT / '.agents/skills/agent-task/assets', fixture / '.agents/skills/agent-task/assets')
for rel in ('project.json', '.agents/skills/agent-task/assets/task-capacity-exceptions.json'):
    put(fixture / rel, (ROOT / rel).read_bytes())
raw_task = (ROOT / TASK).read_bytes()
state = json.loads(raw_task)
folder = Path(TASK).parent
for rel in (TASK, str(folder / 'TASK.md'), str(folder / state['last_response']['path'])):
    put(fixture / rel, (ROOT / rel).read_bytes())
shutil.copytree(ROOT / folder / 'responses', fixture / folder / 'responses', dirs_exist_ok=True)
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
from ontology_authority import read_task
observations = []
for label, helper, policy, expected_cap, success in [
    ('old-helper-old-policy', source, old_policy, 2000000, True),
    ('old-helper-new-policy-rejected', source, new_policy, None, False),
    ('bridge-helper-old-policy', bridge, old_policy, 2000000, True),
    ('bridge-helper-new-policy', bridge, new_policy, 6000000, True),
    ('final-helper-new-policy', final_source, new_policy, 6000000, True),
    ('final-helper-old-policy-rejected', final_source, old_policy, None, False),
    ('bridge-helper-unknown-policy-rejected', bridge, new_policy + b' ', None, False),
]:
    put(fixture / HELPER, helper); put(fixture / POLICY, policy)
    try:
        observed, owner = read_task(fixture, TASK)
        if not success or observed != state or owner.state_capacity(observed, fixture / folder) != expected_cap:
            raise RuntimeError('unexpected-owner-result:' + label)
        observations.append(dict(case=label, passed=True, state_capacity=expected_cap, complete_fresh_owner=True))
    except Exception as exc:
        if success:
            raise
        cause = getattr(exc.__cause__, 'code', None)
        if cause is None:
            _, errors, _ = sys.modules['_ontology_current_task'].validate_task_folder(fixture / folder)
            if [row['code'] for row in errors] == ['TASK_CAPACITY_POLICY']:
                cause = 'TASK_CAPACITY_POLICY'
        if getattr(exc, 'code', None) != 'invalid_task' or cause != 'TASK_CAPACITY_POLICY':
            raise
        observations.append(dict(case=label, passed=True, rejected=exc.code, cause=cause, complete_fresh_owner=True))
if (ROOT / TASK).read_bytes() != raw_task or (ROOT / HELPER).read_bytes() != source or (ROOT / POLICY).read_bytes() != old_policy:
    raise RuntimeError('live-drift')
report = dict(status='passed', observations=observations, task=reference(ROOT / TASK),
    task_bytes=len(raw_task), bridge=reference(OUT / 'task_state-bridge.py'),
    final_helper=reference(W / 'candidate-v3' / HELPER), old_policy=reference(ROOT / POLICY),
    new_policy=reference(W / 'candidate-v3' / POLICY),
    limits=['Isolated full-module owner reads only; no live publication, native receipt or Task mutation.',
            'Temporary helper accepts exactly existing2M and reviewed6M policies for the unchanged selected Task.',
            'Final single-pin candidate remains unchanged; defaults and all identity/ancestry checks remain verbatim.',
            'Ordinary guard previews and exact manager/Director review remain required before installation.'])
put(OUT / 'fresh-owner-transition-tests.json', (json.dumps(report, indent=2)+'\n').encode())
print(json.dumps(dict(bridge=reference(OUT / 'task_state-bridge.py'), tests=reference(OUT / 'fresh-owner-transition-tests.json'))))
