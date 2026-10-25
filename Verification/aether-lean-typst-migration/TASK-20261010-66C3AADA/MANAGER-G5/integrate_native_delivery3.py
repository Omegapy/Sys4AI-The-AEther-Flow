"""Manager integration of original011 with separately owned repair and consumer."""
from team import *

v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
w = v + 'work/G5-NATIVE-DELIVERY/'
old = json.loads((ROOT / (w + 'result-round2.json')).read_text())
stage = json.loads((ROOT / (w + 'round3/result-round3.json')).read_text())
consumer = json.loads((ROOT / (v + 'work/G5-DELIVERY-CHECK/result.json')).read_text())
preserved = json.loads((ROOT / old['preservation']['path']).read_text())
adoption = json.loads((BASE / 'traversal-owner-adoption-v1/adoption.json').read_text())
s = state()
assert s['revision'] == 529
a = s['orchestration']['assignments']['G5-NATIVE-DELIVERY']
assert a['state'] == 'completed' and a['round'] == 3
assert s['orchestration']['subtasks']['DELIVERY-CHECK']['verified'][-1]['result_id'] == 'G5-RESULT-DELIVERY-CHECK'
assert json.loads((BASE / 'delivery-check-manager-assessment.json').read_text())['eligible']
current_refs = old['changed_product_files'] + preserved['profile_files'] + adoption['postimages_and_receipts']
current_refs += [old['verification'][x] for x in ['focused', 'pure_current_runtime', 'pdf_qualification', 'actual_label_query']]
current_refs += [stage['staged_change']['candidate'], *stage['verification']['reports']]
for item in current_refs:
    assert ref(item['path']) == item, item['path']
for item in json.loads((BASE / 'inputs-G5-NATIVE-DELIVERY-round3.json').read_text())['selected_inputs']:
    assert ref(item['path']) == item, item['path']
inspection = ref(save('native-delivery-round3-integration-inspection.json', {
    'status': 'passed_original011_engineering_integration',
    'producer_stage': ref(w + 'round3/result-round3.json'),
    'retained_original_implementation': ref(w + 'result-round2.json'),
    'proper_owner_adoption': ref(v + 'MANAGER-G5/traversal-owner-adoption-v1/adoption.json'),
    'independent_consumer': ref(v + 'work/G5-DELIVERY-CHECK/result.json'),
    'consumer_inspection': ref(v + 'MANAGER-G5/delivery-check-manager-inspection.json'),
    'pure_current_reader': ref(v + 'MANAGER-G5/delivery-check-current-reader.json'),
    'current_refs_rehashed': current_refs,
    'attribution': 'G5-NATIVE-DELIVERY authored unchanged original011 implementation and staged measured shared correction. Root adopted helper through normal Director owner; manager adopted exact companions/renewal. Distinct G5-DELIVERY-CHECK performed actual new delivery and promotion. Manager alone integrates and verifies; old handoffs remain immutable historical statements.',
    'findings': [
        'Measured repeated current_subtask traversal dominated host admission. Exact success-only traversal-local correction preserves all54 existing bodies, cycle/failure handling and fresh independent reads;52 full-module and focused invalidation tests passed before owner adoption.',
        'Actual separate consumer current admission0.23495675s and whole document10054ms under unchanged300000ms. Three qualified native phases passed/reaped/known terminal. Exact candidate PDF and every rendered page reviewed; normal local draft promotion/current pointer and native-forbidden freshness passed.',
        'Original delivery source/schema/tests/profile and all29 selected round3 inputs remain exact. Retained19 lifecycle checks remain applicable; no boundary qualification or successful native delivery repeated.',
        'No clock reset, phase exclusion, cap increase, own-writable qualification consumption, weakened source/accounting/recovery semantics or candidate science reads.'],
    'limits': ['Engineering implementation and local research_draft only. Original009 scientific candidates still need their own complete PDFs/reviews; B formal name representation defect remains separate.',
        'Original pilot/native-YAML bibliography, scientific acceptance, nine-document publication and final calibration remain later original units. The preserved engineering BibTeX1997 punctuation is an explicit editorial limitation.',
        'Guard/helper/setup receipt maintenance deltas remain pending existing setup-owner reconciliation; no setup-qualified claim.']
}))
digest = json.loads((BASE / 'native-delivery-round3-manager-digest.json').read_text())
sp = str((BASE / 'boards/NATIVE-DELIVERY/collaboration/snapshots/native_delivery_final_review03.json').relative_to(ROOT))
assert artifact_ref('G5-NATIVE-DELIVERY-R3-INTEGRATION')['sha256'] == inspection['sha256']
checks = [inspection, ref(w + 'round3/result-round3.json'), ref(w + 'result-round2.json'),
    ref(v + 'MANAGER-G5/traversal-owner-adoption-v1/adoption.json'),
    ref(v + 'MANAGER-G5/delivery-check-manager-inspection.json'),
    ref(v + 'MANAGER-G5/delivery-check-current-reader.json'),
    *[old['verification'][x] for x in ['focused', 'pure_current_runtime', 'pdf_qualification', 'actual_label_query']]]
assert s['orchestration']['results']['G5-RESULT-NATIVE-DELIVERY-R3']['baseline'] == a['baseline']
criteria = [{'criterion': x['criterion'], 'evidence': x['evidence'] +
    ' Current manager integration verifies unchanged original source/schema/profile and retained19 lifecycle checks. Measured shared-owner correction is coherently adopted; distinct consumer completes actual compile/query/PDF in10054ms, all-page review and normal local draft promotion, with zero-native-call current reader. No scientific/corpus or canonical publication claim.'} for x in old['criteria']]
assert [x['criterion'] for x in criteria] == s['orchestration']['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
event('subtask.verify', {'subtask_id': 'NATIVE-DELIVERY', 'baseline': a['baseline'], 'round': 3,
    'result_id': 'G5-RESULT-NATIVE-DELIVERY-R3', 'acceptance_id': None,
    'artifacts': ['G5-NATIVE-DELIVERY-R3-STAGING', 'G5-NATIVE-DELIVERY-R2-RESULT', 'G5-NATIVE-DELIVERY-R3-INTEGRATION', 'G5-NATIVE-DELIVERY-R3-SNAPSHOT', 'G5-DELIVERY-CHECK-RESULT'],
    'criteria': criteria, 'inspection': checks + [ref(sp)]})
rows = []
for item in digest['items']:
    for target in item['message']['targets'] or [None]:
        rows.append({'message_id': item['message']['message_id'], 'target': target, 'disposition': 'addressed',
            'owner': 'MANAGER-G5', 'decision_kind': 'verification', 'decision_id': 'NATIVE-DELIVERY',
            'evidence': [inspection], 'reason': 'Exact original implementation retained; shared correction properly adopted and distinct actual engineering delivery/promotion/all-page validation verified. Scientific/corpus gates remain separate.'})
assessment = collab('G5-POLICY-NATIVE-DELIVERY', 'assess', {'subtask': 'NATIVE-DELIVERY', 'assessments': rows})
save('native-delivery-round3-manager-assessment.json', assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision': state()['revision'], 'inspection': inspection, 'eligible': True}), flush=True)
