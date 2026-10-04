"""Focused renewal checks in a temporary fixture, without changing live state."""
import copy
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path
r = Path(__file__).resolve().parents[2]
out = Path(__file__).parent
sys.path.insert(0, str(r / '.agents/skills/collaborate/scripts'))
import collaboration_install as ci
request = json.loads((out / 'collaboration-renewal-request.json').read_text())
results = []
with tempfile.TemporaryDirectory() as d:
    root = Path(d).resolve()
    paths = set(request['package_inventory']) | set(request['source_refs']) | set(request['preserved_inventory']) | {'.agents/skills/task/SKILL.md', '.agents/skills/agent-task/SKILL.md'}
    for raw in paths:
        dest = root / raw
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(r / raw, dest)
    setup = root / 'control_records/project-setup.json'
    s = json.loads(setup.read_text())
    s['project_root'] = str(root)
    setup.write_text(json.dumps(s))
    req = copy.deepcopy(request)
    req['project_root'] = str(root)
    req['preserved_inventory']['control_records/project-setup.json'] = hashlib.sha256(setup.read_bytes()).hexdigest()
    def reject(label, fn):
        try:
            fn()
        except ValueError:
            results.append({'check': label, 'passed': True})
        else:
            raise AssertionError(label)
    bad = copy.deepcopy(req)
    bad['previous_inventory'] = {}
    reject('stale preimage rejected', lambda: ci.renew_installation(root, bad))
    bad = copy.deepcopy(req)
    bad['source_refs'][next(iter(bad['source_refs']))] = '0' * 64
    reject('changed evidence rejected', lambda: ci.renew_installation(root, bad))
    p = root / '.agents/skills/collaborate/scripts/collaboration_task.py'
    raw = p.read_bytes()
    p.write_bytes(raw + b'\n# changed\n')
    reject('changed package rejected', lambda: ci.renew_installation(root, req))
    p.write_bytes(raw)
    p = root / '.agents/skills/agent-task/scripts/task_state.py'
    raw = p.read_bytes()
    p.write_bytes(raw + b'\n# changed\n')
    assert not ci.assess_project(root, expected_inventory=req['package_inventory'])['ready']
    results.append({'check': 'unsupported owner rejected', 'passed': True})
    p.write_bytes(raw)
    assert ci.renew_installation(root, req)['ready']
    results.append({'check': 'normal health after renewal with no override', 'passed': True})
    before = (root / 'control_records/collaboration-installation.json').read_bytes()
    try:
        ci.renew_installation(root, req)
    except (ValueError, FileExistsError):
        pass
    else:
        raise AssertionError('renewal overwrite allowed')
    assert (root / 'control_records/collaboration-installation.json').read_bytes() == before
    results.append({'check': 'existing receipt preserved on replay', 'passed': True})
(out / 'collaboration-renewal-checks.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results))
