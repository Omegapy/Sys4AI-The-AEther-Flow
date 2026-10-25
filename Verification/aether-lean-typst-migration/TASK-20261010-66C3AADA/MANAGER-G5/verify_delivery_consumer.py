"""Inspect and verify the terminal independent engineering consumer."""
from team import *

w = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-DELIVERY-CHECK/'
rr = ref(w + 'result.json')
assert rr['sha256'] == '67da94b92f5a83f3dd801295f98dba3a2f27a74fa28a51c495ac7696accd39ba'
r = json.loads((ROOT / rr['path']).read_text())
refs = {}
def visit(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            refs[value['path']] = value['sha256']
        for item in value.values(): visit(item)
    elif isinstance(value, list):
        for item in value: visit(item)
visit(r)
for path, digest in refs.items(): assert ref(path)['sha256'] == digest, path
selected = json.loads((BASE / 'inputs-G5-DELIVERY-CHECK.json').read_text())['selected_inputs']
for item in selected: assert ref(item['path']) == item
reader = ref(str((BASE / 'delivery-check-current-reader.json').relative_to(ROOT)))
checked = json.loads((ROOT / reader['path']).read_text())
assert checked['status'] == 'passed' and checked['native_calls'] == 0
assert r['timings']['document_total_milliseconds'] == 10054
assert r['terminal_state']['native_calls'] == 3 and not r['terminal_state']['remaining_processes']
for run in r['timings']['native_runs']:
    assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped']
    assert run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['errors']
    assert not run['remaining_processes'] and run['stderr_bytes'] == 0
inspection = ref(save('delivery-check-manager-inspection.json', {
    'status': 'passed_engineering_scope', 'result': rr, 'direct_refs_rehashed': len(refs),
    'bytes_rehashed': sum((ROOT / p).stat().st_size for p in refs), 'selected_inputs_unchanged': len(selected),
    'pure_current_reader': reader,
    'observations': ['Actual own admission0.23495675s and10054ms whole document under unchanged300000ms; build31.5205s and promotion20.0009s are distinct wrapper times.',
        'All three exact qualified native compile/query/PDF observations passed, reaped and known terminal; one unique runtime label, actual candidate PDF and one rendered page.',
        'Manager directly viewed entire actual PDF-rendered page; root independently confirmed same PDF/page hashes and full-page legibility. Source-preserved1997 punctuation remains a documented engineering limitation.',
        'Normal local research_draft promotion and current pointer are exact. Public freshness reader passed with all native launch paths prohibited, zero calls. No science/corpus acceptance.',
        'Two preparation/notification errors were preserved; no native retry, code/profile/qualification changes or sealed candidate reads occurred.'],
    'limits': r['limitations']}))
if state()['orchestration']['assignments']['G5-DELIVERY-CHECK']['state'] != 'completed':
    event('assignment.observe', {'assignment_id': 'G5-DELIVERY-CHECK', 'receipt': {
        'tool': 'collaboration.list_agents', 'result': {'agents': [
            {'agent_name': '/root/migration_manager_g5/delivery_consumer', 'agent_status': 'completed'}]}}, 'changes': [rr]})
if 'G5-DELIVERY-CHECK-RESULT' not in state()['orchestration']['artifacts']:
    event('artifact.register', {'artifact_id': 'G5-DELIVERY-CHECK-RESULT', 'assignment_id': 'G5-DELIVERY-CHECK', 'source_path': rr['path']})
else:
    assert artifact_ref('G5-DELIVERY-CHECK-RESULT')['sha256'] == rr['sha256']
digest = collab('G5-POLICY-DELIVERY-CHECK', 'digest', extra=['--items', '8'])
save('delivery-check-manager-digest.json', digest)
assert digest['remaining'] == 0
for item in digest['items']:
    assert ref(item['source']['path']) == item['source']
    collab('G5-POLICY-DELIVERY-CHECK', 'acknowledge', {'operation_id': 'delivery_check_manager_read1',
        'mid': item['message']['message_id'], 'state': 'acknowledged', 'recipient': 'MANAGER-G5',
        'evidence': 'Actual notice received and complete exact message/result/current record inspected. Direct current-reader and all-page engineering review passed; canonical engineering verification follows, no scientific acceptance.'})
snapshot = collab('G5-POLICY-DELIVERY-CHECK', 'snapshot', {'operation_id': 'delivery_check_final_review1',
    'selected_ids': [x['message']['message_id'] for x in digest['items']]})
save('delivery-check-snapshot-receipt.json', snapshot)
sp = str((BASE / 'boards/DELIVERY-CHECK/collaboration/snapshots/delivery_check_final_review1.json').relative_to(ROOT))
event('artifact.register', {'artifact_id': 'G5-DELIVERY-CHECK-SNAPSHOT', 'assignment_id': 'MANAGER-G5', 'source_path': sp})
a = state()['orchestration']['assignments']['G5-DELIVERY-CHECK']
checks = [inspection, reader, r['admission'], r['qualification_write_separation'], r['build'],
          r['layout_review'], r['promotion'], r['retained_accounting'], r['source_preservation']]
event('result.record', {'result_id': 'G5-RESULT-DELIVERY-CHECK', 'assignment_id': 'G5-DELIVERY-CHECK',
    'acceptance_id': None, 'baseline': a['baseline'], 'round': a['round'],
    'artifact_ids': ['G5-DELIVERY-CHECK-RESULT'],
    'changes': [r['manifest'], r['composition'], r['pdf'], r['accepted_local_draft_record']],
    'checks': checks, 'limitations': r['limitations']})
criteria = state()['orchestration']['subtasks']['DELIVERY-CHECK']['baseline']['criteria']
evidence = [
    'Actual0.23495675s own current admission passed under installed45584137 and distinct qualified consumer. Actual reserved grants exclude all47 directly inspected profile/qualification/owner references; all24 selected inputs remain exact.',
    'One genuine installed build completed all qualified compile/query/PDF phases with empty errors/stderr and all processes reaped/known terminal. Exact unique label,10054ms whole-document limit usage and2146358/134217728 retained bytes independently inspected; current reader passes with native calls forbidden.',
    'The actual one-page PDF and its directly rendered PNG were viewed by worker, manager and root. Native local draft promotion/current pointer and exact all-page review pass; operational/nonaccepted status and preserved1997 punctuation remain explicit. Scientific candidates stayed sealed and no corpus publication occurred.']
event('subtask.verify', {'subtask_id': 'DELIVERY-CHECK', 'baseline': a['baseline'], 'round': a['round'],
    'result_id': 'G5-RESULT-DELIVERY-CHECK', 'acceptance_id': None,
    'artifacts': ['G5-DELIVERY-CHECK-RESULT', 'G5-DELIVERY-CHECK-SNAPSHOT'],
    'criteria': [{'criterion': c, 'evidence': e} for c, e in zip(criteria, evidence)],
    'inspection': [inspection, reader, rr, ref(sp)]})
rows = []
for item in digest['items']:
    for target in item['message']['targets'] or [None]:
        rows.append({'message_id': item['message']['message_id'], 'target': target,
            'disposition': 'addressed', 'owner': 'MANAGER-G5', 'decision_kind': 'verification',
            'decision_id': 'DELIVERY-CHECK', 'evidence': [inspection],
            'reason': 'Actual independent engineering pipeline and all-page local draft verified; scientific/corpus scope remains excluded.'})
assessment = collab('G5-POLICY-DELIVERY-CHECK', 'assess', {'subtask': 'DELIVERY-CHECK', 'assessments': rows})
save('delivery-check-manager-assessment.json', assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision': state()['revision'], 'inspection': inspection, 'eligible': True}), flush=True)
