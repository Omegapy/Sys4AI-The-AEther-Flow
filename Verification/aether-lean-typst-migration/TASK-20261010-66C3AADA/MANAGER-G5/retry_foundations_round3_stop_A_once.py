"""One fresh normal stop-A attempt after a zero-commit failure; no loop."""
from operate import *
import copy
import time

assert state()['revision'] == 1379
assert ref(TASKDIR / 'task.json')['sha256'] == 'e300e124e4d255c7c62eddc9e3066016f7f4cc77c944ff6f10491abd149f4a24'
assert ref('.agents/skills/ontology/scripts/ontology_guards.py')['sha256'] == '8788af189da2a0bad97f527ebc4b913b0dfcd1f45bf5f6be7df7273126bc7199'
diagnosis = ref(BASE / 'guard-r1379-read-only-diagnosis.json')
assert diagnosis['sha256'] == 'edbaccd5ebc81516260cd4100844058e7a8000c722b7bffb0382d678df1666d7'
failure_path = BASE / 'native-reader-stage-foundations-round3-G5-FOUNDATIONS-A-stop-execution.json'
assert ref(failure_path)['sha256'] == 'b02fab8deb911b352901f4cb7c44b06aaacadef5ab18bc2f3b52d6a7254d2ade'
failure = json.loads(failure_path.read_bytes())
result = json.loads(failure['stdout'])
assert failure['returncode'] == 2 and result['mutated'] is False and result['recovery_required'] is False
assert [e['code'] for e in result['errors']] == ['guard_timeout']
source_path = BASE / 'foundations-round3-G5-FOUNDATIONS-A-stop-request.json'
source = json.loads(source_path.read_bytes())
assert source['kind'] == 'assignment.observe' and source['data']['assignment_id'] == 'G5-FOUNDATIONS-A'
s = state()
assert s['orchestration']['assignments']['G5-FOUNDATIONS-A']['state'] == 'active'
assert s['orchestration']['assignments']['G5-FOUNDATIONS-B']['state'] == 'active'
metadata_path = BASE / 'foundations-round3-candidate-terminal-observations.json'
assert ref(metadata_path)['sha256'] == 'f89cf649f6069126756494375e1fb3e957445bb591b518f18e93608bc6a4dc93'
metadata = json.loads(metadata_path.read_bytes())
row = metadata['owners']['G5-FOUNDATIONS-A']
assert source['data'] == dict(assignment_id='G5-FOUNDATIONS-A', receipt=row['native_receipt'], changes=[row['candidate']])
assert ref(row['candidate']['path']) == row['candidate']
for r in row['terminal_evidence']:
    assert ref(r['path']) == r
spec = copy.deepcopy(source)
spec['label'] = source['label'] + '-retry01'
assert {k: v for k, v in spec.items() if k != 'label'} == {k: v for k, v in source.items() if k != 'label'}
request = BASE / 'foundations-round3-G5-FOUNDATIONS-A-stop-retry01-request.json'
with request.open('x') as f:
    json.dump(spec, f, indent=2)
    f.write('\n')
decision = dict(kind='one_fresh_missing_only_normal_attempt', source_request=ref(source_path), retry_request=ref(request),
    actual_failed_execution=ref(failure_path), diagnosis=diagnosis, revision=1379,
    basis='The first call dispatched nothing; exact current owner/terminal/candidate identities remain eligible. Bounded diagnosis found no additional explicit path selection relative to the recent actual successful owner events. One fresh normal decision may be attempted within the unchanged guard; timing does not guarantee success or prove a transient cause.',
    public_value_equality='Every event/response source field is unchanged. Only the wrapper label and fresh one-use payload/evidence filenames differ.',
    limit='No loop or repeated failure continuation. A second timeout is preserved for bounded next-step analysis, not another unchanged automatic retry.',
    no_guard_or_limit_change=True, no_recovery_authority=True, no_native_replay=True)
decision_path = BASE / 'foundations-round3-stop-A-retry01-decision.json'
with decision_path.open('x') as f:
    json.dump(decision, f, indent=2)
    f.write('\n')
start = time.monotonic()
run = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'), str(request.relative_to(ROOT))], capture_output=True, text=True)
outer = BASE / 'foundations-round3-G5-FOUNDATIONS-A-stop-retry01-outer-return.json'
with outer.open('x') as f:
    json.dump(dict(argv=run.args, returncode=run.returncode, seconds=time.monotonic() - start, stdout=run.stdout, stderr=run.stderr), f, indent=2)
    f.write('\n')
print(json.dumps(dict(returncode=run.returncode, outer_return=ref(outer), decision=ref(decision_path), revision=state()['revision'])), flush=True)
print(run.stdout, run.stderr, flush=True)
assert run.returncode == 0 and state()['revision'] == 1380
