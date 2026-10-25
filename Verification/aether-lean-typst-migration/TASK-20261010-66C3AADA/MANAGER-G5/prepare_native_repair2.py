"""Bind the independently observed same-package resolution repair to its owner."""
from team import *

sid, aid = 'NATIVE-TRUST', 'G5-NATIVE'
s = state()
assert s['revision'] == 385
a = s['orchestration']['assignments'][aid]
assert a['state'] == 'completed'
assert s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state'] == 'completed'
cat = json.loads(subprocess.check_output([PYTHON, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', '--repo-root', '.', 'list', '--format', 'json'], text=True))
assert cat['fingerprint'] == '1699c2642f0a569e903a01fe979c8b57663e2c78c37de6d179e9df3911cf188d'
cr = ref(save('catalog-G5-NATIVE-round2.json', cat))
role = copy.deepcopy(a['role'])
role['catalog'] = cr
w = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PROJECTOR-TARGETS/'
selected = [ref(p) for p in (
    w + 'result.json', w + 'independent-consumer-defect.json',
    str(BASE.relative_to(ROOT)) + '/projector-targets-partial-inspection.json',
    '.sys4ai/physics/runtime/lean-4.34.0-darwin_aarch64/src/lean/Lean/Util/Path.lean',
    'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean',
    w + 'template02/AEtherFlow/GRBenchmark/RestSpace.lean',
    w + 'native-shared-compile01/execution.json', w + 'native-shared-export01/execution.json',
    w + 'native-template-compile02/execution.json', w + 'native-template-export02/execution.json',
    str(BASE.relative_to(ROOT)) + '/native-review-snapshot03/review.json',
    'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-NATIVE/result.json',
)]
instructions = (
    'Return to the SAME G5-NATIVE identity for the narrow independently reproduced TASK-008 object-resolution defect. '
    'All six original NATIVE-TRUST criteria remain mandatory; prior verification377 is historical during this correction. '
    'Read the full new contract, original contract/input packet, revised baseline, exact selected failure/inspection/source references, SOUL and both current role files; acknowledge exact hashes and wait for the manager read gate before writes or native work. '
    'Lean picks the first search root containing the top-level package directory. Therefore separate object roots with AEtherFlow modules shadow each other. Implement a unified read-only object view with explicit authenticated source-to-view mappings, exact byte and module identity checks, collision rejection, no symlink/alias substitution and no candidate staging/write overlap. '
    'Support BOTH trusted export/replay and compilation using multiple same-namespace dependencies. Preserve closed bounded record schemas, deterministic exact native context, independently produced object roots, full complete-module/dependency audit and pure readers that never launch native commands. Do not widen to recursive mutable project reads. '
    'Prefer the existing run_confined.py boundary/profile/exporter unchanged. Existing grants remain for compatibility with the qualifier route, not speculative changes; if this correction concretely requires a boundary/profile/exporter edit, report the reason and exact affected checks first. No resource increase absent actual measured failing operation. '
    'Use small operational fixtures sharing one top-level namespace to exercise compilation, export and replay, plus focused collision, mapping tamper, module/byte mismatch and write-overlap rejection. Reopen unchanged qualification evidence where final bindings permit it; only affected checks need rerun. Do not relabel old stale execution leaves as current. '
    'Preserve every old result/guide/check/failure path and produce versioned result-round2.json, guide-round2.md and new checks. Return all six exact criterion dispositions, live changed refs, current checks, historical applicability limits and preservation evidence. '
    'The failed real target run remains preserved. You may read its authenticated objects as source inputs and, if useful, reproduce the formerly failing operation into YOUR granted new evidence paths, but do not write the target worker namespace or scientific sources. No target approval, real projector solving, Gate A acceptance or production calibration in this repair. '
    'RestProjectorModel.lean and template02 theorem text are fixed exact inputs and must remain unchanged. Keep current accepted AEtherFlow root unchanged. The independent target owner resumes only after manager current NATIVE verification. '
    'Use the existing registered collaboration policy at all four checkpoints, post the new failure disposition and preserve prior material discussions. No nested agents, Task/plan/role/knowledge mutations, fetch/provisioning, Git or publication. Stop after current bounded repair evidence or a concrete unsupported gate.'
)
packet = save('inputs-G5-NATIVE-round2.json', {
    'prior_input': ref(str(BASE.relative_to(ROOT)) + '/inputs-G5-NATIVE.json'),
    'prior_contract': ref(str(BASE.relative_to(ROOT)) + '/contract-G5-NATIVE.json'),
    'selected_inputs': selected,
    'instructions': instructions,
    'scope': 'Focused 008 repair under the unchanged grouped007/008 category and six criteria. Original009 target/proof/model work remains separate.'
})
bl = copy.deepcopy(s['orchestration']['subtasks'][sid]['baseline'])
bl['inputs'].append(ref(packet))
event('subtask.revise', {'subtask_id': sid, 'baseline': bl, 'reason': 'Independent target producer proved same-package object roots shadow one another in pinned Lean. Both owners are actually completed and reconciled. Preserve six original criteria and old verification; repair and reverify the affected formal adapter before target rebind.'})
contract = json.loads((BASE / 'contract-G5-NATIVE.json').read_text())
contract.update(role=role, baseline=baseline_ref(sid), inputs=bl['inputs'], instructions=instructions)
contract['additional_context'] = selected
cp = save('contract-G5-NATIVE-round2.json', contract)
nr = ref(save('native-G5-NATIVE-round2.json', {
    'observation': 'Actual collaboration.list_agents observed G5-NATIVE and G5-PROJECTOR-TARGETS completed before this handoff. Root and current manager are active; two slots remain from four total.',
    'inheritance': 'Same native identity and unchanged settings; original verified full-history exact parent model/effort inheritance remains in force. No new spawn or override.',
    'role_fit': 'Fresh current paired physics-delivery-engineer covers the existing confined provenance adapter. No scientific authoring or broader project role is needed.'
}))
runtime = copy.deepcopy(a['runtime'])
runtime['evidence'] = [nr]
context = [baseline_ref(sid), *bl['inputs'], ref(cp)]
payload = {'assignment_id': aid, 'role': role, 'fit': a['fit'], 'runtime': runtime,
           'context': context, 'reason': 'Current same-native round2 correction for independently observed namespace-root defect; prior completed owner and exact input-before-wake protocol.'}
save('inputs-handoff-G5-NATIVE-round2-pending.json', payload)
print(json.dumps({'revision': state()['revision'], 'contract': ref(cp), 'context': context}))
