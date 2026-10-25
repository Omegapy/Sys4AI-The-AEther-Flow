"""Refresh the same independent target owner after current native/delivery gates."""
from team import *
from track_progress import call, PLAN

sid, aid = 'PROJECTOR-TARGETS', 'G5-PROJECTOR-TARGETS'
s = state(); assert s['revision'] == 478
a = s['orchestration']['assignments'][aid]
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/projector_targets'
assert s['orchestration']['subtasks']['NATIVE-TRUST']['verified'][-1]['result_id'] == 'G5-RESULT-NATIVE-R5'
assert s['orchestration']['subtasks']['NATIVE-DELIVERY']['verified'][-1]['result_id'] == 'G5-RESULT-NATIVE-DELIVERY-R2'
for filename in ['native-round5-manager-assessment.json', 'native-delivery-round2-manager-assessment.json']:
    assessed = json.loads((BASE / filename).read_text()); assert assessed['eligible'] and not assessed['pending']
plan = call(['show', PLAN])['data']['canonical']; assert plan['revision'] == 138
assert next(t for t in plan['tasks'] if t['task_id'] == 'TASK-011')['status'] == 'completed'
assert next(t for t in plan['tasks'] if t['task_id'] == 'TASK-009')['status'] == 'in_progress'
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'; w = v + 'work/' + aid + '/'
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
assert cat['fingerprint'] == '1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
role = copy.deepcopy(a['role']); role['catalog'] = ref(save('catalog-G5-PROJECTOR-TARGETS-round5.json', cat))
assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
assert ref(role['role_path'])['sha256'] == role['role_sha256']
n = json.loads((ROOT / artifact_ref('G5-NATIVE-R5-RESULT')['path']).read_text())
selected = [artifact_ref('G5-NATIVE-R5-RESULT'), artifact_ref('G5-PROJECTOR-TARGETS-R4-RESULT'),
    artifact_ref('G5-PROJECTOR-TARGETS-R4-ADOPTION'), artifact_ref('G5-SEQUENCING-ADOPTION'),
    n['producer_documentation'], n['current_profile'], n['qualification'], n['import_qualification']]
selected += [ref(path) for path in [v + 'MANAGER-G5/native-round5-inspection.json',
    v + 'MANAGER-G5/native-round5-manager-assessment.json', v + 'MANAGER-G5/projector-target-source-context.json',
    w + 'manager-assembly-round4.json', w + 'environment-round4.json', w + 'native-inventory-round4.json',
    w + 'source-model02.json', w + 'question02.json',
    w + 'template02/AEtherFlow/GRBenchmark/RestSpace.lean',
    'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean',
    'tools/physics/formal_check.py', 'tools/physics/run_confined.py', 'tools/physics/schema/formal-runtime-v1.json',
    'aether-flow-ontology/lean/Tools/Export.lean', v + 'work/RECORDS/producer-interfaces-v2.md']]
for row in selected: assert ref(row['path']) == row
instructions = (
    'Resume SAME independent G5-PROJECTOR-TARGETS native owner and mathematical role. This round5 contract replaces obsolete round4 pure-only/no-native instructions; all prior packets/results/approvals remain immutable history. '
    'Read complete new contract/current context and all selected inputs plus mandatory SOUL/role/policy/writing guidance in required order. Return exact current read acknowledgement and wait for fresh assignment.reads and explicit release before writes or native operations. '
    'Original three target-preparation criteria and generic category are unchanged. Original009 remains the full extra-complex six-slot scientific team, not this preparation worker. '
    'The approved sequencing amendment is active: original010 publication inputs and011 native delivery are now complete/verified. No prior publication phase blocker remains. Target preparation depends on current native framework; it performs no PDF/scientific candidate work. Full009 team will later receive current delivery-r2 inputs. '
    'Native owner adopted the reviewed private supervisor extraction and genuinely requalified current R5 context, verified469. Delivery now consumes it without any further runner/adapter/exporter/schema/runtime change, verified478. '
    'The strict native profile binds the changed runner. Your earlier round3 native runs and round4 target graph are historical; do not relabel them or merely edit their profile hashes. Produce your OWN genuinely current shared compile/export and statement-template compile/export through existing admitted public APIs with R5 profile and non-null R5 boundary/import qualification. Use new immutable output tags and complete export/replay checks required by those interfaces. Never impersonate the native qualifier, set qualification=None, reuse old compiled objects as a current new execution, or forge manager decisions. '
    'Use the already prepared pinned Lean/mathlib runtime and existing authenticated readonly object view. Selected profile dadf17c6748d61794a113db932dca223688072548e499013a616e1779f1f4db4 remains initial_qualification with explicit interim256MiB output; default/object-copy128MiB and all other qualified caps remain unchanged. No fetch, provision, cap/profile/runner/adapter/schema/exporter/serializer edit or broad compatibility requalification. '
    'Preserve exact canonical shared source16e34c22234a67d023db015ff20b271036876e60e681a24226672a366a8c28f5 and template02 source1e0724eea692ab69265fb7da08c7c06be62fd490d1baf5c2d4d3c14f0020f08a. Real bilinearity, c>0, g(u,u)=-c^2 and both original conclusions remain exact. Add no symmetry, nondegeneracy, dimension, dynamics, source recovery, foliation, proof or model-existence claim. Both sorry bodies remain explicit unaccepted type carriers and never enter the accepted import root. '
    'Reuse unchanged lower question/source/model/assumption/serializer/type bytes only after exact current applicability checks. Expected selected type digests remain de58a6abcf3d597ba719e156803016d211fdf3e15cf3cc348ca173818592e2d5 and677c6d8d048b3a10611371d219cb335b90482fb7d0250918ef44df3a5ebb4161; compare new actual elaboration. Produce immutable new environment-round5.json, native-inventory-round5.json and complete acyclic manager-assembly-round5.json with new current execution/environment references. '
    'Do not copy old manager trust/approval decisions into new records. Return exact proposed policy/target payloads with manager decision fields pending/null; manager alone publishes genuine current trust review, policy, frozen target and approval and checks the complete current graph and actual candidate-write exclusion before solver dispatch. '
    'Preserve every old failed/partial/accepted engineering record as history. An actual bounded current attempt failure requires exact retained evidence and a concrete report; no speculative retries, alternate interface or unsupported resource escalation. Original009 independent physics/nonvacuity/proof/negative/final production calibration gates remain outstanding. '
    'Write only your existing evidence namespace; no canonical/shared source, accepted-root, tools, profiles, Task/plan/role/knowledge/Git writes or nested agents. Four collaboration checkpoints and prompt exact material notices remain. Return result-round5.json, current typed assembly, complete checks/preservation and honest limits, then stop writes and report actual terminal processes.'
)
packet = save('inputs-G5-PROJECTOR-TARGETS-round5.json', {'selected_inputs': selected, 'instructions': instructions,
    'prior_contract_history': ref(v + 'MANAGER-G5/contract-G5-PROJECTOR-TARGETS-round4.json'),
    'original_unit': 'TASK-009', 'scope': 'Independent exact statement preparation under current R5 qualified native context; no scientific candidate or final manager approval.'})
baseline = copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
old_packet = v + 'MANAGER-G5/inputs-G5-PROJECTOR-TARGETS-round4.json'
baseline['inputs'] = [ref(packet) if row['path'] == old_packet else row for row in baseline['inputs']]
baseline['deliverable'] = 'Genuinely current independently admitted shared/template compile/export, unchanged exact statements/types, new environment/native inventory/pending manager assembly and result-round5.json.'
baseline['stop'] = 'Complete current target-preparation handoff or concrete bounded gate, preserving all history; no proof/model/final calibration or manager approval.'
event('subtask.revise', {'subtask_id': sid, 'baseline': baseline,
    'reason': 'Current R5 runner-bound framework and original011 delivery are verified. Same independent target owner creates genuinely affected current execution/environment leaves; exact source/type semantics, original criteria and later full009 team remain unchanged.'})
contract = json.loads((BASE / 'contract-G5-PROJECTOR-TARGETS-round4.json').read_text())
contract.update(role=role, baseline=baseline_ref(sid), inputs=baseline['inputs'], instructions=instructions,
    additional_context=selected, deliverable=baseline['deliverable'], stop=baseline['stop'])
cp = save('contract-G5-PROJECTOR-TARGETS-round5.json', contract)
runtime = copy.deepcopy(a['runtime'])
runtime['evidence'] = [ref(save('native-G5-PROJECTOR-TARGETS-round5.json', {
    'observation': 'Actual current roster observed root/manager running and native_trust/native_delivery completed. Target identity is retained canonically completed from actual425 reconciliation but omitted from current roster; supported same-native input/followup and new actual acknowledgement are required before work, with no inferred current launch.',
    'inheritance': 'Retained same native identity and exact root model/effort; no replacement, override or nested agent.',
    'fit': 'Same independent mathematical statement producer; current qualified construction only, no scientific proof or manager approval.',
    'available_slots': 2}))]
fit = copy.deepcopy(a['fit']); fit.update(deliverable=baseline['deliverable'], stop=baseline['stop'])
context = [baseline_ref(sid), *baseline['inputs'], ref(cp)]
save('inputs-handoff-G5-PROJECTOR-TARGETS-round5-pending.json', {'assignment_id': aid, 'role': role,
    'fit': fit, 'runtime': runtime, 'context': context,
    'reason': 'Same independent target owner receives genuinely current R5 native inputs after verified original011; no source/scientific/approval scope change.'})
print(json.dumps({'revision': state()['revision'], 'contract': ref(cp), 'packet': ref(packet),
    'context': context, 'selected_inputs': len(selected)}))
