"""Current board disposition and serial stage artifact registration."""
from team import *

assert state()['revision'] == 983
q = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PILOT-DELIVERY/round3')
inspection = ref(BASE / 'pilot-stage012-manager-inspection-round3.json')
assert inspection['sha256'] == 'bde7ce002c8e03339054edfff52e484ab44d29c6798f81f67ae7f245f4a4b74e'
handoff = ref(q / 'handoff-stage012.json')
assert handoff['sha256'] == 'ed5eb383b524ef791a83c34d2134702f57263c179d9488f102e764f685f80fdf'
def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)
digest = collab('G5-POLICY-PILOT-DELIVERY', 'digest')
assert digest['remaining'] == 0 and len(digest['items']) == 1
item = digest['items'][0]
assert item['source']['sha256'] == 'da00dd9c8dc3633657dc3e21fd17b9eb6957bfc6b2011e5aac971cc0760cc374'
keep('pilot-stage012-manager-digest-round3.json', digest)
assessment_rows = [{
    'decision_id': 'PUBLICATION-INPUTS', 'decision_kind': 'verification',
    'disposition': 'addressed', 'owner': 'MANAGER-G5',
    'message_id': item['message']['message_id'], 'target': item['message']['targets'][0],
    'evidence': [artifact_ref('G5-PUBLICATION-INPUTS-R5-RESULT'), inspection,
                 ref(BASE / 'pilot-stage012-manager-page-observations-round3.json')],
    'reason': 'Current genuinely verified Publication R5 correction remains exact. Actual round3 pilot pages visibly preserve van Elst in citation/reference; current three-page inspection and supported draft promotion passed. The original failed draft and uncertain sender notification remain history. No new material thread exists, and this finding does not grant original013 scientific acceptance.'
}]
request = keep('pilot-stage012-manager-assessment-request-round3.json',
               {'subtask': 'PILOT-DELIVERY', 'assessments': assessment_rows})
assessment = collab('G5-POLICY-PILOT-DELIVERY', 'assess',
                    extra=('--payload-file', request['path']))
assert assessment['eligible'] and not assessment['pending']
keep('pilot-stage012-manager-assessment-round3.json', assessment)
snapshot_request = keep('pilot-stage012-manager-snapshot-request-round3.json', {
    'operation_id': 'pilot_stage012_r3_manager',
    'selected_ids': [item['message']['message_id']], 'assessments': assessment_rows,
})
snapshot = collab('G5-POLICY-PILOT-DELIVERY', 'snapshot',
                  extra=('--payload-file', snapshot_request['path']))
keep('pilot-stage012-manager-snapshot-round3.json', snapshot)
assert set(snapshot) == {'path', 'sha256'} and ref(snapshot['path']) == snapshot
snapshot_ref = snapshot
for label, identity, assignment, source in [
    ('pilot-stage012-r3-snapshot', 'G5-PILOT-DELIVERY-STAGE012-R3-SNAPSHOT', 'MANAGER-G5', snapshot_ref),
    ('pilot-stage012-r3-artifact', 'G5-PILOT-DELIVERY-STAGE012-R3', 'G5-PILOT-DELIVERY', handoff),
]:
    request = keep(label + '-request.json', {
        'label': label, 'kind': 'artifact.register',
        'data': {'artifact_id': identity, 'assignment_id': assignment, 'source_path': source['path']},
        'summary': 'Register exact inspected original012 round3 stage evidence with current board disposition.',
        'evidence': [inspection['path'] + ' SHA256 ' + inspection['sha256'],
                     'Actual stage writer ece1f8 exited 0; same native remains live waiting with writes stopped.'],
        'current_summary': 'Original012 source/correspondence and current draft handoff inspected; scientific013 remains pending its original plan transition.',
        'next_step': 'Record original012 criterion evidence and completion, activate013, then issue the same owner a fresh stage release.'
    })
    result = subprocess.run([PYTHON, '-B', '-u', str(BASE / 'native_reader_event.py'),
                             str(ROOT / request['path'])], cwd=ROOT)
    assert result.returncode == 0
print(json.dumps({'revision': state()['revision'], 'handoff': handoff,
                  'assessment': ref(BASE / 'pilot-stage012-manager-assessment-round3.json'),
                  'snapshot': snapshot_ref}), flush=True)
