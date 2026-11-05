"""Serial registration only after exact final inspections and native terminals."""
from team import *

import argparse
p=argparse.ArgumentParser();p.add_argument('--manifest-sha256',required=True);args=p.parse_args()
manifest_path = BASE / 'corpus-RA-final-inspection-manifest-reader-round5-correction1.json'
assert ref(manifest_path)['sha256'] == args.manifest_sha256
manifest = json.loads(manifest_path.read_bytes())
s = state()
o = s['orchestration']
assert s['revision'] == manifest['task_revision']
assert ref(TASKDIR / 'task.json') == manifest['task']
assert o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5'
assert o['generation'] == 5 and s['status'] == 'open'
st = o['subtasks']['CORPUS-INVENTORY']
assert st['round'] == 5 and st['digest'] == manifest['baseline']
assert len(st['baseline']['criteria']) == 3
assert set(manifest['reviewers']) == {'RA'}
assert manifest['full_manager_inspection_complete'] is True
assert manifest['first_assessment_barrier'] == ref(BASE / 'corpus-first-assessment-barrier-reader-round5.json')
assert manifest['candidate_inspection'] == ref(BASE / 'corpus-A-reader-round5-correction1-final-inspection.json')
assert manifest['affected_first_assessment'] == ref(TASKDIR / 'artifacts/orchestration/work/G5-CORPUS-RA/round5/correction1/first-assessment.json')
assert manifest['affected_first_assessment']['sha256'] == '22b3ee51db89b8f3f53de1f38bfe6094beb07c723c3093c3e1f6ce46ecfd05a2'
original_rejection = copy.deepcopy(o['reviews']['G5-REVIEW-CORPUS-A-R5'])
original_B_pass = copy.deepcopy(o['reviews']['G5-REVIEW-CORPUS-B-R5'])
assert original_rejection['outcome'] == 'rejected' and original_B_pass['outcome'] == 'passed'

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
current_candidates = set(owner.candidate_set(o, 'CORPUS-INVENTORY', s, ROOT, TASKDIR))
assert current_candidates == {'G5-CANDIDATE-CORPUS-A-R5-C1', 'G5-CANDIDATE-CORPUS-B-R5'}
requests = []
sealed = {}
for slot, letter in [('RA', 'A')]:
    row = manifest['reviewers'][slot]
    aid = 'G5-CORPUS-' + slot
    a = o['assignments'][aid]
    assert a['state'] == 'active' and a['round'] == 5
    assert a['native_id'] == '/root/migration_manager_g5/corpus_' + slot.lower()
    assert row['candidate_id'] == 'G5-CANDIDATE-CORPUS-' + letter + '-R5-C1'
    assert row['outcome'] in {'passed', 'rejected'}
    for key in ('source', 'inspection', 'terminal_observation'):
        assert ref(row[key]['path']) == row[key]
    inspection = json.loads((ROOT / row['inspection']['path']).read_bytes())
    assert inspection['assignment_id'] == aid and inspection['candidate_id'] == row['candidate_id']
    assert inspection['source'] == row['source'] and inspection['outcome'] == row['outcome']
    assert inspection['final_writer_terminal_confirmed'] is True
    assert inspection['owned_processes_stopped'] is True
    assert inspection['criteria_count'] == 3
    terminal = json.loads((ROOT / row['terminal_observation']['path']).read_bytes())
    receipt = terminal['receipt']
    assert receipt['tool'] == 'collaboration.list_agents'
    matches = [x for x in receipt['result']['agents'] if x['agent_name'] == a['native_id']]
    assert len(matches) == 1
    status = matches[0]['agent_status']
    assert status == 'completed' or isinstance(status, dict) and set(status) == {'completed'}
    sealed[aid] = {'source':row['source'],'bytes':(ROOT/row['source']['path']).stat().st_size}
    artifact_id = aid + '-R5-C1-REVIEW'
    steps = [
        ('observe-' + slot + '-reader-r5-c1', 'assignment.observe',
         {'assignment_id': aid, 'receipt': receipt,
          'changes': [row['source'], row['inspection'], row['terminal_observation']]}),
        ('artifact-' + slot + '-reader-r5-c1', 'artifact.register',
         {'artifact_id': artifact_id, 'assignment_id': aid, 'source_path': row['source']['path']}),
        ('review-' + slot + '-reader-r5-c1', 'review.record',
         {'review_id': 'G5-REVIEW-CORPUS-' + letter + '-R5-C1', 'assignment_id': aid,
          'candidate_id': row['candidate_id'], 'baseline': st['digest'], 'round': 5,
          'outcome': row['outcome'], 'findings': artifact_id}),
    ]
    for label, kind, data in steps:
        spec = {
            'label': label, 'kind': kind, 'data': data,
            'summary': 'Record actual stopped ' + slot + ' and exact current mapped ' + row['outcome'] + ' review for original014 round5 correction1.',
            'evidence': [
                'Exact final review, original three criteria, current semantic/source relations, native draft and all selected pages inspected by the manager; actual final writer and native terminal evidence retained.',
                'Current first assessments remain immutable. Solver-B, reviewer-RB and round3 reviewer-RA context exceptions are separately disclosed with unknowns and bounded dispositions; no pristine-context claim.',
                'Genuine unchanged G5 common public-reader evidence and originating retained observations remain separately attributable; current required checks and all remaining nine-paper mathematical duties are retained.'
            ],
            'next_step': 'Resolve any actual mandatory current finding with its original owner; otherwise prepare the same senior only after the complete current mapped pass set and reconciled owners. All 33 requirements and 34 units remain.'
        }
        requests.append(spec)
assert ref(TASKDIR / 'task.json') == manifest['task']
for spec in requests:
    label = spec['label']
    before = state()['revision']
    aid=spec['data']['assignment_id'];source=sealed[aid]['source']
    if spec['kind'] in ('artifact.register','review.record'):
        assert ref(source['path']) == source and (ROOT/source['path']).stat().st_size == sealed[aid]['bytes']
    if spec['kind'] == 'review.record':
        registered=artifact_ref(spec['data']['findings'])
        assert registered['sha256'] == source['sha256']
        assert (ROOT/registered['path']).read_bytes() == (ROOT/source['path']).read_bytes()
    q = BASE / ('corpus-' + label + '-request.json')
    with q.open('x') as f:
        json.dump(spec, f, indent=2)
        f.write('\n')
    result = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'corpus_event.py'),
                             str(q.relative_to(ROOT))], capture_output=True, text=True)
    raw = BASE / ('corpus-' + label + '-wrapper-return.json')
    with raw.open('x') as f:
        json.dump({'argv': result.args, 'returncode': result.returncode,
                   'stdout': result.stdout, 'stderr': result.stderr}, f, indent=2)
        f.write('\n')
    print(result.stdout, result.stderr, flush=True)
    assert result.returncode == 0, str(raw)
    assert state()['revision'] == before + 1
assert state()['orchestration']['reviews']['G5-REVIEW-CORPUS-A-R5'] == original_rejection
assert state()['orchestration']['reviews']['G5-REVIEW-CORPUS-B-R5'] == original_B_pass
print(json.dumps({'revision': state()['revision'], 'scope': 'Current mapped reviews registered; no senior dispatch or acceptance by this script.'}), flush=True)
