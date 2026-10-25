"""Rebind the existing delivery owner for the observed pilot timing defect."""
from team import *

sid, aid = 'NATIVE-DELIVERY', 'G5-NATIVE-DELIVERY'
s = state()
assert s['revision'] == 506
a = s['orchestration']['assignments'][aid]
assert a['state'] == 'completed'
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
w = v + 'work/' + aid
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
assert cat['fingerprint'] == '1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
role = copy.deepcopy(a['role'])
role['catalog'] = ref(save('catalog-G5-NATIVE-DELIVERY-round3.json', cat))
assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
assert ref(role['role_path'])['sha256'] == role['role_sha256']
selected = [artifact_ref(x) for x in ['G5-IF-PROPOSAL', 'G5-RECORDS-RESULT', 'G5-NATIVE-R5-RESULT', 'G5-NATIVE-DELIVERY-R2-RESULT']]
selected += [ref(x) for x in [
    'tools/physics/build.py', 'tools/physics/native_delivery.py', 'tools/physics/native_pdf.py',
    'tools/physics/run_confined.py', 'tools/physics/source_records.py', 'tools/physics/records_v2.py',
    'tools/physics/schema/native-delivery-v1.json', 'tests/physics/test_changed_delivery_adapter.py',
    'control_records/physics/native-delivery-profiles/delivery-r2.json',
    'control_records/physics/native-delivery-profiles/pdf-r2b.json',
    'control_records/physics/native-profiles/initial-v1-output-interim256-r5.json',
    v + 'work/G5-NATIVE/boundary-qualification-r5.json',
    w + '/pdf-qualification-r2b/qualification.json', w + '/guide-round2.md',
    v + 'MANAGER-G5/native-delivery-round2-inspection.json',
    v + 'MANAGER-G5/native-delivery-round2-manager-assessment.json']]
ops = []
for suffix, name, fields in [('G5-PROJECTOR-A', 'delivery-gate01.json', ['failure', 'compile_observation', 'query_observation']),
                            ('G5-PROJECTOR-B', 'draft01-operational-gate.json', ['failure', 'build_result', 'compile_run', 'query_run'])]:
    path = str((TASKDIR / 'artifacts/orchestration/work' / suffix / name).relative_to(ROOT))
    gate = json.loads((ROOT / path).read_text())
    ops += [ref(path)] + [gate[k] for k in fields]
for item in ops:
    assert ref(item['path']) == item
selected += ops
instructions = '''Resume the SAME G5-NATIVE-DELIVERY for a narrow correction of the actual original009 draft delivery timing failure. Both independent Typst compilations passed; both label queries timed out after approximately0.059s; no complete draft/PDF review exists. Preserve the failed attempts and sealed source/candidate bodies. The cumulative deadline begins before NativeSession construction; exact issued query budgets and host preflight phase costs are not yet measured. Measure those costs and remaining-budget values before choosing the smallest supported correction. Preserve the actual whole-document300000ms contract including all work it currently covers, native bounds, aggregate128MiB retained accounting, truthful status and actual query/PDF/all-page gates. Do not fix only the reported label or reset/exclude elapsed phases without a justified contract disposition through the manager.

Use current qualified R5 native execution and retained PDF qualification unchanged where applicable. source_records requires your fixed work root; it contains your earlier PDF qualification. Therefore you are NOT an eligible consumer of that writable PDF qualification. Do not weaken its exclusion, impersonate another assignment, use qualification-only PDF processing as production, relocate evidence or change protected shared scope semantics. Pure phase profiling and focused deterministic lifecycle checks are permitted. Actual qualified Typst engineering measurements may use your own current native binding and non-scientific engineering sources, since native qualification is outside your writes. Complete genuine PDF delivery will subsequently be exercised by the separate existing solver consumers under fresh bindings; state this acceptance boundary exactly. No unchanged native/PDF qualification rerun is requested.

Product edits are limited to build.py, native_delivery.py, its internal schema, and focused delivery tests. Keep native_pdf.py, run_confined.py, source_records.py, formal_check.py, records_v2.py, all existing profiles/qualification/history, source science, canonical PDFs and family protected. Save new evidence only under your round3 directory or existing collaboration namespace; the fixed broader evidence grant exists solely for compatibility with admitted_scope, not authority to overwrite earlier records. If an actual shared-owner correction is necessary, stage precise preimage/candidate/diff in round3 and stop for owner routing. Do not create a new runner, substitute unconfined calls, raise limits, or bypass current admission/current-input checks. Preserve all four original011 criteria, including research_draft/incomplete notes, accepted-result dependency semantics, exact source/layout/accounting, and recovery/publication ordering.

Read complete contract, exact direct context and all selected inputs plus mandatory role guidance; send exact read hashes before work. Wait for assignment.reads admission, then perform the admitted collaboration checkpoint and await explicit substantive release. Keep scientific candidates and manifests sealed: only the explicitly selected operational gate/failure/run JSON leaves below solver namespaces may be read, and do not follow their source/manifest/PDF references. No nested agents, Task/plan/index/knowledge writes, Git or external publication. Return result-round3.json in round3 with source diffs/preimages, measured phase/budget findings, focused actual test results, exact retained qualification applicability and remaining separate-consumer test; stop all writes at handoff.'''
packet = save('inputs-G5-NATIVE-DELIVERY-round3.json', {'selected_inputs': selected, 'instructions': instructions,
    'scope': 'Observed pilot delivery timing correction; original011 criteria unchanged; separate-consumer PDF test remains required.',
    'prior_result': artifact_ref('G5-NATIVE-DELIVERY-R2-RESULT'), 'plan_revision': 144})
baseline = copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
baseline['inputs'] = [ref(packet) if 'inputs-G5-NATIVE-DELIVERY-round2.json' in x['path'] else x for x in baseline['inputs']]
baseline['writes'] = [w, 'tools/physics/build.py', 'tools/physics/native_delivery.py', 'tools/physics/schema/native-delivery-v1.json', 'tests/physics/test_changed_delivery_adapter.py']
baseline['protected'] += ['tools/physics/native_pdf.py', 'control_records/physics/native-delivery-profiles']
baseline['deliverable'] = 'Exact original011 timing correction with measured phase/remaining-budget evidence, focused tests and explicit separate-consumer PDF applicability; new round3/result-round3.json.'
baseline['stop'] = 'Bounded delivery correction and engineering evidence complete, or exact shared-owner defect staged; stop writes and return remaining consumer gate.'
event('subtask.revise', {'subtask_id': sid, 'baseline': baseline, 'reason': 'Both original009 consumers observed current draft query timeout after successful compile. Reopen original011 exact criteria; retain native/PDF qualifications and sealed partials, require measured timing and bounded correction.'})
contract = json.loads((BASE / 'contract-G5-NATIVE-DELIVERY-round2.json').read_text())
contract.update(role=role, baseline=baseline_ref(sid), inputs=baseline['inputs'], instructions=instructions,
    additional_context=selected, writes=baseline['writes'], protected=baseline['protected'], deliverable=baseline['deliverable'], stop=baseline['stop'])
cp = save('contract-G5-NATIVE-DELIVERY-round3.json', contract)
runtime = copy.deepcopy(a['runtime'])
runtime['evidence'] = [ref(save('native-G5-NATIVE-DELIVERY-round3.json', {
    'observation': 'Actual collaboration.list_agents shows root/manager running and both solvers completed; native_delivery is omitted. Its exact canonical retained completed observation474 and stopped immutable result remain. Restore only that same native identity through supported input/followup route; no replacement or assumed running status.',
    'inheritance': 'Same native identity, unchanged verified inheritance and no overrides.', 'available_slots': 2}))]
fit = copy.deepcopy(a['fit']); fit.update(writes=baseline['writes'], deliverable=baseline['deliverable'], stop=baseline['stop'])
context = [baseline_ref(sid), *baseline['inputs'], ref(cp)]
save('inputs-handoff-G5-NATIVE-DELIVERY-round3-pending.json', {'assignment_id': aid, 'role': role, 'fit': fit,
    'runtime': runtime, 'context': context, 'reason': 'Existing owner corrects measured delivery timing defect with unchanged original criteria and retained protected qualification; fresh read admission before work.'})
print(json.dumps({'revision': state()['revision'], 'contract': ref(cp), 'packet': ref(packet), 'context': context, 'selected_count': len(selected)}), flush=True)
