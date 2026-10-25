"""Check both actually committed mapped reviewer grants against the full current graph."""
from team import *
from unittest.mock import patch

sys.path.insert(0, str(ROOT / 'tools/physics'))
import formal_check as fc
import run_confined as rc

raw = (TASKDIR / 'task.json').read_bytes(); s = json.loads(raw)
adoption = json.loads((BASE / 'projector-target-adoption-reader-r8.json').read_bytes())
rows = []
with patch.object(rc.NativeSession, 'run', side_effect=AssertionError('native forbidden')) as native, patch.object(rc, '_supervise_native', side_effect=AssertionError('supervisor forbidden')) as supervisor:
    closure = fc._trusted_references([adoption['frozen_target'], adoption['target_approval'], adoption['trust_review'], adoption['native_inventory']])
    assert closure == adoption['trusted_closure'] and len(closure) == 205
    for aid in ('G5-PROJECTOR-RA', 'G5-PROJECTOR-RB'):
        a = s['orchestration']['assignments'][aid]
        assert a['state'] == 'active' and a['round'] == 6
        fc._exclude_trusted_writes(a, closure)
        rows.append({'assignment': aid, 'native_id': a['native_id'], 'writes': a['fit']['writes'], 'baseline': a['baseline']})
    assert native.call_count == supervisor.call_count == 0
assert (TASKDIR / 'task.json').read_bytes() == raw
aware = json.loads((BASE / 'projector-reviewers-round6-awareness.json').read_bytes())
assert aware['curator_awareness']['state'] == 'clear' and not aware['mutated'] and not aware['curator_awareness']['task_writes']
value = {'status': 'passed', 'task_revision': s['revision'], 'task_sha256': hashlib.sha256(raw).hexdigest(), 'assignments': rows, 'trusted_closure': closure, 'trusted_closure_refs': 205, 'overlaps': [], 'adoption': ref(BASE / 'projector-target-adoption-reader-r8.json'), 'awareness': ref(BASE / 'projector-reviewers-round6-awareness.json'), 'native_calls': 0, 'scope': 'Both actual committed round6 mapped reviewer grants checked against the entire current operative graph before work release. Historical derivation remains separate. Later actual integrated implementer grant retains its own check.'}
p = BASE / 'projector-reviewers-r6-committed-grant-exclusion.json'
with p.open('x') as f:
    json.dump(value, f, indent=2); f.write('\n')
print(json.dumps(ref(p)), flush=True)
