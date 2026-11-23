"""Run the installed private promote entry point for one selected family member."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import edition_delivery as builds
import edition_records as ed
import edition_review as review
import records_v2 as legacy
from source_records import ROOT


binding_json, path, work = sys.argv[1:]
binding = json.loads(binding_json)
ledger = review._Ledger(binding)
scope = ledger.stage(review.PROMOTE_STEPS)
selected = review._ref(path, ledger.reads)
assert selected in ledger.actor['context']
value = ed._read_ref(selected, ledger.reads)
assert tuple(item['work_id'] for item in value['rows']) == tuple(legacy.FAMILY_OUTPUTS)
row, = [item for item in value['rows'] if item['work_id'] == work]
for key in ('manifest', 'candidate', 'layout', 'approval', 'packet', 'package'):
    assert row[key] in ledger.actor['context']
    review._ref(row[key], ledger.reads)
result = subprocess.run([sys.executable, '-B', str(ROOT / 'tools/physics/build.py'), 'promote',
    row['manifest']['path'], '--binding-json', binding_json, '--candidate-record', row['candidate']['path'],
    '--layout-review', row['layout']['path'], '--edition-evidence', row['packet']['path']],
    cwd=ROOT, capture_output=True, text=True)
assert result.stdout.strip() or result.stderr.strip()
report = {'binding': binding, 'work_id': work, 'selection': selected, 'task_revision': ledger.task['revision'],
          'task_sha256': hashlib.sha256(ledger.raw).hexdigest(), 'exit': result.returncode,
          'stdout': result.stdout, 'stderr': result.stderr}
ledger.unchanged()
root = Path(scope) / 'promotion-checks' / f"{row['position']:02d}"
with builds._lock(root):
    if result.returncode:
        refusal = builds._keep(root / f"refusal-r{ledger.task['revision']}.json", report)
        print(json.dumps({'work': work, 'owner_refusal': refusal, 'exit': result.returncode}), flush=True)
        raise SystemExit(result.returncode)
    actual = json.loads(result.stdout)
    assert actual['status'] == 'accepted' and actual['scope'] == 'private_stage'
    assert actual['candidate'] == row['candidate']
    accepted = actual['record']
    record = ed.read_record(accepted, 'accepted_edition', ledger.reads)
    assert record['owner'] == binding and record['work_id'] == work
    assert record['internal_acceptance'] == row['approval'] and record['manifest'] == row['manifest']
    observed = builds._keep(root / 'owner-observation.json', {**report, 'owner_result': actual})
print(json.dumps({'position': row['position'], 'work_id': work, 'accepted': accepted, 'observed': observed}),
      flush=True)
