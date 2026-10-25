"""Rebind the same generic native adapter owner for the actual name gate."""
from team import *

s = state()
assert s['revision'] == 530
sid, aid = 'NATIVE-TRUST', 'G5-NATIVE'
a = s['orchestration']['assignments'][aid]
assert a['state'] == 'completed' and a['native_id'] == '/root/migration_manager_g5/native_trust'
assert s['orchestration']['subtasks']['NATIVE-DELIVERY']['verified'][-1]['result_id'] == 'G5-RESULT-NATIVE-DELIVERY-R3'
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
assert cat['fingerprint'] == '1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
role = copy.deepcopy(a['role'])
role['catalog'] = ref(save('catalog-G5-NATIVE-round6.json', cat))
for key in ['agents', 'role']:
    assert ref(role[key + '_path'])['sha256'] == role[key + '_sha256']
selected = [artifact_ref('G5-NATIVE-R5-RESULT'), artifact_ref('G5-TASK-TRAVERSAL-ADOPTION')]
selected += [ref(p) for p in [
    v + 'MANAGER-G5/projector-b-formal-operational-diagnosis01.json',
    v + 'MANAGER-G5/native-round5-inspection.json',
    v + 'MANAGER-G5/native-round5-manager-assessment.json',
    v + 'work/G5-NATIVE/guide-round5.md',
    v + 'work/G5-NATIVE/boundary-qualification-r5.json',
    v + 'work/G5-NATIVE/import-qualification-r5.json',
    'tools/physics/formal_check.py', 'tools/physics/run_confined.py',
    'tools/physics/source_records.py', 'tools/physics/schema/formal-runtime-v1.json',
    'tests/physics/test_native_formal_adapter.py', 'aether-flow-ontology/lean/Tools/Export.lean',
    'control_records/physics/native-profiles/initial-v1-output-interim256-r5.json',
    '.sys4ai/physics/runtime/lean-4.34.0-darwin_aarch64/src/lean/Init/Meta/Defs.lean',
    '.sys4ai/physics/runtime/lean-4.34.0-darwin_aarch64/src/lean/Init/Data/ToString/Name.lean']]
instructions = (
    'Resume SAME G5-NATIVE, generic owner of original007/008, with unchanged six criteria and inherited settings. Read complete current contract/context and every selected input plus SOUL/pair/required policies/skills. Send exact current hashes via send_message, then remain live in wait_agent for assignment.reads and admitted collaboration checkpoint before substantive work. Do not final-return solely while waiting for read admission. '
    'The actual B trusted lookup reached formal_missing_declaration_report:6667 optional requests,11 reported missing,1 literal mismatch. Manager diagnosis is deliberately aggregate-only. Root independently found the unmatched reported public marker [anonymous], with no empty/dot-only/empty-quoted/whitespace-only requests. No candidate names, sources, proof bodies or raw output may be opened. Do not follow diagnosis raw_export_path or links into either solver namespace. '
    'Pinned Lean Name.toString documents non-roundtripping numeric/anonymous/closing-guillemet names and disabled escaping for inaccessible/macro-scope names; String.toName falls back to anonymous on parse failure. Current exporter parses each optional literal suffix via toName then emits parsed n.toString for missing. Diagnose with a small nonscientific synthetic Name/module reproducer through qualified current execution, distinguishing caller construction from exporter lookup/reporting. Send a concise observed cause and chosen interface correction when established; no new user permission is needed within this bounded scope. '
    'Prepare the smallest correct request/name representation repair in Export.lean and/or formal_check.py, with focused tests. At a coherent checkpoint send exact staged source/diff/preimage hashes and synthetic findings for manager/root technical review before live adoption; retain current ownership and wait for that review release. This is a technical review within existing authorized implementation, not a new user permission request. Preserve complete structural Name identity/authentication (including str/num/anonymous distinctions), unambiguous lookup/collision rejection, exact selected/missing accounting, full candidate module/proof dependency closure and kernel checks. Do not merely loosen missing to accept arbitrary strings, filter troublesome owned helper requests, conflate display names, silently drop declarations, or assume toString/toName universally roundtrips. _compare_environment requires each new local helper to be absent from frozen declarations and explicitly present in frozen missing; preserve that gate and protected target/shared semantics. '
    'Use source diagnosis first, then bounded actual synthetic exporter/consumer checks. Preserve failing reproducer and old source/test preimages. Demonstrate the failing representation now works, malformed/ambiguous/mismatched requests fail closed, and candidate-local helper authentication remains intact. Reuse prior unaffected16-test evidence; run the affected focused suite and a small current operational helper/import check if needed by actual changed bindings, not a broad new campaign. '
    'Retain exact R5 runner/profile and OS boundary/PDF qualifications. No runner, resource caps, native policy, runtime inventory, provisioning, toolchain, schema or PDF changes. If Export.lean changes, refresh genuinely affected import/export trust evidence under own current admission using new immutable tags and current exporter; never relabel old exporter-bound leaves. If adapter changes, identify exact downstream environment/target approvals requiring their genuine owners to refresh. Do not refresh scientific targets/approvals or write other namespaces yourself. Stop/report an essential schema/shared-owner change before editing outside scope. '
    'Write only formal_check.py, Tools/Export.lean, focused test_native_formal_adapter.py and new own round6 evidence/collaboration. All old own profiles/qualification/proof/run leaves remain immutable; old broad read grant does not authorize sealed scientific work. No tasks/plans/roles/guard/knowledge/Git/external publication or nested agents. '
    'Four current collaboration checkpoints and precise affected-version notice; then return immutable result-round6.json/guide-round6.md with all six original criteria, exact code/test/evidence refs, actual applicability and stopped native handles/writes. This does not accept original009 science/model/PDF/negative/final calibration or remaining plan units.'
)
packet = save('inputs-G5-NATIVE-round6.json', {'selected_inputs': selected, 'instructions': instructions,
    'prior_contract': ref(v + 'MANAGER-G5/contract-G5-NATIVE-round5.json'),
    'scope': 'Actual formal request/name representation defect only; sealed candidates excluded and unchanged execution boundary retained.'})
bl = copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
bl['inputs'].append(ref(packet))
bl['writes'] = [v + 'work/G5-NATIVE', 'tools/physics/formal_check.py', 'aether-flow-ontology/lean/Tools/Export.lean', 'tests/physics/test_native_formal_adapter.py']
bl['deliverable'] = 'Nonscientific exact name-encoding diagnosis and bounded correction with affected current import/export/consumer evidence; immutable round6 result and downstream applicability.'
bl['stop'] = 'Actual name gate corrected with exact structural authentication and affected checks, or precise out-of-scope shared change identified; no scientific candidate or target adoption.'
event('subtask.revise', {'subtask_id': sid, 'baseline': bl,
    'reason': 'Actual original009 trusted lookup reveals non-roundtripping request/name reporting. Same completed native owner diagnoses and corrects bounded adapter/exporter interface; all six criteria/category and unchanged R5 boundary retained.'})
contract = json.loads((BASE / 'contract-G5-NATIVE-round5.json').read_text())
contract.update(role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], writes=bl['writes'],
    instructions=instructions, additional_context=selected, stop=bl['stop'], deliverable=bl['deliverable'])
cp = save('contract-G5-NATIVE-round6.json', contract)
runtime = copy.deepcopy(a['runtime'])
runtime['evidence'] = [ref(save('native-G5-NATIVE-round6.json', {
    'observation': 'Prior actual native_trust completion recorded465 remains retained. Current live roster observes root/manager running and delivery/consumer completed; old native handle omitted, not inferred running. Reconnect same retained ID only through supported input-before-wake and actual read acknowledgement.',
    'inheritance': 'Same actual native identity and exact inherited model/effort; no overrides or replacement. Two of four slots available.',
    'fit': 'Existing generic native-trust owner covers exact formal exporter/provenance interface engineering; no scientific authoring or review.'}))]
fit = copy.deepcopy(a['fit'])
fit.update(writes=bl['writes'], deliverable=bl['deliverable'], stop=bl['stop'])
context = [baseline_ref(sid), *bl['inputs'], ref(cp)]
save('inputs-handoff-G5-NATIVE-round6-pending.json', {'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': runtime, 'context': context, 'reason': 'Actual formal request/name encoding gate; current exact same-owner correction with preserved structural authentication and all original scope.'})
print(json.dumps({'revision': state()['revision'], 'contract': ref(cp), 'selected': len(selected), 'context': context}), flush=True)
