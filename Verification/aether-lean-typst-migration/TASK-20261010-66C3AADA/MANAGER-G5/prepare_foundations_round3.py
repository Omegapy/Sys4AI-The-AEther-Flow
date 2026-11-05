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
prior_baseline = baseline_ref(SID)
assert prior_baseline['sha256'] == old_subtask['digest']
assert ref(prior_baseline['path']) == prior_baseline
assert json.loads((ROOT / prior_baseline['path']).read_bytes()) == old_subtask['baseline']
assert old_subtask['round'] == 2 and old_subtask['baseline']['category'] == 'extra-complex'
assert len(old_subtask['baseline']['slots']) == 6
for aid in ('G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B'):
    a = o['assignments'][aid]
    assert a['state'] == 'completed' and a['round'] == 2 and a['observations']
    assert a['native_id'] == '/root/migration_manager_g5/foundations_' + a['slot'].lower()
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
assert not owner.unresolved(o, manager=False)
expected_results = {
    'CORPUS-INVENTORY': 'G5-RESULT-CORPUS-R4',
    'PROJECTOR': 'G5-RESULT-PROJECTOR-R8',
    'PILOT-DELIVERY': 'G5-RESULT-PILOT-DELIVERY-R5',
    'RUNTIME': 'G5-RESULT-RUNTIME-R8',
    'NATIVE-TRUST': 'G5-RESULT-NATIVE-R12',
    'NATIVE-DELIVERY': 'G5-RESULT-NATIVE-DELIVERY-R9',
    'DELIVERY-CHECK': 'G5-RESULT-DELIVERY-CHECK-R6',
    'PUBLICATION-INPUTS': 'G5-RESULT-PUBLICATION-INPUTS-R7',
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
synthesis = owner.acceptance_current(o, 'G5-ACCEPTANCE-CORPUS-R4', s, ROOT, TASKDIR)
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

instructions = ref(BASE / 'foundations-instructions-round3-preparation.md')
assert instructions['sha256'] == '6c6c514d29444603863875b1383a2813b76b5d4549b5ecb4c6edc15cac55f72d'
old_packet_path = str((BASE / 'inputs-G5-FOUNDATIONS-round2.json').relative_to(ROOT))
recorded_packets = [r for r in old_subtask['baseline']['inputs'] if r['path'] == old_packet_path]
assert len(recorded_packets) == 1
old_packet_ref = recorded_packets[0]
assert ref(old_packet_path) == old_packet_ref
old_packet = json.loads((ROOT / old_packet_ref['path']).read_bytes())
corpus = json.loads((BASE / 'inputs-G5-CORPUS-round4.json').read_bytes())
nt = json.loads((ROOT / artifact_ref('G5-NATIVE-R12-RESULT')['path']).read_bytes())
nd = json.loads((ROOT / artifact_ref('G5-NATIVE-DELIVERY-R9-RESULT')['path']).read_bytes())
nd_full = json.loads((ROOT / nd['result']['path']).read_bytes())
assert nt['selected_decimal_bytes'] == 2000000000
assert nt['profile']['path'].endswith('human-authorized-four-module-v1-r12.json')
selected = [instructions, map_ref, index_ref, paper_ref]
selected += index['claims'] + index['source_requirements'] + index['crosswalk'] + index['coverage']
selected += [index['shared_homes'], index['alternative_home_crosswalk']] + index['sources']
selected += [row['packet'] for row in index['packets']]
retired_corpus = {
    artifact_ref('G5-CORPUS-IMPL-R3-RESULT')['path'],
    artifact_ref('G5-CORPUS-SEN-R3-SYNTHESIS')['path'],
    ref(BASE / 'corpus-round4-map-preimage.json')['path'],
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
    'foundations-instructions-round2-preparation.md': instructions,
    'delivery-r8.json': nd['runtime'],
    'pdf-delivery-r8.json': nd['profile'],
    'pilot-calibrated-v1-r10.json': nt['profile'],
}
explicit_originating_successor_paths = {'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-final-runtime-r7-manager-inspection.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-final-four-module-r8-manager-inspection.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-final-RB-runtime-round7-manager-inspection.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-final-RB-four-module-round8-manager-inspection.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-senior-runtime-r7-final-inspection.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-senior-four-module-r8-final-inspection.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-senior-runtime-r7-final-manager-assessment.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-senior-four-module-r8-final-manager-assessment.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-frozen-target-runtime-r9.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-frozen-target-four-module-r10.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-target-approval-runtime-r9.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-target-approval-four-module-r10.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/pilot-research-preimages-round4.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/pilot-research-preimages-round5.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-PROJECTOR-TARGETS/runtime-r9/question.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-PROJECTOR-TARGETS/four-module-r10/question.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-final-runtime-r7-manager-assessment.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-final-four-module-r8-manager-assessment.json', 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-axiom-policy-runtime-r9.json': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/projector-axiom-policy-four-module-r10.json'}
old_native = '/work/G5-NATIVE/'
old_delivery = '/work/G5-NATIVE-DELIVERY/'
dispositions = []
versions = [('G5-PROJECTOR-', '-R7-', '-R8-'), ('G5-PILOT-DELIVERY-', '-R4', '-R5'),
            ('G5-NATIVE-', '-R10-', '-R12-'), ('G5-NATIVE-DELIVERY-', '-R8-', '-R9-'),
            ('G5-DELIVERY-CHECK-', '-R5-', '-R6-'), ('G5-PUBLICATION-INPUTS-', '-R6-', '-R7-'),
            ('G5-RUNTIME-', '-R6-', '-R8-'), ('G5-CORPUS-', '-R3-', '-R4-')]
# Reuse the already frozen originating corpus's explicit predecessor mapping,
# only where its exact successor is in this new operative selection.
corpus_successors = {}
for disposition in corpus['prior_input_dispositions']:
    prior = disposition['prior']
    if 'current' not in disposition:
        assert set(disposition) == {'prior', 'reason'}
        continue  # Explicit history-only row; not an invented successor edge.
    current = disposition['current']
    key = (prior['path'], prior['sha256'])
    assert key not in corpus_successors
    corpus_successors[key] = (current, disposition['reason'])
unresolved_dispositions = []
for before in old_packet['selected_inputs']:
    path = before['path']
    name = pathlib.Path(path).name
    after = by_path.get(path)
    reason = 'Same exact current source reference retained.'
    if after is None and path in explicit_originating_successor_paths:
        after = by_path[explicit_originating_successor_paths[path]]
        reason = 'Exact existing originating-manager/target/pilot current successor selected under actual verified ProjectorR8/TargetR10/PilotR5; historical identity retained without relabeling its authority.'
    if after is None and name in aliases:
        after = aliases[name]
        reason = 'Current admitted instruction or runtime-profile successor replaces the historical version.'
    if after is None and old_native in path:
        assert name in {'boundary-qualification.json', 'import-qualification.json',
                        'producer-guide.md', 'guide-round7.md', 'guide.md'}, before
        after = nt['boundary'] if name == 'boundary-qualification.json' else nt['import_qualification'] if name == 'import-qualification.json' else nt['guide']
        reason = 'Actual Native R12 qualification/guide supersedes the historical prepared-runtime applicability.'
    if after is None and old_delivery in path:
        assert name in {'qualification.json', 'guide-round2.md', 'guide.md'}, before
        after = nd['qualification'] if name == 'qualification.json' else nd_full['guide']
        reason = 'Actual PDF R9 qualification/guide supersedes the historical delivery applicability.'
    if after is None and (path, before['sha256']) in corpus_successors:
        candidate, originating_reason = corpus_successors[(path, before['sha256'])]
        if candidate in selected:
            after = candidate
            reason = 'Exact originating corpus predecessor disposition: ' + originating_reason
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
        if len(options) != 1:
            unresolved_dispositions.append({'prior': before, 'same_name_options': options})
            continue
        after = options[0]
        reason = 'Same logical accepted inventory leaf now resolves through the current accepted index; scientific coverage remains the verified corpus owner responsibility.'
    if after['path'] == path and after['sha256'] != before['sha256']:
        reason = 'Same selected source path has its genuinely adopted current bytes; preserved predecessor identity remains historical.'
    assert after in selected
    dispositions.append({'historical_reference': before, 'current_reference': after,
                         'disposition': 'retained_exact' if before == after else 'superseded_current_input',
                         'reason': reason})
if unresolved_dispositions:
    diagnostic = keep('foundations-round3-unresolved-predecessor-dispositions.json', {'prior_packet': old_packet_ref, 'current_selection': selected, 'unresolved': unresolved_dispositions, 'scope': 'Bounded metadata-only preparation refusal before packet/definition writes; no inferred successor.'})
    raise AssertionError(('unresolved explicit predecessor dispositions', diagnostic, len(unresolved_dispositions)))
assert len(dispositions) == len(old_packet['selected_inputs'])
plan_context = keep('foundations-plan-context-round3.json', {
    'plan_id': plan['plan_id'], 'revision': plan['revision'], 'unit': unit,
    'requirements': [r for r in plan['requirements'] if r['requirement_id'] in unit['requirement_ids']],
    'scope': 'Original 015 complete mathematics and native content; all 33 requirements, 34 units and nine papers remain.'})
packet = keep('inputs-G5-FOUNDATIONS-round3.json', {
    'kind': 'frozen_foundations_common_input', 'original_unit': unit,
    'selected_inputs': selected, 'accepted_inventory': index_ref, 'paper_packet': paper_ref,
    'plan_context': plan_context, 'current_prerequisite_verifications': verifications,
    'workload_counts': {'selected_claims': 63, 'home_owner_claims': 41, 'open_owner_obligations': 21},
    'instructions': (ROOT / instructions['path']).read_text(), 'dispositions': index['disposition_vocabulary'],
    'historical_predecessor': old_packet_ref, 'prior_input_dispositions': dispositions,
    'scientific_boundary': old_packet['scientific_boundary'],
    'native_scope': 'Use genuine current public admission, actual NativeR12 human-authorized2,000,000,000-byte initial_qualification profile and distinct qualified PDF/delivery consumers under separate128MiB bounds. Original solver must obtain an actual representative previously blocked COMPLETE export; no selected-name, truncated or qualification-only substitute. Every genuinely affected candidate operation retains its own outcome. Other protections and all original failures/successes remain; no ownership-only qualification or whole-Research replay.',
    'independence': 'Same originating A/B with sealed partial history; identical common inputs plus only each own partial-work packet at actual handoff. Manager early compiler-warning exposure and historical corpus exposure records remain attributable. No pristine initial-context claim or peer current argument import. The manager retains exact stop/exposure provenance; this packet imports no private partial candidate.'})
baseline = copy.deepcopy(old_subtask['baseline'])
baseline['inputs'] = [artifact_ref('G5-POLICY-FOUNDATIONS'), packet,
                      artifact_ref('G5-FOUNDATIONS-MEMORY'), plan_context,
                      artifact_ref('G5-SEQUENCING-ADOPTION')]
assert {k: v for k, v in baseline.items() if k != 'inputs'} == {
    k: v for k, v in old_subtask['baseline'].items() if k != 'inputs'}
prepared = keep('foundations-definition-prepared-round3.json', {
    'subtask_id': SID, 'baseline': baseline, 'packet': packet,
    'prior_baseline': prior_baseline, 'map': map_ref, 'selected_inventory': index_ref,
    'scope': 'Current common materials only. No Task revision, native continuation, current role/settings/capacity claim or substantive release. Retained actual same-owner stops, fresh scoped awareness/catalog/read/input/checkpoint gates remain separate.'})
assert state()['revision'] == s['revision']
assert ref(plan_path) == plan_ref
print(json.dumps({'prepared': prepared, 'packet': packet, 'selected_inputs': len(selected),
                  'prior_input_dispositions': len(dispositions), 'canonical_events': 0,
                  'native_dispatches': 0}), flush=True)
