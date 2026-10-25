"""Verify unchanged original011 implementation after current dependency refresh."""
from team import *

w = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE-DELIVERY/round4/'
r = json.loads((ROOT / (w + 'result-round4.json')).read_text())
ir = ref(str((BASE / 'native-delivery-round4-inspection.json').relative_to(ROOT)))
assert state()['revision'] == 550
assert state()['orchestration']['assignments']['G5-NATIVE-DELIVERY']['state'] == 'completed'
assert json.loads((ROOT / ir['path']).read_text())['status'] == 'passed'
d = json.loads((BASE / 'native-delivery-round4-manager-digest.json').read_text())
assert d['remaining'] == 0 and d['total'] == len(d['items']) == 5
for item in d['items']:
    assert ref(item['source']['path']) == item['source']
    assert json.loads((ROOT / item['source']['path']).read_text())['payload'] == item['message']
snapshot = collab('G5-POLICY-NATIVE-DELIVERY', 'snapshot', {
    'operation_id': 'native_delivery_final_review04',
    'selected_ids': [x['message']['message_id'] for x in d['items']]})
save('native-delivery-round4-snapshot-receipt.json', snapshot)
sp = str((BASE / 'boards/NATIVE-DELIVERY/collaboration/snapshots/native_delivery_final_review04.json').relative_to(ROOT))
event('artifact.register', {'artifact_id': 'G5-NATIVE-DELIVERY-R4-RESULT', 'assignment_id': 'G5-NATIVE-DELIVERY', 'source_path': w + 'result-round4.json'})
event('artifact.register', {'artifact_id': 'G5-NATIVE-DELIVERY-R4-SNAPSHOT', 'assignment_id': 'MANAGER-G5', 'source_path': sp})
checks = [ir, r['current_check']['report'], r['current_check']['script'], r['preservation'], r['applicability_note']]
event('result.record', {'result_id': 'G5-RESULT-NATIVE-DELIVERY-R4', 'assignment_id': 'G5-NATIVE-DELIVERY',
    'acceptance_id': None, 'baseline': r['baseline']['sha256'], 'round': 4,
    'artifact_ids': ['G5-NATIVE-DELIVERY-R4-RESULT'],
    'changes': r['performed_original_implementation_refs'], 'checks': checks,
    'limitations': r['limitations'] + ['Changes identifies the unchanged original implementation by this owner; round4 made zero new product modifications.']})
criteria = [{'criterion': x['requirement'], 'evidence': x['current_applicability'] +
    ' Manager inspected complete current handoff/script/applicability, rehashed104 distinct exact refs, and confirmed all four original criteria retain current evidence. Own admission and retained distinct-consumer freshness passed with native/process calls forbidden. Existing19 lifecycle tests and actual10054ms all-page-reviewed local engineering draft remain correctly attributed; no native/test/build repetition or scientific/corpus claim.'} for x in r['criteria']]
event('subtask.verify', {'subtask_id': 'NATIVE-DELIVERY', 'baseline': r['baseline']['sha256'], 'round': 4,
    'result_id': 'G5-RESULT-NATIVE-DELIVERY-R4', 'acceptance_id': None,
    'artifacts': ['G5-NATIVE-DELIVERY-R4-RESULT', 'G5-NATIVE-DELIVERY-R4-SNAPSHOT'],
    'criteria': criteria, 'inspection': [*checks, ref(w + 'result-round4.json'), ref(sp)]})
rows = []
for item in d['items']:
    for target in item['message']['targets'] or [None]:
        rows.append({'message_id': item['message']['message_id'], 'target': target, 'disposition': 'addressed',
            'owner': 'MANAGER-G5', 'decision_kind': 'verification', 'decision_id': 'NATIVE-DELIVERY',
            'evidence': [ir], 'reason': 'Original implementation remains current. Shared repairs were properly adopted; distinct engineering delivery/promotion/all-page evidence and retained lifecycle tests are applicable. R7 affects formal target evidence separately; scientific/corpus gates remain pending.'})
assessment = collab('G5-POLICY-NATIVE-DELIVERY', 'assess', {'subtask': 'NATIVE-DELIVERY', 'assessments': rows})
p = save('native-delivery-round4-manager-assessment.json', assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision': state()['revision'], 'inspection': ir, 'assessment': ref(p), 'messages': len(d['items']), 'targets': len(rows), 'eligible': True}), flush=True)
