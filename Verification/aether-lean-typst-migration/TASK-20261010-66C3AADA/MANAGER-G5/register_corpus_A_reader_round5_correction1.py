"""Conditional exact three-event correction registration, preserving all history."""
from team import *
import time

inspection_ref = ref(BASE / 'corpus-A-reader-round5-correction1-final-inspection.json')
inspection = json.loads((ROOT / inspection_ref['path']).read_bytes())
s = state()
task_before = ref(TASKDIR / 'task.json')
o = s['orchestration']
st = o['subtasks']['CORPUS-INVENTORY']
a = o['assignments']['G5-CORPUS-A']
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert st['round'] == 5 and len(st['baseline']['criteria']) == 3
assert inspection['status'] == 'passed_for_current_successor_collection'
assert inspection['task_observation'] == task_before
assert inspection['task_revision'] == s['revision']
assert inspection['corrected_finding'] == 'RA-R5-01'
assert inspection['same_ra_review_required'] is True
assert inspection['owned_writes_stopped'] and inspection['remaining_handles'] == []
assert inspection['final_writer']['exit_code'] == 0 and inspection['final_writer']['chunk_id']
assert not inspection['final_writer'].get('session_id')
assert a['state'] == 'active' and a['round'] == 5 and a['baseline'] == st['digest']
assert a['native_id'] == '/root/migration_manager_g5/corpus_a'
assert o['assignments']['G5-CORPUS-B']['state'] == 'completed'
prior = o['candidates']['G5-CANDIDATE-CORPUS-A-R5']
assert prior['assignment_id'] == 'G5-CORPUS-A' and prior['baseline'] == st['digest']
assert prior['round'] == 5
assert not any(c['supersedes'] == prior['candidate_id'] for c in o['candidates'].values())
old_review = o['reviews']['G5-REVIEW-CORPUS-A-R5']
assert old_review['candidate_id'] == prior['candidate_id'] and old_review['outcome'] == 'rejected'
assert old_review['assignment_id'] == 'G5-CORPUS-RA'
source = inspection['source']
assert ref(source['path']) == source
source_path = ROOT / source['path']
assert not source_path.is_symlink() and source_path.resolve().is_relative_to(ROOT)
assert source_path.stat().st_size == inspection['bytes'] <= 250000
assert any(source['path'].startswith(p.rstrip('/') + '/') for p in a['fit']['writes'])
terminal_ref = inspection['native_terminal']
assert ref(terminal_ref['path']) == terminal_ref
terminal = json.loads((ROOT / terminal_ref['path']).read_bytes())
receipt = terminal['receipt']
assert receipt['tool'] == 'collaboration.list_agents'
row = next(r for r in receipt['result']['agents'] if r['agent_name'] == a['native_id'])
status = row['agent_status']
assert status == 'completed' or isinstance(status, dict) and set(status) == {'completed'}
artifact_id = 'G5-CORPUS-A-R5-C1-CANDIDATE'
candidate_id = 'G5-CANDIDATE-CORPUS-A-R5-C1'
assert artifact_id not in o['artifacts'] and candidate_id not in o['candidates']
steps = [
    ('stop-A', 'assignment.observe', {'assignment_id': 'G5-CORPUS-A', 'receipt': receipt,
                                     'changes': [source, terminal_ref, inspection_ref]}),
    ('artifact-A', 'artifact.register', {'artifact_id': artifact_id, 'assignment_id': 'G5-CORPUS-A',
                                         'source_path': source['path']}),
    ('candidate-A', 'candidate.record', {'candidate_id': candidate_id, 'assignment_id': 'G5-CORPUS-A',
                                        'artifact_id': artifact_id, 'baseline': st['digest'], 'round': 5,
                                        'supersedes': prior['candidate_id'],
                                        'findings': 'Response to mandatory RA-R5-01 in G5-REVIEW-CORPUS-A-R5: correct operative remaining-work metadata and coherent successor source/delivery bindings; original rejected bytes and all individual scientific duties preserved.',
                                        'revalidation': 'Same original solver and unchanged round5 baseline. Exact stopped successor and affected source/delivery/preservation inspected in ' + inspection_ref['path'] + ' SHA256 ' + inspection_ref['sha256'] + '. Unchanged scientific/native checks retain original attribution. This records candidate identity only; same RA current affected-version verdict, all-current pass set, senior synthesis, acceptance and separate implementation remain pending.'})
]
for i, (suffix, kind, data) in enumerate(steps):
    current = state()
    assert current['revision'] == s['revision'] + i
    assert ref(inspection_ref['path']) == inspection_ref
    assert ref(source['path']) == source and source_path.stat().st_size == inspection['bytes']
    if kind == 'candidate.record':
        registered = artifact_ref(artifact_id)
        assert registered['sha256'] == source['sha256']
        assert (ROOT / registered['path']).read_bytes() == source_path.read_bytes()
    label = 'reader-round5-correction1-' + suffix
    spec = {'label': label, 'kind': kind, 'data': data,
            'summary': kind + ' for actual stopped Corpus A round5 correction1 successor.',
            'evidence': ['Actual current final inspection and native completion; exact owned source hash/size rechecked before every event.',
                         'RA-R5-01 correction is not a review pass; original rejected candidate/review and unchanged B remain preserved.'],
            'next_step': 'Apply only missing serial events. Then same RA receives the exact current A successor through current material inputs/reads/admission/new release; no senior before all current passes.'}
    request_path = BASE / ('corpus-' + label + '-request.json')
    with request_path.open('x') as stream:
        json.dump(spec, stream, indent=2); stream.write('\n')
    argv = [PYTHON, '-B', '-u', str(BASE / 'corpus_event.py'), str(request_path.relative_to(ROOT))]
    started = time.monotonic()
    result = subprocess.run(argv, capture_output=True, text=True)
    outer_path = BASE / ('corpus-' + label + '-outer-return.json')
    with outer_path.open('x') as stream:
        json.dump({'argv': argv, 'returncode': result.returncode,
                   'duration_seconds': time.monotonic() - started,
                   'stdout': result.stdout, 'stderr': result.stderr}, stream, indent=2); stream.write('\n')
    print(json.dumps({'label': label, 'outer': ref(outer_path), 'returncode': result.returncode,
                      'revision': state()['revision']}), flush=True)
    assert result.returncode == 0
    assert state()['revision'] == current['revision'] + 1
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
current = state()
cids = owner.candidate_set(current['orchestration'], 'CORPUS-INVENTORY', current, ROOT, TASKDIR)
assert set(cids) == {candidate_id, 'G5-CANDIDATE-CORPUS-B-R5'}
assert current['orchestration']['reviews']['G5-REVIEW-CORPUS-B-R5'] == o['reviews']['G5-REVIEW-CORPUS-B-R5']
assert current['revision'] == s['revision'] + 3
print(json.dumps({'status': 'current_A_correction_successor_registered_review_pending',
                  'revision': current['revision'], 'candidate_ids': cids,
                  'same_RA_review_required': True, 'semantic_acceptance': False}), flush=True)
