"""Apply the six exact prepared opaque collection requests, strictly serially."""
from team import *
import time

manifest_ref = ref(BASE / 'corpus-round4-collection-prepared.json')
manifest = json.loads((ROOT / manifest_ref['path']).read_bytes())
s = state()
assert s['revision'] == manifest['expected_start_revision']
assert s['status'] == 'open' and s['orchestration']['stage'] == 'active'
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5 and manifest['opaque'] is True
st = s['orchestration']['subtasks']['CORPUS-INVENTORY']
assert st['round'] == 4 and st['digest'] == manifest['baseline']
assert manifest['packet'] in st['baseline']['inputs']
assert ref(manifest['packet']['path']) == manifest['packet']
labels = ['stop-A', 'artifact-A', 'candidate-A', 'stop-B', 'artifact-B', 'candidate-B']
assert len(manifest['requests']) == len(labels)
for reference, label in zip(manifest['requests'], labels):
    assert ref(reference['path']) == reference
    assert reference['path'] == str((BASE / ('corpus-round4-' + label + '-request.json')).relative_to(ROOT))
for index, (reference, label) in enumerate(zip(manifest['requests'], labels)):
    before = state()
    assert before['revision'] == s['revision'] + index
    assert ref(reference['path']) == reference
    argv = [PYTHON, '-B', '-u', str(BASE / 'corpus_event.py'), reference['path']]
    started = time.monotonic()
    result = subprocess.run(argv, capture_output=True, text=True)
    path = BASE / ('corpus-round4-' + label + '-outer-return.json')
    with path.open('x') as stream:
        json.dump({'argv': argv, 'returncode': result.returncode,
                   'duration_seconds': time.monotonic() - started,
                   'stdout': result.stdout, 'stderr': result.stderr}, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'label': label, 'outer': ref(path), 'returncode': result.returncode,
                      'revision': state()['revision']}), flush=True)
    assert result.returncode == 0
    assert state()['revision'] == before['revision'] + 1
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
current = state()
cids = owner.candidate_set(current['orchestration'], 'CORPUS-INVENTORY', current, ROOT, TASKDIR)
assert set(cids) == {'G5-CANDIDATE-CORPUS-A-R4', 'G5-CANDIDATE-CORPUS-B-R4'}
assert current['revision'] == s['revision'] + 6
print(json.dumps({'status': 'complete_current_candidate_set', 'revision': current['revision'],
                  'candidate_ids': cids, 'model_candidate_body_reads': 0,
                  'semantic_acceptance': False}), flush=True)
