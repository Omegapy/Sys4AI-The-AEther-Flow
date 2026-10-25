"""Apply the six prepared opaque collection events, strictly serially."""
from team import *
import time

s = state()
assert s['revision'] == 1173
assert s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5
expected = [
    ('stop-A', '92dc71ec7427feb9ddce8ebddb4724d8f30a756af1395c71ccef351f49fac523'),
    ('artifact-A', '5930ea840c54fb145abcd231d61cdf51e317698c6120752bcd949cc1f79b94ef'),
    ('candidate-A', '6b7f0de73de93b151268001301b390893732f0331300fe25845c232864a05c10'),
    ('stop-B', '214e6c6925e3dce3789a659e7f3fbd260adf35e67ce998c542a3045f6c564296'),
    ('artifact-B', '47cef05a8427e0f10fd3377b492251e87dfe07f1cedd5c1f17a3a826704ca9c3'),
    ('candidate-B', '1d30fe303a9acf281ca92dfc4ee485f80edbf27400347bfe5adfe92bbae9dcfd'),
]
expected = expected[1:]  # stop-A already committed once at1173.
for index, (label, digest) in enumerate(expected):
    before = state()
    assert before['revision'] == 1173 + index
    request = BASE / ('corpus-round3-' + label + '-request.json')
    assert ref(request)['sha256'] == digest
    argv = [PYTHON, '-B', str(BASE / 'corpus_event.py'), str(request)]
    started = time.monotonic()
    result = subprocess.run(argv, capture_output=True, text=True)
    outer = BASE / ('corpus-round3-' + label + '-outer-return.json')
    with outer.open('x') as stream:
        json.dump({'argv': argv, 'returncode': result.returncode,
                   'duration_seconds': time.monotonic() - started,
                   'stdout': result.stdout, 'stderr': result.stderr}, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'label': label, 'outer': ref(outer),
                      'returncode': result.returncode,
                      'revision': state()['revision']}), flush=True)
    assert result.returncode == 0, result.stderr or result.stdout
    assert state()['revision'] == before['revision'] + 1

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
current = state()
cids = owner.candidate_set(current['orchestration'], 'CORPUS-INVENTORY',
                           current, ROOT, TASKDIR)
assert set(cids) == {'G5-CANDIDATE-CORPUS-A-R3', 'G5-CANDIDATE-CORPUS-B-R3'}
assert current['revision'] == 1178
print(json.dumps({'status': 'complete_current_candidate_set',
                  'revision': current['revision'], 'candidate_ids': cids,
                  'model_candidate_body_reads': 0,
                  'semantic_acceptance': False}), flush=True)
