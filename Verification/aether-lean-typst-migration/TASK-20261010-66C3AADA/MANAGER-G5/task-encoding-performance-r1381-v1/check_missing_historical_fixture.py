"""Supply only the two omitted fixtures and run only the formerly unperformed case."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import time

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
MIRROR = STAGE / 'module-fixture'
def ref(path):
    raw = path.read_bytes()
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}
prior = STAGE / 'whole-module-result.json'
assert ref(prior)['sha256'] == 'ff3cc6e25f83812d736df63784e8fac0c1e59136ac52f799dd7b08e6c1cfdf6c'
before = json.loads(prior.read_bytes())
for item in before['inputs']:
    assert ref(ROOT / item['path']) == item
fixtures = []
for name, expected in [('historical155.json', '7997dac7dcae92055f9cbdd06d68e58333b81da4ddb4528645eaaf519df926d2'),
                       ('child255.json', '31c3805e387fa4a79f588945ba0e71885e7430370f19cda5379e7c6326ce015a')]:
    source = STAGE.parent / 'retained-capacity-fixtures/historical-repair/original' / name
    assert ref(source)['sha256'] == expected
    target = MIRROR / 'old-evidence/historical-repair/original' / name
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(source.read_bytes())
    assert source.read_bytes() == target.read_bytes()
    fixtures.append({'source': ref(source), 'copy': ref(target)})
environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(MIRROR / 'scratch'),
                   AETHER_CAPACITY_EVIDENCE=str(MIRROR / 'old-evidence'))
test = MIRROR / '.agents/skills/agent-task/tests/test_task_capacity_exception.py'
started = time.monotonic()
out = subprocess.run([sys.executable, '-B', str(test),
                      'SelectedCapacityTests.test_actual_historical_admission_shape_does_not_grant_live_capacity'],
                     cwd=MIRROR, env=environment, capture_output=True, timeout=120)
log = STAGE / 'historical-fixture-correction.log'
with log.open('xb') as stream:
    stream.write(out.stdout + out.stderr)
for item in before['inputs']:
    assert ref(ROOT / item['path']) == item
manifest = json.loads((STAGE / 'manifest.json').read_bytes())
for key in ('source', 'task', 'plan'):
    assert ref(ROOT / manifest[key]['path']) == manifest[key]
result = {'status': 'passed' if out.returncode == 0 else 'failed', 'exit_code': out.returncode,
          'seconds': time.monotonic() - started, 'process_joined': True, 'log': ref(log),
          'original_failure': ref(prior), 'correction_source': ref(Path(__file__)), 'fixtures': fixtures,
          'scope': 'Only the originally missing historical fixture case; six migration and four older successful cases retained without rerun.',
          'candidate_and_installed_inputs_unchanged': True}
path = STAGE / 'historical-fixture-correction-result.json'
with path.open('x') as stream:
    json.dump(result, stream, indent=2); stream.write('\n')
print(json.dumps({'status': result['status'], 'exit_code': out.returncode, 'result': ref(path)}), flush=True)
sys.exit(out.returncode)
