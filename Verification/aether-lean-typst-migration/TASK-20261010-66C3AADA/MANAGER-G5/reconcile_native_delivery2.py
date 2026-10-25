"""Verify original011 implementation from terminal exact current owner evidence."""
from team import *

w = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE-DELIVERY/'
r = json.loads((ROOT / (w + 'result-round2.json')).read_text())
preservation = json.loads((ROOT / r['preservation']['path']).read_text())
inspection = ref(str((BASE / 'native-delivery-round2-inspection.json').relative_to(ROOT)))
assert json.loads((ROOT / inspection['path']).read_text())['status'] == 'passed'
assert state()['revision'] == 474
assert state()['orchestration']['assignments']['G5-NATIVE-DELIVERY']['state'] == 'completed'
digest = collab('G5-POLICY-NATIVE-DELIVERY', 'digest', extra=['--items', '8'])
save('native-delivery-round2-final-manager-digest.json', digest)
assert digest['total'] == 2 and digest['remaining'] == 0
items = digest['items']
for item in items:
    assert ref(item['source']['path']) == item['source']
snapshot = collab('G5-POLICY-NATIVE-DELIVERY', 'snapshot', {
    'operation_id': 'native_delivery_final_review02',
    'selected_ids': [x['message']['message_id'] for x in items]})
save('native-delivery-round2-snapshot-receipt.json', snapshot)
snapshot_path = str((BASE / 'boards/NATIVE-DELIVERY/collaboration/snapshots/native_delivery_final_review02.json').relative_to(ROOT))
event('artifact.register', {'artifact_id': 'G5-NATIVE-DELIVERY-R2-RESULT',
    'assignment_id': 'G5-NATIVE-DELIVERY', 'source_path': w + 'result-round2.json'})
event('artifact.register', {'artifact_id': 'G5-NATIVE-DELIVERY-R2-REVIEW-SNAPSHOT',
    'assignment_id': 'MANAGER-G5', 'source_path': snapshot_path})
checks = [r['verification'][key] for key in ['focused', 'pure_current_runtime', 'pdf_qualification', 'actual_label_query']]
checks += [r['preservation'], r['guide'], inspection]
changes = r['changed_product_files'] + preservation['profile_files']
event('result.record', {'result_id': 'G5-RESULT-NATIVE-DELIVERY-R2', 'assignment_id': 'G5-NATIVE-DELIVERY',
    'acceptance_id': None, 'baseline': r['baseline'], 'round': 2,
    'artifact_ids': ['G5-NATIVE-DELIVERY-R2-RESULT'], 'changes': changes, 'checks': checks,
    'limitations': r['limits']})
criteria = [{'criterion': row['criterion'], 'evidence': row['evidence'] +
    ' Manager read complete final source/guide/test/schema implementation, independently checked114 current references and both preserved authorized preimages, all46 changed live files within250000 bytes, and reopened actual label-query context with native execution forbidden. Nineteen current focused tests and genuine current PDF qualification pass. This verifies original011 engineering implementation; actual scientific pilot, citation/layout review and nine-document production/publication remain original later units.'}
    for row in r['criteria']]
assert [x['criterion'] for x in criteria] == state()['orchestration']['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
event('subtask.verify', {'subtask_id': 'NATIVE-DELIVERY', 'baseline': r['baseline'], 'round': 2,
    'result_id': 'G5-RESULT-NATIVE-DELIVERY-R2', 'acceptance_id': None,
    'artifacts': ['G5-NATIVE-DELIVERY-R2-RESULT', 'G5-NATIVE-DELIVERY-R2-REVIEW-SNAPSHOT'],
    'criteria': criteria, 'inspection': [inspection, ref(w + 'result-round2.json'), ref(snapshot_path), *checks[:-1]]})
assessments = []
for item in items:
    message = item['message']
    reason = ('Exact supervisor staging was adopted by existing native owner and genuinely requalified/verified469. Current011 now consumes that unchanged helper with separately qualified PDF route; staged history remains preserved.'
        if message['message_id'].endswith('supervisor_extraction_proposal') else
        'Current011 source and all four criteria verified against exact final evidence,19 focused guards, genuine PDF qualification and pure context reads. Draft flow, accepted semantics and later scientific/pilot/publication limits remain explicit.')
    for target in message['targets'] or [None]:
        assessments.append({'message_id': message['message_id'], 'target': target, 'disposition': 'addressed',
            'owner': 'MANAGER-G5', 'decision_kind': 'verification', 'decision_id': 'NATIVE-DELIVERY',
            'evidence': [inspection], 'reason': reason})
assessment = collab('G5-POLICY-NATIVE-DELIVERY', 'assess', {'subtask': 'NATIVE-DELIVERY', 'assessments': assessments})
path = save('native-delivery-round2-manager-assessment.json', assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision': state()['revision'], 'messages': len(items), 'targets': len(assessments),
    'inspection': inspection, 'assessment': ref(path), 'eligible': assessment['eligible']}))
