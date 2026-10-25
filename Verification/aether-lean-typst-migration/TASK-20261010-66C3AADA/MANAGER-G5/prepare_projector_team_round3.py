"""Rebind the original sealed pilot team after exact operational repairs."""
from team import *
s = state(); assert s['revision'] == 559 and s['orchestration']['stage'] == 'active'
assert s['orchestration']['subtasks']['PROJECTOR-TARGETS']['verified'][-1]['result_id'] == 'G5-RESULT-PROJECTOR-TARGETS-R6'
assert s['orchestration']['subtasks']['NATIVE-DELIVERY']['verified'][-1]['result_id'] == 'G5-RESULT-NATIVE-DELIVERY-R4'
for name in ['projector-targets-round6-manager-assessment.json', 'native-delivery-round4-manager-assessment.json']:
    assert json.loads((BASE / name).read_text())['eligible']
for aid in ['G5-PROJECTOR-A', 'G5-PROJECTOR-B']: assert s['orchestration']['assignments'][aid]['state'] == 'completed'
old = s['orchestration']['subtasks']['PROJECTOR']; assert old['round'] == 2 and not old['verified']
adoption = json.loads((BASE / 'projector-target-adoption-round6.json').read_text())
unit = copy.deepcopy(json.loads((BASE / 'projector-source-context.json').read_text())['original_unit'])
plan = json.loads((ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_text())
live = next(t for t in plan['tasks'] if t['task_id'] == 'TASK-009')
assert plan['revision'] == 161 and live['status'] == 'in_progress'
assert unit['acceptance_criteria'] == live['acceptance_criteria'] == old['baseline']['criteria']
unit.update(dependencies=live['dependencies'], phase_id=live['phase_id'], pause_reason=None, status='in_progress')
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
selected = [artifact_ref(i) for i in ['G5-NATIVE-R7-RESULT', 'G5-PROJECTOR-TARGETS-R6-RESULT', 'G5-IF-PROPOSAL', 'G5-RECORDS-RESULT', 'G5-NATIVE-DELIVERY-R4-RESULT', 'G5-SEQUENCING-ADOPTION']]
selected += [adoption[k] for k in ['trust_review', 'axiom_policy', 'frozen_target', 'target_approval', 'environment', 'native_inventory', 'trusted_template_export', 'shared_compile', 'shared_definition']]
selected += [ref(v + 'MANAGER-G5/' + n) for n in ['projector-source-context.json', 'projector-target-adoption-round6.json', 'projector-targets-final-inspection-round6.json', 'projector-targets-round6-manager-assessment.json', 'projector-team-instructions-round3.md', 'native-delivery-round4-inspection.json', 'native-delivery-round4-manager-assessment.json']]
selected += [ref(v + 'work/' + n) for n in ['G5-NATIVE/producer-guide.md', 'G5-NATIVE/guide-round5.md', 'G5-NATIVE/guide-round7.md', 'G5-NATIVE/import-qualification-r7.json', 'RECORDS/producer-interfaces-v2.md', 'G5-NATIVE-DELIVERY/guide-round2.md', 'G5-NATIVE-DELIVERY/round4/pure-current-check.json']]
selected += [ref(n) for n in ['tools/physics/formal_check.py', 'tools/physics/run_confined.py', 'tools/physics/source_records.py', 'tools/physics/records_v2.py', 'tools/physics/schema/formal-runtime-v1.json', 'tools/physics/build.py', 'tools/physics/native_delivery.py', 'tools/physics/native_pdf.py', 'tools/physics/schema/native-delivery-v1.json', 'tools/physics/schema/artifact-manifest-v2.json', 'control_records/physics/native-delivery-profiles/delivery-r2.json']]
selected += json.loads((ROOT / (v + 'work/G5-PUBLICATION-INPUTS/result.json')).read_text())['changes']
for r in selected: assert ref(r['path']) == r
packet = save('inputs-G5-PROJECTOR-round3.json', {'original_unit': unit, 'selected_inputs': selected,
    'target_approval': adoption['target_approval'], 'frozen_target': adoption['frozen_target'],
    'instructions': (BASE / 'projector-team-instructions-round3.md').read_text(),
    'scope': 'Complete original009 unchanged three criteria and six-slot team. Current R6 target graph and R7 canonical Name interface with verified delivery-r2; actual scientific proof/model/review, restored-between negatives and measured final calibration remain required.',
    'history': 'Both original solver partials remain sealed and immutable. Same identities may reuse their own unchanged source/reasoning and only genuinely current-valid execution leaves; affected exports and draft PDFs require current actual evidence. No sibling body or verdict was read.'})
bl = copy.deepcopy(old['baseline'])
bl['inputs'] = [ref(packet) if x['path'].endswith('inputs-G5-PROJECTOR-round2.json') else x for x in bl['inputs']]
assert len(bl['slots']) == 6 and bl['category'] == 'extra-complex' and 'NATIVE-DELIVERY' in bl['dependencies']
event('subtask.revise', {'subtask_id': 'PROJECTOR', 'baseline': bl, 'reason': 'Actual delivery timing and canonical Name request defects repaired and verified by existing owners; independent R6 targets genuinely approved. Refresh identical operative inputs for the same sealed solver identities, preserving all original scientific criteria, distinct six-role team and failures.'})
cat = json.loads((BASE / 'catalog-projector-round3.json').read_text())
for aid in ['G5-PROJECTOR-A', 'G5-PROJECTOR-B']:
    a = s['orchestration']['assignments'][aid]; contract = json.loads((BASE / ('contract-' + aid + '-round2.json')).read_text())
    role = copy.deepcopy(a['role']); role['catalog'] = ref(str((BASE / 'catalog-projector-round3.json').relative_to(ROOT)))
    rr = next(x for x in cat['valid_roles'] if x['name'] == role['name'])
    assert rr['agents_sha256'] == role['agents_sha256'] and rr['role_sha256'] == role['role_sha256']
    suffix = contract['instructions'][contract['instructions'].index('Function boundary:'):]
    contract.update(role=role, baseline=baseline_ref('PROJECTOR'), inputs=bl['inputs'],
        instructions=(BASE / 'projector-team-instructions-round3.md').read_text() + '\n' + suffix.replace('Package candidate.json', 'Package candidate-round3.json').replace('candidate.json path/hash', 'candidate-round3.json path/hash'))
    cp = save('contract-' + aid + '-round3.json', contract)
    runtime = copy.deepcopy(a['runtime']); runtime['available_slots'] = 2
    runtime['evidence'] = [ref(save('native-' + aid + '-round3.json', {
        'observation': 'Original A/B actual completed observations505/506 are retained; neither has been awakened. Actual list_agents confirms current delivery and target owners completed; root/manager running, two of four slots available.',
        'inheritance': 'Same native identity, exact original inherited model and effort, no override/configuration change.',
        'isolation': 'No sealed solver body or reviewer verdict has entered shared history. Same solver continues only its own prior draft under identical current common inputs.'}))]
    payload = {'assignment_id': aid, 'role': role, 'fit': a['fit'], 'runtime': runtime,
        'context': [baseline_ref('PROJECTOR'), *bl['inputs'], ref(cp)],
        'reason': 'Same sealed initial solver after exact operational repairs; identical common packet and unchanged original full scientific scope.'}
    save('inputs-handoff-' + aid + '-round3-pending.json', payload)
    print(json.dumps({'assignment': aid, 'contract': ref(cp), 'packet': ref(packet), 'baseline': baseline_ref('PROJECTOR')}), flush=True)
