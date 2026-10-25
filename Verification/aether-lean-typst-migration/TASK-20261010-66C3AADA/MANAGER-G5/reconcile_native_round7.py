"""Verify terminal exact native name repair and all current board dispositions."""
from team import *

w = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE/'
r = json.loads((ROOT / (w + 'result-round7.json')).read_text())
ir = ref(str((BASE / 'native-round7-inspection.json').relative_to(ROOT)))
assert state()['revision'] == 538
assert state()['orchestration']['assignments']['G5-NATIVE']['state'] == 'completed'
assert json.loads((ROOT / ir['path']).read_text())['status'] == 'passed'
pages = json.loads((BASE / 'native-round7-manager-digest-pages.json').read_text())
assert pages[-1]['remaining'] == 0 and len(set(p['checkpoint'] for p in pages)) == 1
items = [x for p in pages for x in p['items']]
for item in items:
    assert ref(item['source']['path']) == item['source']
    # Reopen complete exact message bytes, not only digest previews.
    message = json.loads((ROOT / item['source']['path']).read_text())
    assert message['payload'] == item['message']
snapshot = collab('G5-POLICY-NATIVE-TRUST', 'snapshot', {
    'operation_id': 'native_final_review07', 'selected_ids': [x['message']['message_id'] for x in items]})
save('native-round7-snapshot-receipt.json', snapshot)
sp = str((BASE / 'boards/NATIVE-TRUST/collaboration/snapshots/native_final_review07.json').relative_to(ROOT))
event('artifact.register', {'artifact_id': 'G5-NATIVE-R7-RESULT', 'assignment_id': 'G5-NATIVE', 'source_path': w + 'result-round7.json'})
event('artifact.register', {'artifact_id': 'G5-NATIVE-R7-REVIEW-SNAPSHOT', 'assignment_id': 'MANAGER-G5', 'source_path': sp})
event('result.record', {'result_id': 'G5-RESULT-NATIVE-R7', 'assignment_id': 'G5-NATIVE', 'acceptance_id': None,
    'baseline': r['baseline']['sha256'], 'round': 7, 'artifact_ids': ['G5-NATIVE-R7-RESULT'],
    'changes': r['changes'], 'checks': r['checks'] + [ir], 'limitations': r['limits']})
criteria = [{'criterion': x['requirement'], 'evidence': x['observation'] +
    ' Manager independently inspected complete exact final source/result/guide/harnesses,71 direct and91 preserved references, six actual known-terminal observations, exact adopted3-file diff and19 unchanged profiles. Root independently reopened current raw/import/replay validators with native calls forbidden. This is bounded framework verification; affected target/manager graph and original009 independent qualified scientific gates remain outstanding.'} for x in r['criteria']]
event('subtask.verify', {'subtask_id': 'NATIVE-TRUST', 'baseline': r['baseline']['sha256'], 'round': 7,
    'result_id': 'G5-RESULT-NATIVE-R7', 'acceptance_id': None,
    'artifacts': ['G5-NATIVE-R7-RESULT', 'G5-NATIVE-R7-REVIEW-SNAPSHOT'],
    'criteria': criteria, 'inspection': [ir, ref(w + 'result-round7.json'), ref(sp), *r['checks']]})
rows = []
for item in items:
    message = item['message']
    for target in message['targets'] or [None]:
        rows.append({'message_id': message['message_id'], 'target': target, 'disposition': 'addressed',
            'owner': 'MANAGER-G5', 'decision_kind': 'verification', 'decision_id': 'NATIVE-TRUST',
            'evidence': [ir], 'reason': 'Current exact name correction/import evidence verified; prior resolved engineering findings retain their documented scope. Old exporter/adapter graph is historical; proper target refresh and original009 scientific gates remain pending.'})
assessment = collab('G5-POLICY-NATIVE-TRUST', 'assess', {'subtask': 'NATIVE-TRUST', 'assessments': rows})
save('native-round7-manager-assessment.json', assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision': state()['revision'], 'inspection': ir, 'messages': len(items),
    'targets': len(rows), 'assessment': ref(str((BASE / 'native-round7-manager-assessment.json').relative_to(ROOT))), 'eligible': True}), flush=True)
