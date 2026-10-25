"""Current native owner's bounded supervisor adoption and affected qualification."""
from team import *

sid, aid = 'NATIVE-TRUST', 'G5-NATIVE'
s = state()
assert s['revision'] == 460
for identity in ['G5-NATIVE', 'G5-PROJECTOR-TARGETS', 'G5-NATIVE-DELIVERY']:
    assert s['orchestration']['assignments'][identity]['state'] == 'completed'
a = s['orchestration']['assignments'][aid]
assert a['native_id'] == '/root/migration_manager_g5/native_trust'
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
p = v + 'work/G5-NATIVE-DELIVERY/supervisor-proposal/'
assert ref('tools/physics/run_confined.py')['sha256'] == 'f0ab8fcc3d4eb06fbd14b7c8c9c59c022656fe31ec92d927ad1b35bba8c2b02a'
assert ref(p + 'candidate/run_confined.py')['sha256'] == '7c1702fff4aba3a57d91a249397349f3e973c80821f69e7fd0612a37ed90ee66'
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
assert cat['fingerprint'] == '1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
role = copy.deepcopy(a['role'])
role['catalog'] = ref(save('catalog-G5-NATIVE-round5.json', cat))
assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
assert ref(role['role_path'])['sha256'] == role['role_sha256']
selected = [artifact_ref(x) for x in ['G5-NATIVE-R4-RESULT', 'G5-PROJECTOR-TARGETS-R4-RESULT',
    'G5-PROJECTOR-TARGETS-R4-ADOPTION', 'G5-NATIVE-DELIVERY-SUPERVISOR-STAGING']]
selected += [ref(x) for x in [p+'candidate/run_confined.py', p+'preimages/run_confined.py',
    p+'run_confined.diff', p+'static-checks.json', p+'proposal.md', p+'preservation.json',
    v+'MANAGER-G5/native-delivery-supervisor-inspection.json',
    v+'MANAGER-G5/native-round4-inspection.json', v+'MANAGER-G5/native-round4-manager-assessment.json',
    v+'work/G5-NATIVE/boundary-qualification-r3.json', v+'work/G5-NATIVE/import-qualification-r3.json',
    v+'work/G5-NATIVE/guide-round4.md', v+'work/G5-NATIVE/guide-round3.md',
    'control_records/physics/native-profiles/initial-v1-output-interim256-r3.json',
    'tools/physics/run_confined.py', 'tools/physics/formal_check.py',
    'tools/physics/schema/formal-runtime-v1.json', 'tests/physics/test_native_formal_adapter.py',
    'aether-flow-ontology/lean/Tools/Export.lean',
    str((TASKDIR/'artifacts/orchestration/work/G4-IF-SEN/revalidation-contract.json').relative_to(ROOT))]]
instructions = (
    'Resume SAME G5-NATIVE native owner for original007/008, preserving all six original criteria and generic category. '
    'Current input supersedes previous round4 pure-only/no-native scope; old contracts/results remain history. '
    'Read complete current contract, SOUL/pair and every context/selected reference. Return exact read acknowledgement and wait for fresh canonical read admission before writing or native execution. '
    'All affected owners are completed: delivery staged an exact mechanical supervisor extraction for original011 actual PDF processing. '
    'Manager/root independently reviewed complete candidate7c1702fff4aba3a57d91a249397349f3e973c80821f69e7fd0612a37ed90ee66 against livef0ab8f preimage, including19 equivalent statements, all gates/field expressions/caller args. No source objection or user approval is pending. '
    'After release, independently inspect the reviewed bytes, preserve exact live preimage, and adopt ONLY that exact candidate to tools/physics/run_confined.py if still matching. No extra runner redesign. '
    'The private helper is execution mechanics only; native caller admission/profile/input/context/posthash semantics and unknown-descendant rejection must remain unchanged. Preserve PID/start identity, direct-child kill/reap, Lake missing-child rejection and caller-restricted exec, honest sampled versus per-file hard limits. '
    'Changing runner bytes invalidates strict current native profiles and qualification identities. Issue genuine new immutable profile and actual affected boundary/import/export/replay qualification under your own current admission. '
    'Use already qualified probe mechanisms and pinned prepared runtime; no fetch, provisioning, broad compatibility campaign or repeated unchanged development failures. Keep default128MiB and selected interim256MiB output distinct; use the same approved limits, purpose initial_qualification, not final pilot calibration. '
    'Actual current producer/consumer evidence must pass unchanged real validators; never edit old profiles/execution leaves, patch consumers to ignore runner identity, forge outcomes, or claim old witness executions current. Preserve old evidence and exact applicability limits. '
    'Reuse invariant source/semantic observations only where actual current consumers support it. Refresh the bounded known operational proof-mode/local-helper/object-view check and affected focused regressions when their strict profile bindings require new records; do not launch scientific projector work or the independent target worker operations yourself. '
    'Frozen target types/shared source semantics and source statements remain exact. After your current native verification, the independent target owner will produce current affected environment/run/export assembly as needed, and manager alone refreshes trust/approval. Do not write their namespaces or create approvals. '
    'Update focused test fixture references only as required for new current observations; retain all existing negative/ownership checks. Source/type/axiom/complete closure semantics, qualification-only rejection and pure-reader behavior remain unchanged. '
    'If any concrete current check fails, preserve exact failure and report the bounded cause; no extra permission is needed for in-scope evidence correction, but no unreviewed product/schema/helper alteration. '
    'Write only own G5-NATIVE evidence, exact reviewed run_confined candidate, new immutable native profile names and affected focused test file. No formal_check/exporter/schema/runtime selection/Lean source/docs/Task/plan/roles/guard/knowledge/Git writes. No Python/PyMuPDF delivery implementation or its qualification; original011 owner remains responsible for that next. '
    'Four collaboration checkpoints; explicit material notice for new exact runner/profile. Return immutable result-round5.json/guide-round5.md, all six criteria with current applicability, exact new qualification/profile/run refs, failures preserved and stopped writes. '
    'This does not complete original009 science/proof/model/negative/final calibration or original011 delivery. No nested agents or self acceptance.'
)
packet = save('inputs-G5-NATIVE-round5.json', {'selected_inputs': selected, 'instructions': instructions,
    'prior_contract': ref(v+'MANAGER-G5/contract-G5-NATIVE-round4.json'),
    'scope': 'Exact reviewed mechanical supervisor adoption and affected genuine native qualification, original007/008; downstream PDF and target work stays with existing owners.'})
baseline = copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
baseline['inputs'].append(ref(packet))
baseline['writes'] = [v+'work/G5-NATIVE', 'tools/physics/run_confined.py',
    'control_records/physics/native-profiles', 'tests/physics/test_native_formal_adapter.py']
baseline['deliverable'] = 'Exact reviewed supervisor adopted, genuine current native profile/qualification and affected producer/consumer evidence; result-round5.json with all original six criteria.'
baseline['stop'] = 'Exact current native handoff and affected checks complete, or bounded concrete failure preserved; no downstream target/PDF implementation.'
event('subtask.revise', {'subtask_id': sid, 'baseline': baseline,
    'reason': 'Original011 needs qualified actual PDF rendering. Existing owner adopts exact reviewed behavior-preserving native supervisor extraction; new runner identity requires genuine current qualification. Affected owners reconciled; all six criteria/category preserved.'})
contract = json.loads((BASE/'contract-G5-NATIVE-round4.json').read_text())
contract.update(role=role, baseline=baseline_ref(sid), inputs=baseline['inputs'], writes=baseline['writes'],
    instructions=instructions, additional_context=selected, stop=baseline['stop'], deliverable=baseline['deliverable'])
cp = save('contract-G5-NATIVE-round5.json', contract)
runtime = copy.deepcopy(a['runtime'])
runtime['evidence'] = [ref(save('native-G5-NATIVE-round5.json', {
    'observation': 'Actual delivery native completed and reconciled459; original native/target actual completions remain reconciled416/425; root/manager active and two slots available. Same current G5-NATIVE identity selected for non-waking input handoff.',
    'inheritance': 'Same native exact model/effort; no overrides. Fresh user agents configuration contains no agent overrides.',
    'scope': 'Exact reviewed shared correction plus genuinely affected native qualification, not scientific work or PDF implementation.'}))]
fit = copy.deepcopy(a['fit'])
fit.update(writes=baseline['writes'], deliverable=baseline['deliverable'], stop=baseline['stop'])
context = [baseline_ref(sid), *baseline['inputs'], ref(cp)]
save('inputs-handoff-G5-NATIVE-round5-pending.json', {'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': runtime, 'context': context, 'reason': 'Exact reviewed supervisor extraction for native PDF interface; same native owner, new live runner/current qualification bindings, preserved criteria and source science.'})
print(json.dumps({'revision': state()['revision'], 'contract': ref(cp), 'selected': len(selected), 'context': context}))
