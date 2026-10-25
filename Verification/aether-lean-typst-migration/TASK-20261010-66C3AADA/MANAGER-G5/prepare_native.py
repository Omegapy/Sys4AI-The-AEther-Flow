"""Freeze the authorized grouped original 007/008 implementation assignment."""
from prepare import *

sid, aid = 'NATIVE-TRUST', 'G5-NATIVE'
original = json.loads((ROOT / 'Verification/aether-lean-typst-migration' / TASK / 'MANAGER-G3/frozen-approved-plan.json').read_text())
# The immutable plan snapshot has its canonical plan directly at top level.
assert 'tasks' in original
units = [t for t in original['tasks'] if t['task_id'] in ('TASK-007', 'TASK-008')]
assert len(units) == 2
pp = policy(sid, {aid: 'worker'})
task_work = 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/'
verification = 'Verification/aether-lean-typst-migration/' + TASK + '/'
selected = [artifact_ref(x) for x in ('G5-IF-PROPOSAL', 'G5-IF-IMPL-RESULT', 'G5-RECORDS-RESULT', 'G5-RUNTIME-RESULT', 'G5-ROLE-RESULT')]
selected += [ref(x) for x in (
    task_work + 'G4-IF-SEN/accepted-contract.md',
    verification + 'MANAGER-G4/formal-implementation-notes.md',
    verification + 'work/RECORDS/producer-interfaces-v2.md',
    verification + 'MANAGER-G5/runtime-inspection.json',
    verification + 'MANAGER-G5/records-inspection.json',
    verification + 'MANAGER-G5/role-inspection.json',
    'control_records/physics/runtime-selection-v2.json',
)]
instructions = (
    'Implement original TASK-007 first, then TASK-008 under all six original criteria and the entire accepted interface/trust contract. '
    'Use actual prepared pinned runtimes without fetch, lake update, provisioning, repeated compatibility proof or package mutation. '
    'Inspect installed version-specific import/replay sources and the exact runtime evidence. Implement native Lean/Lake AND Typst confinement through the existing physics execution owner, actual denied read/write/network probes, bounded cancellation/terminal reaping including owned Lake descendants, and truthful sampled aggregate resource evidence. '
    'Preserve the historical TeX profile and receipts. Initial conservative limits are explicit; real projector Gate A and final measured pilot limits remain TASK-009. '
    'Implement trusted elaborated declaration export and pure formal_check.validate_statement/validate_record consumers, using closed bounded runtime leaves, exact source/kind/type/universe/body/origin and complete relevant environment authentication. No names-only axiom trust, regex proof acceptance, arbitrary dictionary leaf, recursion into records_v2 formal consumers or compiler invocation from reads. '
    'Qualify candidate initializer/plugin/extension/hook/foreign-code nonexecution in trusted export/replay. Candidate stdout is never acceptance. Freeze trusted closure independent of candidate process writes. Missing premises/model-existence review must fail acceptance independently of axiom reporting. '
    'Do not claim the scientific pilot, production proof acceptance or final limits passed in this unit. Supply usable admitted producer APIs for the subsequent real pilot. Preserve accepted schema vocabulary and all prior verified live files except granted run_confined.py adaptation. '
    'The historical run_confined.py source_records pin is stale against the already verified current helper; the explicit execution-adapter grant permits its exact current pin update, not editing source_records.py. '
    'Any genuinely required additional existing-source edit must be reported with affected prior result before editing. New profiles/evidence are immutable versioned leaves, with no cyclic hashes. '
    'Keep accepted AEtherFlow root free of incomplete/candidate imports; no source ontology law/type or new scientific premise belongs here. '
    'Use focused boundary and contract checks only; retain failed logs and exact failure diagnoses. Measure direct changed/check file sizes against 250000 bytes before handoff. '
    'Read SOUL, both assigned role files, full contract and every direct context input; acknowledge exact hashes and wait for manager receipt/read gate before work or writes. Then perform all four collaboration checkpoints and return result.json with all six criterion rows, exact live changed refs, check refs, limitations and preserved-state inventory. No nested agents or canonical Task/role/knowledge writes.'
)
packet = save('inputs-G5-NATIVE.json', {'original_units': units, 'selected_inputs': selected, 'instructions': instructions,
    'scope_boundary': '007/008 implementation only; actual scientific pilot and Gate A remain original009 with complete extra-complex category team. Native delivery lifecycle is later011. New profile qualification does not modify prior runtime-selection or historical TeX profile.'})
work = verification + 'work/' + aid
bl = {
    'objective': 'Implement and qualify native Lean/Lake/Typst confinement and trusted Lean export/formal evidence adapters for original TASK-007/008.',
    'requirements': list(dict.fromkeys(y for x in units for y in x['requirement_ids'])),
    'inputs': [pp, ref(packet), ref(verification + 'MANAGER-G3/frozen-approved-plan.json')],
    'dependencies': ['INTERFACES', 'RECORDS-ADMISSION', 'RUNTIME', 'ROLE-CUTOVER-PREP'],
    'criteria': [y for x in units for y in x['acceptance_criteria']],
    'category': 'generic',
    'rationale': 'Authorized grouped implementation of the already accepted extra-complex trust contract; one accountable execution worker preserves all original 007/008 criteria and internal order, with scientific pilot acceptance reserved to the original009 team.',
    'reads': ['SOUL.md', 'ROLE.md', 'SPECS.md', 'README.md', 'Policies', 'Roles', '.agents/skills', 'docs', 'TRDs', 'Implementation_Plans', str(TASKDIR.relative_to(ROOT)), verification.rstrip('/'), 'control_records/physics', 'tools/physics', 'tools/runtime', 'tests/physics', 'aether-flow-ontology/lean', '.sys4ai/physics', '.venv', 'document-ownership.json', 'project.json', 'ontology-advanced.yaml'],
    'writes': [work, 'tools/physics/run_confined.py', 'tools/physics/formal_check.py', 'tools/physics/schema/formal-runtime-v1.json', 'aether-flow-ontology/lean/Tools/Export.lean', 'aether-flow-ontology/lean/AEtherFlow.lean', 'control_records/physics/native-profiles', '.sys4ai/physics/native-trusted', 'tests/physics/test_changed_delivery_adapter.py', 'tests/physics/test_native_formal_adapter.py'],
    'protected': ['Tasks', 'Roles', 'SOUL.md', 'AGENTS.md', 'ROLE.md', 'Policies', '.agents/skills', 'Research', 'tools/physics/source_records.py', 'tools/physics/records_v2.py', 'tools/physics/schema/research-manifest-v2.json', 'tools/physics/schema/artifact-manifest-v2.json', 'control_records/physics/tool-profile.json', 'control_records/physics/runtime-selection-v2.json', 'aether-flow-ontology/lean/lean-toolchain', 'aether-flow-ontology/lean/lakefile.toml', 'aether-flow-ontology/lean/lake-manifest.json', '.sys4ai/physics/runtime'],
    'authority': 'Explicit full-plan implementation and exact MANAGER-G5 grouped007/008 delegation; ordinary product writes only within this grant, no installation/external publication/Git actions.',
    'implementation_required': False,
    'deliverable': 'Working native boundary and trusted formal adapter/exporter, actual host qualification and focused contract evidence, all six criterion dispositions with exact changed/check references and explicit pilot-dependent limits.',
    'stop': 'All six implementation criteria evidenced within their original scope, or preserve and report a concrete unsupported gate requiring manager input; no scientific pilot execution or later production units.',
    'slots': [{'slot': 'WORKER', 'function': 'worker', 'perspective': 'Systems/software implementation of the accepted trust and provenance contract with physics-preservation duties.', 'solver_slot': None}],
}
event('subtask.define', {'subtask_id': sid, 'baseline': bl})
reserve(sid, aid, 'WORKER', 'physics-delivery-engineer', 'Narrowest current role explicitly covers confined build execution, resource limits and exact-request provenance engineering. No scientific authoring or argument is assigned; project-sub-agent would be broader.', instructions=instructions)
