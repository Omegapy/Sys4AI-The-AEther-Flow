"""Conditional evidence preparation only; no canonical event or native launch."""
from team import *

SID = 'CORPUS-INVENTORY'
s = state()
o = s['orchestration']
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
st = o['subtasks'][SID]
assert st['round'] == 1 and st['baseline']['category'] == 'extra-complex'
assert len(st['baseline']['criteria']) == 3 and len(st['baseline']['slots']) == 6
for aid, a in o['assignments'].items():
    if a['subtask_id'] in (SID, 'PILOT-DELIVERY'):
        assert a['state'] == 'completed', (aid, a['state'])
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
pilot = owner.verified_current(o, 'PILOT-DELIVERY', s, ROOT, TASKDIR)
projector = owner.verified_current(o, 'PROJECTOR', s, ROOT, TASKDIR)
assert len(pilot['criteria']) == 6 and len(projector['criteria']) == 3
assert o['subtasks']['PILOT-DELIVERY']['round'] == 3
assert o['subtasks']['PROJECTOR']['round'] == 6
plan_path = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan = json.loads(plan_path.read_bytes())
units = {x['task_id']: x for x in plan['tasks']}
assert plan['status'] == 'in_progress'
assert len(plan['requirements']) == 33 and len(units) == 34
assert units['TASK-012']['status'] == units['TASK-013']['status'] == 'completed'
assert units['TASK-014']['status'] == 'in_progress'
assert units['TASK-014']['acceptance_criteria'] == st['baseline']['criteria']

def keep(name, value):
    p = BASE / name
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(p)

instructions = ref(BASE / 'corpus-inventory-round2-instructions-preparation.md')
assert instructions['sha256'] == '3928a63bde89c6a402bd7217532e749e9faf9acc2ca05b5a4c573dc41f03987e'
old_packet_ref = ref(BASE / 'inputs-G5-CORPUS.json')
assert old_packet_ref['sha256'] == '00bf486c2b1ceeb5a1ae77304a847d599cc9d0fa8609d10b2c54893fbd59f10e'
old = json.loads((ROOT / old_packet_ref['path']).read_bytes())
assert old['original_unit']['acceptance_criteria'] == units['TASK-014']['acceptance_criteria']
assert old['original_unit']['verification_steps'] == units['TASK-014']['verification_steps']
navigation = json.loads((ROOT / old['source_navigation']['path']).read_bytes())
refs = {}
def collect(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            refs[(value['path'], value['sha256'])] = value
        else:
            for item in value.values():
                collect(item)
    elif isinstance(value, list):
        for item in value:
            collect(item)
collect(navigation)
for r in refs.values():
    assert ref(r['path']) == r, r

map_ref = ref('Research/lean-migration-map.json')
assert map_ref['sha256'] == 'a1a65a952063f63aeb4b54cca69ab4c78a544d0846b04e64cf790ca46a05dd5a'
map_bytes = (ROOT / map_ref['path']).read_bytes()
map_copy = BASE / 'corpus-round2-map-preimage.json'
with map_copy.open('xb') as f:
    f.write(map_bytes)
assert ref(map_copy)['sha256'] == map_ref['sha256']

selected = [instructions, old['source_navigation'], map_ref]
replaced = []
for r in old['selected_inputs']:
    path = r['path']
    if path.endswith('corpus-inventory-instructions-preparation03.json'):
        replaced.append({'prior': r, 'reason': 'Original preparation retained as history; current instructions and exact original unit/criteria are frozen here.'})
        continue
    if path == 'Research/lean-migration-map.json' or 'G5-PILOT-DELIVERY-R2-' in path or 'G5-PILOT-DELIVERY-FINAL-SNAPSHOT-R2' in path:
        replaced.append({'prior': r, 'reason': 'Current installed map or genuine current pilot verification replaces this former common input.'})
        continue
    now = ref(path)
    if path == 'tools/physics/formal_check.py' or path.startswith('Research/Problems/observer-rest-projector/'):
        if now != r:
            replaced.append({'prior': r, 'current': now, 'reason': 'Authorized reader/current pilot successor; prior bytes and lineage remain separately preserved.'})
    else:
        assert now == r, r
    selected.append(now)
for verified in (pilot, projector):
    selected.extend(artifact_ref(identity) for identity in verified['artifacts'])
for path in [
    'projector-frozen-target-reader-r8.json',
    'projector-target-approval-reader-r8.json',
    'projector-axiom-policy-reader-r8.json',
    'projector-final-manager-inspection-round6.json',
    'projector-final-manager-assessment-round6.json',
    'pilot-research-preimages-round3.json',
]:
    selected.append(ref(BASE / path))
current_pilot_contract = json.loads((BASE / 'contract-G5-PILOT-DELIVERY-round3.json').read_bytes())
for r in current_pilot_contract['sources']:
    if ('native-positive-current-r6-check/formal-check.json' in r['path']
            or '/round6-integrated/scientific_review.json' in r['path']
            or '/round6-integrated/nonvacuity_review.json' in r['path']
            or '/round6-positive/declaration-' in r['path']
            or '/reader-refresh-r8/environment.json' in r['path']
            or r['path'].endswith('/source-model-round7.json')):
        assert ref(r['path']) == r, r
        selected.append(r)
selected = list({r['path']: r for r in selected}.values())
assert len(selected) <= 150
for r in selected:
    assert ref(r['path']) == r, r
context = keep('corpus-plan-context-round2.json', {
    'plan_id': plan['plan_id'], 'revision': plan['revision'],
    'unit': units['TASK-014'],
    'requirements': [r for r in plan['requirements'] if r['requirement_id'] in units['TASK-014']['requirement_ids']],
    'scope': 'Current original014 continuation after genuine original013; all 33 requirements and 34 units remain.',
})
packet = keep('inputs-G5-CORPUS-round2.json', {
    'original_unit': units['TASK-014'], 'selected_inputs': selected,
    'source_navigation': old['source_navigation'], 'plan_context': context,
    'prerequisite_verification': pilot, 'current_projector_verification': projector,
    'instructions': (ROOT / instructions['path']).read_text(),
    'disposition_vocabulary': old['disposition_vocabulary'],
    'historical_predecessor': old_packet_ref,
    'prior_input_dispositions': replaced,
    'map_preimage': {'original': map_ref, 'preserved': ref(map_copy)},
    'scope': 'Complete original014 current applicability and exact affected evidence successors. No new science, altered workload, initial-independence claim, or later proof/publication completion.',
})
baseline = copy.deepcopy(st['baseline'])
baseline['inputs'] = [r if r not in (old_packet_ref, old['plan_context']) else
                      (packet if r == old_packet_ref else context) for r in baseline['inputs']]
assert packet in baseline['inputs'] and context in baseline['inputs']
assert {k: v for k, v in baseline.items() if k != 'inputs'} == {
    k: v for k, v in st['baseline'].items() if k != 'inputs'}
prepared = keep('corpus-round2-definition-prepared.json', {
    'baseline': baseline, 'packet': packet, 'plan_context': context,
    'current_task_revision': s['revision'], 'prior_baseline': st['digest'],
    'scope': 'Preparation only. No Task or Plan event, native wake or assignment. Fresh role/catalog/settings/capacity and stopped-owner receipts precede every actual material rebind.',
})
assert state()['revision'] == s['revision']
assert (ROOT / map_ref['path']).read_bytes() == map_bytes
print(json.dumps({'prepared': prepared, 'selected_inputs': len(selected),
                  'canonical_mutations': 0, 'dispatches': 0}), flush=True)
