"""Serial registration only after exact final inspections and native terminals."""
from operate import *

manifest_path = BASE / 'foundations-reviewer-final-inspections-round3.json'
manifest = json.loads(manifest_path.read_bytes())
s = state()
o = s['orchestration']
assert s['revision'] == manifest['task_revision']
assert ref(TASKDIR / 'task.json') == manifest['task']
assert o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5'
assert o['generation'] == 5 and s['status'] == 'open'
st = o['subtasks']['FOUNDATIONS']
assert st['round'] == 3 and st['digest'] == manifest['baseline']
assert len(st['baseline']['criteria']) == 3
assert set(manifest['reviewers']) == {'RA', 'RB'}
assert manifest['full_manager_inspection_complete'] is True
assert manifest['first_assessment_barrier'] == ref(BASE / 'foundations-first-assessment-barrier-round3.json')
assert manifest['candidate_inspection'] == ref(BASE / 'foundations-round3-candidate-inspection.json')
assert manifest['candidate_contents_held_through_both_reviewer_launches'] is True

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
current_candidates = set(owner.candidate_set(o, 'FOUNDATIONS', s, ROOT, TASKDIR))
assert current_candidates == {'G5-CANDIDATE-FOUNDATIONS-A-R3', 'G5-CANDIDATE-FOUNDATIONS-B-R3'}
requests = []
for slot, letter in [('RA', 'A'), ('RB', 'B')]:
    row = manifest['reviewers'][slot]
    aid = 'G5-FOUNDATIONS-' + slot
    a = o['assignments'][aid]
    assert a['state'] == 'active' and a['round'] == 3
    assert a['native_id'] == '/root/migration_manager_g5/foundations_' + slot.lower()
    assert row['candidate_id'] == 'G5-CANDIDATE-FOUNDATIONS-' + letter + '-R3'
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
    artifact_id = aid + '-R3-REVIEW'
    steps = [
        ('observe-' + slot + '-r3', 'assignment.observe',
         {'assignment_id': aid, 'receipt': receipt,
          'changes': [row['source'], row['inspection'], row['terminal_observation']]}),
        ('artifact-' + slot + '-r3', 'artifact.register',
         {'artifact_id': artifact_id, 'assignment_id': aid, 'source_path': row['source']['path']}),
        ('review-' + slot + '-r3', 'review.record',
         {'review_id': 'G5-REVIEW-FOUNDATIONS-' + letter + '-R3', 'assignment_id': aid,
          'candidate_id': row['candidate_id'], 'baseline': st['digest'], 'round': 3,
          'outcome': row['outcome'], 'findings': artifact_id}),
    ]
    for label, kind, data in steps:
        spec = {
            'label': 'foundations-round3-' + label, 'kind': kind, 'data': data,
            'summary': 'Record actual stopped ' + slot + ' and exact current mapped ' + row['outcome'] + ' review for original015 round3.',
            'evidence': [
                'Exact final review, original three criteria, current semantic/source relations, native draft and all selected pages inspected by the manager; actual final writer and native terminal evidence retained.',
                'Current mapped first assessments remain immutable. Exact earlier manager diagnostic exposure and any actual new disclosures retain their attributable scope and unknowns; no pristine-context claim.',
                'All 63 selected claims, 41 home-owner claims and 21 individual open-owner obligations retain source arguments, exact proof/definition/model/library duties and genuine current native evidence. Candidate compile/replay is not integrated scientific or formal acceptance.',
                'The original complete-export duty uses the authorized decimal 2000000000 native ceiling with all other protections retained. Genuine unchanged common observations remain attributable only to their actual originating owner and covered inputs.'
            ],
            'current_summary': 'Original015 current mapped Foundations reviews are being registered with all three criteria and six functions. Distinct senior selection, independent targets and separate integrated acceptance remain before completion. All 33 requirements, 34 units and nine papers remain.',
            'next_step': 'Resolve any actual mandatory current finding with its original owner; otherwise prepare the distinct senior only after the complete current mapped pass set and reconciled owners. All 33 requirements and 34 units remain.'
        }
        requests.append(spec)
assert ref(TASKDIR / 'task.json') == manifest['task']
for spec in requests:
    label = spec['label']
    before = state()['revision']
    q = BASE / ('foundations-' + label + '-request.json')
    with q.open('x') as f:
        json.dump(spec, f, indent=2)
        f.write('\n')
    result = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'),
                             str(q.relative_to(ROOT))], capture_output=True, text=True)
    raw = BASE / ('foundations-' + label + '-wrapper-return.json')
    with raw.open('x') as f:
        json.dump({'argv': result.args, 'returncode': result.returncode,
                   'stdout': result.stdout, 'stderr': result.stderr}, f, indent=2)
        f.write('\n')
    print(result.stdout, result.stderr, flush=True)
    assert result.returncode == 0, str(raw)
    assert state()['revision'] == before + 1
print(json.dumps({'revision': state()['revision'], 'scope': 'Current mapped reviews registered; no senior dispatch or acceptance by this script.'}), flush=True)
