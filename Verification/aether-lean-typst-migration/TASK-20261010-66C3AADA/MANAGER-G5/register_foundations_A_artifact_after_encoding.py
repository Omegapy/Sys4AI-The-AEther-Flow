"""One ordinary missing artifact event after completed exact local maintenance."""
from operate import *
import copy
import time

stage = BASE / 'task-encoding-performance-r1381-v1'
assert ref(stage / 'adoption-result.json')['sha256'] == 'a2e538e049dfa99ca3fb0a9bfae594666dde3e95180be63689beac7794b29143'
assert ref(stage / 'adoption-terminal.json')['sha256'] == '7dedd4e1858f4d7ac4f12e13fbefc4786e95f4d29e8cf5069e46b7661a3f2dda'
adoption = json.loads((stage / 'adoption-result.json').read_bytes())
terminal = json.loads((stage / 'adoption-terminal.json').read_bytes())
assert adoption['status'] == 'complete_local_encoding_and_compatibility_adoption'
assert terminal['exit_code'] == 0 and terminal['terminal_chunk'] == 'fd3492'
for binding in adoption['postimages'] + [adoption['installation'], adoption['installation_history']]:
    assert ref(binding['path']) == binding
assert ref(TASKDIR / 'task.json') == adoption['task_unchanged']
assert ref(adoption['plan_unchanged']['path']) == adoption['plan_unchanged']
current = state()
assert current['revision'] == 1381
o = current['orchestration']
assert all(o['assignments'][aid]['state'] == 'completed' for aid in ('G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B'))
assert 'G5-FOUNDATIONS-A-R3-CANDIDATE' not in o['artifacts']
source_path = BASE / 'foundations-round3-G5-FOUNDATIONS-A-artifact-request.json'
assert ref(source_path)['sha256'] == 'ff1dfc0a2d4ad68d1fa608cb67d1b5572f1f87db1132d78df8c7a0d9739b39b8'
source = json.loads(source_path.read_bytes())
assert source['kind'] == 'artifact.register' and source['data']['assignment_id'] == 'G5-FOUNDATIONS-A'
metadata_path = BASE / 'foundations-round3-candidate-terminal-observations.json'
assert ref(metadata_path)['sha256'] == 'f89cf649f6069126756494375e1fb3e957445bb591b518f18e93608bc6a4dc93'
metadata = json.loads(metadata_path.read_bytes())
candidate = metadata['owners']['G5-FOUNDATIONS-A']['candidate']
assert ref(candidate['path']) == candidate
assert source['data']['source_path'] == candidate['path']
spec = copy.deepcopy(source)
spec['label'] += '-after-encoding'
assert {k:v for k,v in spec.items() if k != 'label'} == {k:v for k,v in source.items() if k != 'label'}
request = BASE / 'foundations-round3-G5-FOUNDATIONS-A-artifact-after-encoding-request.json'
with request.open('x') as stream:
    json.dump(spec, stream, indent=2); stream.write('\n')
started = time.monotonic()
run = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'), str(request.relative_to(ROOT))], capture_output=True, text=True)
outer = BASE / 'foundations-round3-G5-FOUNDATIONS-A-artifact-after-encoding-outer-return.json'
with outer.open('x') as stream:
    json.dump({'argv':run.args, 'returncode':run.returncode, 'seconds':time.monotonic()-started,
               'stdout':run.stdout, 'stderr':run.stderr, 'adoption':ref(stage/'adoption-result.json'),
               'actual_adoption_terminal':ref(stage/'adoption-terminal.json'),
               'rule':'One ordinary uncommitted event, no loop; original event/response values unchanged; only fresh one-use wrapper label.'}, stream, indent=2)
    stream.write('\n')
print(json.dumps({'returncode':run.returncode,'outer':ref(outer),'revision':state()['revision']}),flush=True)
print(run.stdout,run.stderr,flush=True)
assert run.returncode == 0 and state()['revision'] == 1382
