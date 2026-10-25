"""Original TASK-011 implementation under accepted interfaces and current inputs."""
from prepare import *
from track_progress import call, PLAN

sid, aid = 'NATIVE-DELIVERY', 'G5-NATIVE-DELIVERY'
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
w = v + 'work/' + aid
s = state()
assert sid not in s['orchestration']['subtasks']
dependencies = ['RECORDS-ADMISSION', 'NATIVE-TRUST', 'PUBLICATION-INPUTS']
for dependency in dependencies:
    assert s['orchestration']['subtasks'][dependency]['verified']
plan = call(['show', PLAN])['data']['canonical']
unit = next(t for t in plan['tasks'] if t['task_id'] == 'TASK-011')
assert unit['status'] == 'in_progress'
assert next(t for t in plan['tasks'] if t['task_id'] == 'TASK-010')['status'] == 'completed'

sys.path.insert(0, str(ROOT / '.agents/skills/memory/scripts'))
import memory_packet
memory = memory_packet.build_packet(ROOT, task_path=str((TASKDIR / 'task.json').relative_to(ROOT)),
    execution_id='EXEC-LEAN-TYPST-20261010', generation=5, actor='/root/migration_manager_g5',
    record_ids=[], max_records=0, subtask_id=sid)
mr = memory_packet.freeze_packet(ROOT, memory, str((BASE / 'native-delivery-memory-context.json').relative_to(ROOT)),
    actor='/root/migration_manager_g5')
event('artifact.register', {'artifact_id': 'G5-NATIVE-DELIVERY-MEMORY', 'assignment_id': 'MANAGER-G5', 'source_path': mr['path']})
pp = policy(sid, {aid: 'worker'})
selected = [artifact_ref(name) for name in ['G5-IF-PROPOSAL', 'G5-RECORDS-RESULT',
    'G5-NATIVE-R4-RESULT', 'G5-RUNTIME-RESULT', 'G5-PUBLICATION-INPUTS-RESULT', 'G5-SEQUENCING-ADOPTION']]
paths = ['tools/physics/build.py', 'tools/physics/validate_delivery.py', 'tools/physics/run_confined.py',
    'tools/physics/source_records.py', 'tools/physics/records_v2.py', 'tools/physics/historical_records.py',
    'tools/physics/schema/artifact-manifest-v2.json', 'tests/physics/test_changed_delivery_adapter.py',
    'docs/physics-builds-and-recovery.md', 'control_records/physics/runtime-selection-v2.json',
    'control_records/physics/native-profiles/initial-v1-output-interim256-r3.json',
    v + 'work/G5-NATIVE/boundary-qualification-r3.json',
    v + 'work/RECORDS/producer-interfaces-v2.md',
    str((TASKDIR / 'artifacts/orchestration/work/G4-IF-SEN/accepted-contract.md').relative_to(ROOT)),
    str((TASKDIR / 'artifacts/orchestration/work/G4-IF-SEN/revalidation-contract.json').relative_to(ROOT)),
    str((TASKDIR / 'artifacts/orchestration/work/G5-IF-SEN/owner-adoption-map.json').relative_to(ROOT)),
    str((BASE / 'publication-inputs-inspection.json').relative_to(ROOT)),
    str((BASE / 'publication-inputs-manager-assessment.json').relative_to(ROOT)),
    str((BASE / 'native-delivery-preparation-r447.json').relative_to(ROOT)),
    str((BASE / 'native-delivery-instructions-draft.json').relative_to(ROOT))]
paths += ['aether-flow-ontology/publication/shared/' + name for name in
    ['paper.typ', 'notation.typ', 'bibliography.yml', 'pins.json', 'README.md']]
selected += [ref(path) for path in paths]
instructions = '\n\n'.join(json.loads((BASE / 'native-delivery-instructions-draft.json').read_text())['instructions'])
instructions += ('\n\nThe authoritative current baseline and this contract make the previously private draft instructions operative. '
    'The current qualified Typst profile may be consumed unchanged where applicable. New delivery profile/qualification records can '
    'live under the separately granted native-delivery-profiles directory and own evidence; they must not masquerade as an existing '
    'Lean native profile. Existing run_confined.py, validate_delivery.py, source_records.py, records_v2.py, research/schema files and '
    'stable normative docs are read-only in this first live interval. Stage any necessary changes to them and stop for exact current '
    'owner correction/revalidation. Preserve genuine source/profile identity checks; no monkeypatch or fabricated admission in live runs. '
    'New bounded internal delivery evidence schema can use native-delivery-v1.json without changing accepted artifact-v2 vocabulary. '
    'Use own evidence for isolated deterministic fixtures. No current canonical family or corpus PDF replacement is authorized in011. '
    'Prepare the actual publisher implementation and focused recovery checks; real publication remains later original units. '
    'The current Task helper offers read_task_json(folder) and state_capacity(state, folder) for its selected limits; inspect their '
    'actual APIs rather than assuming MAX_JSON_BYTES is this Task storage limit. No helper edits. '
    'Do not run a synthetic manuscript delivery. Actual changed PDF boundary probes, if needed, are engineering qualification only '
    'and must be clearly distinct from the future real pilot source/content/layout acceptance. '
    'Return full original four-criterion evidence, exact failed/pending gates and result.json. No final Task response or scientific acceptance.')
packet = save('inputs-G5-NATIVE-DELIVERY.json', {'selected_inputs': selected, 'instructions': instructions,
    'original_unit': unit, 'concurrency': 'No other product writer active. Current publication inputs frozen; original scientific solvers remain unstarted.'})
reads = ['SOUL.md', 'ROLE.md', 'SPECS.md', 'README.md', 'Policies', 'Roles', '.agents/skills', 'docs',
    str(TASKDIR.relative_to(ROOT)), v.rstrip('/'), 'Verification/aether-initialization',
    'aether-flow-ontology', 'Research', 'control_records/physics', 'tools/physics', 'tools/runtime',
    'tests/physics', '.sys4ai/physics', '.venv', 'project.json', 'document-ownership.json']
writes = [w, 'tools/physics/build.py', 'tools/physics/native_delivery.py', 'tools/physics/native_pdf.py',
    'tools/physics/schema/native-delivery-v1.json', 'tests/physics/test_changed_delivery_adapter.py',
    'control_records/physics/native-delivery-profiles']
baseline = {'objective': unit['action'], 'requirements': unit['requirement_ids'],
    'inputs': [pp, ref(packet), mr, ref(v + 'MANAGER-G3/frozen-approved-plan.json'), artifact_ref('G5-SEQUENCING-ADOPTION')],
    'dependencies': dependencies, 'criteria': unit['acceptance_criteria'], 'category': 'generic',
    'rationale': 'One accountable engineering implementation of the already accepted extra-complex interface design; all original011 lifecycle criteria remain intact. No new scientific argument or replacement design panel.',
    'reads': reads, 'writes': writes,
    'protected': ['Tasks', 'Roles', 'SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', 'Policies', '.agents/skills',
        'Research', 'aether-flow-ontology', '.sys4ai/physics', '.venv', 'tools/runtime',
        'tools/physics/refresh_publication.py', 'tools/physics/validate_delivery.py', 'tools/physics/run_confined.py',
        'tools/physics/source_records.py', 'tools/physics/records_v2.py', 'tools/physics/formal_check.py',
        'tools/physics/historical_records.py', 'tools/physics/validate_research.py', 'tools/physics/research_links.py',
        'tools/physics/schema/artifact-manifest-v2.json', 'tools/physics/schema/research-manifest-v2.json',
        'control_records/physics/native-profiles', 'control_records/physics/runtime-selection-v2.json', 'docs'],
    'authority': 'Current full-plan implementation, exact approved sequencing amendment and MANAGER-G5 delegation. Original011 engineering only, no corpus publication, provisioning, Git or knowledge authority.',
    'implementation_required': True,
    'deliverable': 'Native build/validation/promotion/publication implementation, bounded actual PDF runtime qualification as needed, focused checks and producer guide/result. Real pilot and corpus acceptance remain later units.',
    'stop': 'Exact original011 implementation and bounded evidence complete, or required shared-owner correction staged with concrete applicability gate; stop writes and return result.',
    'slots': [{'slot': 'WORKER', 'function': 'worker', 'perspective': 'Source-faithful native delivery systems engineering with exact current-owner, confinement and recovery contracts.', 'solver_slot': None}]}
event('subtask.define', {'subtask_id': sid, 'baseline': baseline})
reserve(sid, aid, 'WORKER', 'physics-delivery-engineer',
    'Narrow role explicitly covers systems/software engineering of native Typst/PDF provenance, confined execution and exact-request recovery; no new scientific content or role gap.',
    instructions=instructions, available_slots=2)
