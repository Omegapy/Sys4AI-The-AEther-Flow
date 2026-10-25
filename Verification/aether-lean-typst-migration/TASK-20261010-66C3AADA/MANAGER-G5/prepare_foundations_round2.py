"""Conditional current-input preparation; no Task event, worker wake or native job."""
from team import *
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--map-sha256', required=True)
parser.add_argument('--inventory-sha256', required=True)
args = parser.parse_args()
SID = 'FOUNDATIONS'
s = state()
o = s['orchestration']
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
old_subtask = o['subtasks'][SID]
assert old_subtask['round'] == 1 and old_subtask['baseline']['category'] == 'extra-complex'
assert len(old_subtask['baseline']['slots']) == 6
for aid in ('G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B'):
    a = o['assignments'][aid]
    assert a['state'] == 'completed' and a['round'] == 1 and a['observations']
    assert a['native_id'] == '/root/migration_manager_g5/foundations_' + a['slot'].lower()
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
assert not owner.unresolved(o, manager=False)
expected_results = {
    'CORPUS-INVENTORY': 'G5-RESULT-CORPUS-R3',
    'PROJECTOR': 'G5-RESULT-PROJECTOR-R7',
    'PILOT-DELIVERY': 'G5-RESULT-PILOT-DELIVERY-R4',
    'RUNTIME': 'G5-RESULT-RUNTIME-R6',
    'NATIVE-TRUST': 'G5-RESULT-NATIVE-R10',
    'NATIVE-DELIVERY': 'G5-RESULT-NATIVE-DELIVERY-R8',
    'DELIVERY-CHECK': 'G5-RESULT-DELIVERY-CHECK-R5',
    'PUBLICATION-INPUTS': 'G5-RESULT-PUBLICATION-INPUTS-R6',
}
verifications = {sid: owner.verified_current(o, sid, s, ROOT, TASKDIR) for sid in expected_results}
assert all(verifications[sid]['result_id'] == rid for sid, rid in expected_results.items())
plan_path = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan_ref = ref(plan_path)
plan = json.loads(plan_path.read_bytes())
units = {row['task_id']: row for row in plan['tasks']}
unit = units['TASK-015']
assert plan['status'] == unit['status'] == 'in_progress'
assert units['TASK-014']['status'] == 'completed'
assert len(plan['requirements']) == 33 and len(plan['tasks']) == 34
assert unit['acceptance_criteria'] == old_subtask['baseline']['criteria']
assert unit['action'] == old_subtask['baseline']['objective']
assert unit['requirement_ids'] == old_subtask['baseline']['requirements']
map_ref = ref('Research/lean-migration-map.json')
assert map_ref['sha256'] == args.map_sha256
mapping = json.loads((ROOT / map_ref['path']).read_bytes())
index_ref = mapping['corpus_inventory']['index']
assert ref(index_ref['path']) == index_ref and index_ref['sha256'] == args.inventory_sha256
synthesis = owner.acceptance_current(o, 'G5-ACCEPTANCE-CORPUS-R3', s, ROOT, TASKDIR)
synthesis_ref = artifact_ref(synthesis['artifact_id'])
synthesis_data = json.loads((ROOT / synthesis_ref['path']).read_bytes())
assert synthesis_data['selected_inventory'] == index_ref
index = json.loads((ROOT / index_ref['path']).read_bytes())
paper_ref = next(row['packet'] for row in index['packets'] if row['unit'] == 'TASK-015')
paper = json.loads((ROOT / paper_ref['path']).read_bytes())
assert (len(paper['claims']), len(paper['home_owner_claims']), len(paper['owned_obligations'])) == (63, 41, 21)
assert unit['action'] == paper['action']
assert old_subtask['baseline']['writes'] == paper['proposed_exclusive_writes'] + [
    'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-FOUNDATIONS-IMPL']

def keep(name, value):
    path = BASE / name
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return ref(path)

instructions = ref(BASE / 'foundations-instructions-round2-preparation.md')
assert instructions['sha256'] == 'd1cd6853077cc744f2c003af396331aa211fbb4c2e57a325d51e5a07a5147388'
old_packet_ref = ref(BASE / 'inputs-G5-FOUNDATIONS-round1.json')
old_packet = json.loads((ROOT / old_packet_ref['path']).read_bytes())
corpus = json.loads((BASE / 'inputs-G5-CORPUS-round3.json').read_bytes())
nt = json.loads((ROOT / artifact_ref('G5-NATIVE-R10-RESULT')['path']).read_bytes())
nd = json.loads((ROOT / artifact_ref('G5-NATIVE-DELIVERY-R8-RESULT')['path']).read_bytes())
nd_full = json.loads((ROOT / nd['result']['path']).read_bytes())
selected = [instructions, map_ref, index_ref, paper_ref]
selected += index['claims'] + index['source_requirements'] + index['crosswalk'] + index['coverage']
selected += [index['shared_homes'], index['alternative_home_crosswalk']] + index['sources']
selected += [row['packet'] for row in index['packets']]
retired_corpus = {
    artifact_ref('G5-CORPUS-IMPL-R2-RESULT')['path'],
    artifact_ref('G5-CORPUS-SEN-R2-SYNTHESIS')['path'],
    ref(BASE / 'corpus-round3-map-preimage.json')['path'],
    map_ref['path'],
}
selected += [r for r in corpus['selected_inputs'] if r['path'] not in retired_corpus]
for verified in verifications.values():
    selected += [artifact_ref(aid) for aid in verified['artifacts']]
selected += [synthesis_ref, nt['guide'], nt['profile'], nt['boundary'], nt['import_qualification'],
             nd_full['guide'], nd['profile'], nd['qualification'], nd['runtime']]
extras = [
    'aether-flow-ontology/aether_flow_manuscript-sets/TeX/shared/preamble.tex',
    'aether-flow-ontology/lean/lake-manifest.json', 'aether-flow-ontology/lean/lean-toolchain',
    'tools/physics/schema/formal-runtime-v1.json', 'tools/physics/build.py',
    'tools/physics/schema/native-delivery-v1.json',
    'Verification/aether-lean-typst-migration/' + TASK + '/work/RECORDS/producer-interfaces-v2.md',
]
selected += [ref(path) for path in extras]
by_path = {}
for r in selected:
    assert ref(r['path']) == r, r
    assert r['path'] not in by_path or by_path[r['path']] == r
    by_path[r['path']] = r
selected = list(by_path.values())

# Every old selected reference gets an explicit current or historical disposition.
# Historical identities are not reinterpreted as operative current references.
by_name = {}
for r in selected:
    by_name.setdefault(pathlib.Path(r['path']).name, []).append(r)
aliases = {
    'foundations-instructions-round1.md': instructions,
    'delivery-r5.json': nd['runtime'],
    'pilot-calibrated-v1-r8.json': nt['profile'],
}
old_native = '/work/G5-NATIVE/'
old_delivery = '/work/G5-NATIVE-DELIVERY/'
dispositions = []
versions = [('G5-PROJECTOR-', '-R6-', '-R7-'), ('G5-PILOT-DELIVERY-', '-R3', '-R4'),
            ('G5-NATIVE-', '-R9-', '-R10-'), ('G5-NATIVE-DELIVERY-', '-R7-', '-R8-'),
            ('G5-DELIVERY-CHECK-', '-R4-', '-R5-'), ('G5-PUBLICATION-INPUTS-', '-R5-', '-R6-'),
            ('G5-CORPUS-', '-R2-', '-R3-')]
for before in old_packet['selected_inputs']:
    path = before['path']
    name = pathlib.Path(path).name
    after = by_path.get(path)
    reason = 'Same exact current source reference retained.'
    if after is None and name in aliases:
        after = aliases[name]
        reason = 'Current admitted instruction or runtime-profile successor replaces the historical version.'
    if after is None and old_native in path:
        assert name in {'boundary-qualification.json', 'import-qualification.json',
                        'producer-guide.md', 'guide-round7.md', 'guide.md'}, before
        after = nt['boundary'] if name == 'boundary-qualification.json' else nt['import_qualification'] if name == 'import-qualification.json' else nt['guide']
        reason = 'Actual Native R10 qualification/guide supersedes the historical prepared-runtime applicability.'
    if after is None and old_delivery in path:
        assert name in {'qualification.json', 'guide-round2.md', 'guide.md'}, before
        after = nd['qualification'] if name == 'qualification.json' else nd_full['guide']
        reason = 'Actual PDF R8 qualification/guide supersedes the historical delivery applicability.'
    if after is None:
        for prefix, old, new in versions:
            if name.startswith(prefix) and old in name:
                options = by_name.get(name.replace(old, new), [])
                if len(options) == 1:
                    after = options[0]
                    reason = 'Current verified originating-owner artifact replaces its retained prior-round evidence.'
                    break
    if after is None:
        options = by_name.get(name, [])
        assert len(options) == 1, ('unresolved explicit predecessor disposition', before, options)
        after = options[0]
        reason = 'Same logical accepted inventory leaf now resolves through the current accepted index; scientific coverage remains the verified corpus owner responsibility.'
    if after['path'] == path and after['sha256'] != before['sha256']:
        reason = 'Same selected source path has its genuinely adopted current bytes; preserved predecessor identity remains historical.'
    assert after in selected
    dispositions.append({'historical_reference': before, 'current_reference': after,
                         'disposition': 'retained_exact' if before == after else 'superseded_current_input',
                         'reason': reason})
assert len(dispositions) == len(old_packet['selected_inputs'])
plan_context = keep('foundations-plan-context-round2.json', {
    'plan_id': plan['plan_id'], 'revision': plan['revision'], 'unit': unit,
    'requirements': [r for r in plan['requirements'] if r['requirement_id'] in unit['requirement_ids']],
    'scope': 'Original 015 complete mathematics and native content; all 33 requirements, 34 units and nine papers remain.'})
packet = keep('inputs-G5-FOUNDATIONS-round2.json', {
    'kind': 'frozen_foundations_common_input', 'original_unit': unit,
    'selected_inputs': selected, 'accepted_inventory': index_ref, 'paper_packet': paper_ref,
    'plan_context': plan_context, 'current_prerequisite_verifications': verifications,
    'workload_counts': {'selected_claims': 63, 'home_owner_claims': 41, 'open_owner_obligations': 21},
    'instructions': (ROOT / instructions['path']).read_text(), 'dispositions': index['disposition_vocabulary'],
    'historical_predecessor': old_packet_ref, 'prior_input_dispositions': dispositions,
    'scientific_boundary': old_packet['scientific_boundary'],
    'native_scope': 'Use the actual current runtime/profile and distinct qualified consumers through genuine public admission. New or affected candidate compile/export/replay outcomes remain necessary; old failures and successful history stay attributable. No unchanged qualification or ownership-only whole-Research rerun.',
    'independence': 'Same originating A/B with sealed partial history; identical common inputs plus only each own partial-work packet at actual handoff. Manager early compiler-warning exposure and historical corpus exposure records remain attributable. No pristine initial-context claim or peer current argument import. The manager retains exact stop/exposure provenance; this packet imports no private partial candidate.'})
baseline = copy.deepcopy(old_subtask['baseline'])
baseline['inputs'] = [artifact_ref('G5-POLICY-FOUNDATIONS'), packet,
                      artifact_ref('G5-FOUNDATIONS-MEMORY'), plan_context,
                      artifact_ref('G5-SEQUENCING-ADOPTION')]
assert {k: v for k, v in baseline.items() if k != 'inputs'} == {
    k: v for k, v in old_subtask['baseline'].items() if k != 'inputs'}
prepared = keep('foundations-definition-prepared-round2.json', {
    'subtask_id': SID, 'baseline': baseline, 'packet': packet,
    'prior_baseline': baseline_ref(SID), 'map': map_ref, 'selected_inventory': index_ref,
    'scope': 'Current common materials only. No Task revision, native continuation, current role/settings/capacity claim or substantive release. Retained actual same-owner stops, fresh scoped awareness/catalog/read/input/checkpoint gates remain separate.'})
assert state()['revision'] == s['revision']
assert ref(plan_path) == plan_ref
print(json.dumps({'prepared': prepared, 'packet': packet, 'selected_inputs': len(selected),
                  'prior_input_dispositions': len(dispositions), 'canonical_events': 0,
                  'native_dispatches': 0}), flush=True)
