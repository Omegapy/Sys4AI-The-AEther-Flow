"""Prepare one ordinary supported guard review; no installed writes."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
FINAL = BASE / 'capacity-owner-readers-r603-v2/adoption-manifest.json'
BRIDGE = BASE / 'capacity-bridge-r603-v4/task_state-bridge.py'
HELPER = '.agents/skills/agent-task/scripts/task_state.py'
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
from ontology_guard_setup import preview_repair
from ontology_core import canonical_bytes

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def main():
    phase = sys.argv[1]
    if phase not in ('bridge', 'final'):
        raise ValueError('exact-phase-required')
    manifest = json.loads(FINAL.read_bytes())
    task = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
    if sha(task.read_bytes()) != manifest['settled_installation_sha256']:
        raise ValueError('settled-task-drift')
    row = next(r for r in manifest['changes'] if r['target'] == HELPER)
    expected = row['expected_sha256'] if phase == 'bridge' else sha(BRIDGE.read_bytes())
    raw = BRIDGE.read_bytes() if phase == 'bridge' else (ROOT / row['candidate']).read_bytes()
    if sha((ROOT / HELPER).read_bytes()) != expected:
        raise ValueError('phase-preimage-mismatch')
    if phase == 'bridge' and sha(raw) != '4c74eaa50f73ba052c0870ff906e057aff635caad3ce9ff784e79660384758b8':
        raise ValueError('bridge-drift')
    if phase == 'final' and sha(raw) != row['sha256']:
        raise ValueError('final-drift')
    policy = next(r for r in manifest['changes'] if r['target'].endswith('/task-capacity-TASK-20261010-66C3AADA.json'))
    expected_policy = policy['expected_sha256'] if phase == 'bridge' else policy['sha256']
    if sha((ROOT / policy['target']).read_bytes()) != expected_policy:
        raise ValueError('policy-phase-mismatch')
    operation = 'ONTGUARD-AETHER-CAPACITY-R2-' + phase.upper() + '-G5'
    config = json.loads((ROOT / 'ontology-advanced.yaml').read_bytes())
    selected = config['profiles']['guards']
    adapters = json.loads((ROOT / selected['adapters']['path']).read_bytes())
    bootstrap = json.loads((ROOT / selected['bootstrap']['path']).read_bytes())
    selected_sources = [(HELPER, raw)]
    if phase == 'final':
        for target in ('.agents/skills/ontology/scripts/ontology_authority.py',
                       '.agents/skills/memory/scripts/memory_evidence.py',
                       '.agents/skills/memory/scripts/memory_publish.py'):
            candidate = next(r for r in manifest['changes'] if r['target'] == target)
            content = (ROOT / candidate['candidate']).read_bytes()
            if sha(content) != candidate['sha256'] or sha((ROOT / target).read_bytes()) != candidate['expected_sha256']:
                raise ValueError('owner-reader-preimage-or-candidate-drift:' + target)
            selected_sources.append((target, content))
    replacements = {target:sha(content) for target,content in selected_sources}
    count = 0
    for family in adapters['families'].values():
        for adapter in family:
            target = adapter['path']
            if target in replacements:
                if adapter['sha256'] != sha((ROOT / target).read_bytes()):
                    raise ValueError('adapter-preimage-mismatch')
                adapter['sha256'] = replacements[target]; count += 1
    if count != (1 if phase == 'bridge' else 2):
        raise ValueError('selected-adapter-count')
    adapter_path = 'control_records/ontology/guard-bootstrap/' + operation + '-adapters.json'
    bootstrap_path = 'control_records/ontology/guard-bootstrap/' + operation + '-bootstrap.json'
    adapter_raw = canonical_bytes(adapters)
    ar = dict(path=adapter_path, sha256=sha(adapter_raw))
    bootstrap['operation_id'] = operation; bootstrap['adapters'] = ar
    bootstrap_raw = canonical_bytes(bootstrap)
    br = dict(path=bootstrap_path, sha256=sha(bootstrap_raw))
    selected.update(adapters=ar, bootstrap=br)
    changes = []
    for target, content in selected_sources + [(adapter_path, adapter_raw),
                            (bootstrap_path, bootstrap_raw), ('ontology-advanced.yaml', canonical_bytes(config))]:
        p = ROOT / target
        changes.append(dict(path=target, expected_sha256=sha(p.read_bytes()) if p.exists() else None,
                            sha256=sha(content), content=content.decode()))
    preview = preview_repair(ROOT, operation_id=operation, changes=changes)
    output = BASE / 'capacity-successor-final-r603' / ('guard-' + phase + '-preview.json')
    with output.open('x') as stream:
        stream.write(json.dumps(preview, indent=2) + '\n')
    print(json.dumps(dict(path=str(output.relative_to(ROOT)), sha256=sha(output.read_bytes()),
                         preview_sha256=preview['preview_sha256'], changes=[{k:r[k] for k in ('path','expected_sha256','sha256')} for r in changes])))

if __name__ == '__main__':
    main()
