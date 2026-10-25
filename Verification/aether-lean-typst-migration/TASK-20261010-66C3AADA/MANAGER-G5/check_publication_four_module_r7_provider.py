"""Observe real current provider evidence calls; never replace their readers."""
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path.cwd()
BASE = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
sys.path.insert(0, str(ROOT / 'tools/physics'))
import source_records as records
task_path = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
raw = task_path.read_bytes()
task = json.loads(raw); o = task['orchestration']; a = o['assignments']['G5-PUBLICATION-INPUTS']
assert task['revision'] == 1245 and a['state'] == 'active' and a['round'] == 7
assert a['native_id'] == '/root/migration_manager_g5/publication_inputs'
provider = records.task_provider()
owner = provider.orch
observed = {}
def profile(frame, event, arg):
    if event == 'call' and frame.f_code.co_name == 'evidence' and Path(frame.f_code.co_filename).name == 'orchestration_state.py':
        value = frame.f_locals.get('value')
        if isinstance(value, dict) and set(value) == {'path', 'sha256'}:
            observed[(value['path'], value['sha256'])] = dict(value)

def check(current):
    assert current is task
    owner.role(a['role'], ROOT)
    owner.current_subtask(o, 'PUBLICATION-INPUTS', task, ROOT, task_path.parent)
    owner.require_input_packet(o, a, task, ROOT, task_path.parent)
    for binding in a['context']:
        records.reference(binding)

previous = sys.getprofile()
try:
    sys.setprofile(profile)
    owner.versioned(check)(task)
finally:
    sys.setprofile(previous)
refs = sorted(observed.values(), key=lambda row: (row['path'], row['sha256']))
assert refs
mutable = [row for row in refs + a['context'] if row['path'] == 'aether-flow-ontology/publication/shared/pins.json']
assert mutable == []
for binding in refs:
    assert hashlib.sha256((ROOT / binding['path']).read_bytes()).hexdigest() == binding['sha256']
assert task_path.read_bytes() == raw
result = {'status': 'passed', 'kind': 'actual_current_provider_reference_binding_check',
    'task_revision': 1245, 'task_sha256': hashlib.sha256(raw).hexdigest(),
    'scope': 'Actual current_subtask, complete dependent current verification, role and current input-packet readers; Python call profiling observes reference arguments only and never substitutes behavior.',
    'references': refs, 'reference_count': len(refs), 'assignment_context_count': len(a['context']),
    'operative_mutable_old_refs': mutable,
    'immutable_preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/publication-four-module-r7-preimages/pins.json',
        'sha256': '258245fa41f2e2a20246c3186ac56719e01a1a5ee366cf8e7c9a969004326deb'},
    'native_calls': 0, 'canonical_writes': 0,
    'limits': 'Does not replace actual current role-read commit or producer admission, nor the live pre/postimage check. Historical nested record pins retain their attribution; no reference or validator is bypassed.'}
p = BASE / 'publication-four-module-r7-provider-binding-inspection.json'
with p.open('x') as stream:
    json.dump(result, stream, indent=2); stream.write('\n')
print(json.dumps({'status': 'passed', 'path': p.relative_to(ROOT).as_posix(),
    'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'references': len(refs),
    'operative_mutable_old_refs': [], 'native_calls': 0, 'canonical_writes': 0}))
