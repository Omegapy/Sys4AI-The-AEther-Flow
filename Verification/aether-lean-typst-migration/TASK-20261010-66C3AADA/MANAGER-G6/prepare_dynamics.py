"""Prepare the original Dynamics Task only after verified Geometry completion."""

from copy import deepcopy
import json
import sys

from collect_geometry_G05T_public import RESULT_ID as GEOMETRY_RESULT
from collect_geometry_reviews import put
from geometry_board import preserve
from inspect_dynamics_inputs import UNIT
from prepare_geometry import PLAN, deduplicate, load, rel
from record_geometry_plan_closure import owner as plan_owner
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, read, ref, state, task_state


SID = 'DYNAMICS'
PREPARED = MANAGER / 'dynamics-prepared.json'
PERSPECTIVES = {
    'A': 'Independent Dynamics solution centered on the variational and tensor derivation, dependency-ordered exact Lean support, and complete source correspondence and Typst.',
    'B': 'Independent Dynamics solution centered on specified matter, observable weak-field assumptions, proof scope, and complete scientific source correspondence and Typst.',
    'RA': 'Independent mapped assessment of the complete candidate A formal, scientific and native source duties.',
    'RB': 'Independent mapped assessment of the complete candidate B formal, scientific and native source duties.',
    'SEN': 'One coherent selection preserving all source claims, exact proof boundaries and material findings in both reviewed candidates.',
    'IMPL': 'Implement the exact accepted current Dynamics selection and return attributable integrated verification and qualified native draft evidence.',
}


def start_plan():
    task = state()
    head = ref(TASK)
    previous = load(ref(MANAGER / 'geometry-managed-plan-closure-r489.json'))
    assert previous['task'] == head and previous['task_revision'] == task['revision']
    assert previous['plan'] == ref(PLAN) and previous['plan_revision'] == 489
    result, _ = plan_owner('update-task', UNIT, receipt_label='dynamics', payload={
        'patch': {'status': 'in_progress'}, 'confirmed': True,
        'authority_basis': 'The user explicitly resumed the full original migration. The confirmed generation 6 manager is starting dependency-ready TASK-017 through the installed managed Plan owner after verified TASK-015 and TASK-016 completion.',
        'summary': 'Start original TASK-017 Dynamics after verified Foundations and Geometry completion.',
    })
    assert result['plan']['revision'] == 490 and result['plan']['canonical_committed']
    plan_ref = ref(PLAN)
    plan = load(plan_ref)
    units = {u['task_id']: u for u in plan['tasks']}
    assert len(plan['requirements']) == 33 and len(units) == 34
    assert all(units[s]['status'] == 'completed' for s in units[UNIT]['dependencies'])
    assert units[UNIT]['status'] == plan['status'] == 'in_progress' and ref(TASK) == head
    print(json.dumps({'task': head, 'plan': plan_ref, 'active_unit': UNIT, 'units_complete': 16}), flush=True)


def prepare():
    task = state()
    o = task['orchestration']
    head, plan_ref = ref(TASK), ref(PLAN)
    assert task['status'] == 'open' and o['stage'] == 'active' and SID not in o['subtasks']
    assert not task_state.orch.unresolved(o, manager=False)
    plan = load(plan_ref)
    units = {u['task_id']: u for u in plan['tasks']}
    unit = units[UNIT]
    assert len(units) == 34 and len(plan['requirements']) == 33
    assert plan['status'] == unit['status'] == 'in_progress' and unit['dependencies'] == ['TASK-015', 'TASK-016']
    assert all(units[dependency]['status'] == 'completed' for dependency in unit['dependencies'])

    @task_state.orch.versioned
    def verified(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return {sid: task_state.orch.verified_current(o, sid, value, ROOT, TASK_DIR)
                    for sid in ('FOUNDATIONS', 'GEOMETRY', 'CORPUS-INVENTORY', 'NATIVE-PROOF-MEMORY', 'PDF-RUNNER-PIN-REFRESH')}

    prior = verified(task)
    assert prior['FOUNDATIONS']['result_id'] == 'G6-RESULT-FOUNDATIONS-INTEGRATED-R6'
    assert prior['GEOMETRY']['result_id'] == GEOMETRY_RESULT
    artifacts = {sid: [artifact(task, aid) for aid in o['results'][decision['result_id']]['artifact_ids']] for sid, decision in prior.items()}
    foundation = load(artifacts['FOUNDATIONS'][0])
    geometry_inspection = next(ref for ref in prior['GEOMETRY']['inspection'] if 'geometry-final-manager-verification-' in ref['path'])
    geometry = load(geometry_inspection)
    geometry_formal = load(geometry['formal_dispositions'])
    delivery_ref = geometry['exact_delivery_inspection']
    geometry_delivery = load(delivery_ref)
    assert geometry['all_owned_processes_stopped'] and not geometry['material_threads']
    proof = load(artifacts['NATIVE-PROOF-MEMORY'][0])
    pdf = load(artifacts['PDF-RUNNER-PIN-REFRESH'][0])
    assert proof['profile'] == pdf['native_profile']
    assert (proof['limits']['total_seconds'], proof['limits']['observed_rss_bytes']) == (300, 8 << 30)
    assert (pdf['delivery_limits']['total_milliseconds'], pdf['delivery_limits']['memory_bytes']) == (300_000, 4 << 30)
    native = {'proof_profile': proof['profile'], 'proof_boundary': proof['boundary'], 'import_qualification': proof['import_qualification'],
              'proof_limits': proof['limits'], 'delivery_profile': pdf['combined_runtime'], 'pdf_profile': pdf['profile'],
              'pdf_qualification': pdf['qualification'], 'pdf_profile_shards': pdf['profile_shards'], 'delivery_limits': pdf['delivery_limits']}
    previous = ref(MANAGER / 'dynamics-frozen-input-inspection-r1896.json')
    frozen = load(previous)
    assert frozen['status'] == 'exact_frozen_Dynamics_inputs_reopened'
    packet = load(frozen['packet'])
    assert packet['action'] == unit['action'] and packet['plan_dependencies'] == unit['dependencies']
    proposed = frozen['proposed_exclusive_writes']
    assert proposed == packet['proposed_exclusive_writes'] and len(set(proposed)) == len(proposed) == 14
    assert all(not (ROOT / path).exists() and not (ROOT / path).is_symlink() for path in proposed)

    source = ROOT / 'aether-flow-ontology/publication'
    shared = [p for p in sorted((source / 'shared').iterdir()) if p.is_file() and not p.name.startswith('.')]
    existing_reused_paths = [edge['home'] for edge in packet['dependency_reuse'] if (ROOT / edge['home']).is_file()]
    governance = ['SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', 'README.md', 'project.json', 'document-ownership.json',
                  'Policies/physics-research.md', 'Policies/physics-publication.md', '.agents/skills/communication/SKILL.md',
                  '.agents/skills/communication-physics-writing/SKILL.md',
                  '.agents/skills/communication-physics-writing/references/lean-typst-publication.md', '.agents/skills/collaborate/SKILL.md']
    selected = deduplicate([
        previous, *frozen['exact_source_evidence'], *[item for group in artifacts.values() for item in group],
        geometry_inspection, delivery_ref, geometry['formal_dispositions'], geometry_delivery['claim_dispositions'],
        *[geometry_formal[k] for k in ('current_public_record', 'target', 'scientific_review', 'nonvacuity_review') if geometry_formal.get(k)],
        foundation['current_manuscript'], foundation['correspondence_index'], *foundation['current_proof_records'].values(),
        *[native[key] for key in ('proof_profile', 'proof_boundary', 'import_qualification', 'delivery_profile', 'pdf_profile', 'pdf_qualification')],
        *native['pdf_profile_shards'], *[ref(path) for path in shared], *[ref(path) for path in existing_reused_paths],
        *[ref(path) for path in governance],
    ])
    for reference in selected:
        read(reference)
    counts = frozen['counts']
    immutable_unit = {k: v for k, v in unit.items() if k not in {'status', 'evidence', 'completed_at', 'blocker_reason', 'pause_reason', 'skip_reason', 'skip_authority'}}
    common = preserve(f'dynamics-common-inputs-r{task["revision"]}.json', {
        'kind': 'frozen_original_Dynamics_common_inputs', 'plan_boundary': plan_ref, 'original_unit': immutable_unit,
        'requirements': [r for r in plan['requirements'] if r['requirement_id'] in unit['requirement_ids']],
        'paper_packet': frozen['packet'], 'accepted_corpus_inventory': frozen['inventory'], 'counts': counts,
        'current_prerequisites': {sid: {'result_id': row['result_id'], 'artifacts': artifacts[sid], 'baseline': row['baseline']}
                                  for sid, row in prior.items()},
        'source_and_formal_evidence': selected, 'native': native, 'proposed_exclusive_writes': proposed,
        'matter_interface': frozen['matter_interface'], 'current_Geometry_scope': geometry['formal_dispositions'],
        'scientific_duties': [
            'Cover all 41 selected claims and 22 home obligations using exact source correspondence, defined assumptions, native proof support for well-specified mathematics or a precise retained individual duty and readable argument.',
            'Keep the adopted action, metric variation and boundary conditions, field equations, conservation and matter coupling distinct from a source-dynamics derivation. Retain the exact metric, curvature, sign, unit and matter assumptions.',
            'D02 requires a parameterized locally Lorentz-invariant matter interface. Healthy propagation, characteristics, stability, interactions and prediction domain require a specified matter model. Reopen exact current prerequisite scope; an absent later definition or a local candidate supplies only its recorded support.',
            'Preserve the measured observer relations, geometric-optics regime, weak-field limits and separate dark-energy specification from the original source. Keep each asserted recovery tied to its actual specified source structure.',
            'Port the complete exact native Dynamics content with stable labels, citations and source scopes. Inspect a current qualified draft. The final all-page family review and canonical PDF cutover belong to TASK-030 and TASK-031.',
            'Use actual current qualified Lean checks for each new formal claim. Retain individual defined mathematical and scientific duties and exact attempt/refusal evidence without treating compilation or replay alone as public theorem acceptance.',
        ],
    })

    sys.path.insert(0, str(ROOT / '.agents/skills/memory/scripts'))
    import memory_packet
    captured = memory_packet.build_packet(ROOT, task_path=rel(TASK), execution_id=o['execution_id'], generation=o['generation'],
                                          actor=ACTOR, record_ids=[], max_records=0, subtask_id=SID)
    memory = memory_packet.freeze_packet(ROOT, captured, rel(MANAGER / f'dynamics-memory-r{task["revision"]}.json'), actor=ACTOR)
    previous_baseline = o['subtasks']['GEOMETRY']['baseline']
    slots = deepcopy(previous_baseline['slots'])
    participants = {ASSIGNMENT: {'namespace': rel(MANAGER / 'boards/DYNAMICS/collaboration'), 'subtask_id': None}}
    implementer = MANAGER.parent / 'work/G6-DYNAMICS-IMPL'
    for row in slots:
        name = row['slot']
        row['perspective'] = PERSPECTIVES[name]
        aid = f'G6-DYNAMICS-{name}'
        work = implementer if name == 'IMPL' else TASK_DIR / 'artifacts/orchestration/work' / aid
        participants[aid] = {'namespace': rel(work / 'collaboration'), 'subtask_id': SID}
    previous_policy = load(artifact(task, 'G6-POLICY-GEOMETRY'))
    policy = preserve(f'dynamics-collaboration-policy-r{task["revision"]}.json', {**previous_policy, 'participants': participants,
                      'subtasks': {SID: {**previous_policy['subtasks']['GEOMETRY'], 'audience': list(participants)}}})
    protected = [p for p in previous_baseline['protected'] if p != rel(source / 'shared')]
    protected = list(dict.fromkeys([*protected, *[rel(p) for p in shared], *geometry_delivery['installed_sources']]))
    baseline = {
        'objective': unit['action'], 'requirements': unit['requirement_ids'], 'criteria': unit['acceptance_criteria'],
        'category': 'extra-complex', 'rationale': 'Independent variational, physical-model and exact native scientific review is required for the complete Dynamics result and manuscript.',
        'dependencies': ['FOUNDATIONS', 'GEOMETRY'], 'inputs': [policy, common, memory],
        'reads': list(dict.fromkeys([*governance, 'Roles', '.agents/skills', 'docs', 'tools/physics', 'tools/runtime', '.venv',
                                     'Research/Problems', 'control_records/physics', '.sys4ai/physics',
                                     'aether-flow-ontology/lean', *[r['path'] for r in selected]])),
        'writes': [*proposed, rel(implementer)], 'protected': protected,
        'authority': 'Original TASK-017 of the active approved migration, with exact current Foundations and Geometry dependencies. The later distinct implementer may write only accepted destinations and its own evidence.',
        'implementation_required': True, 'deliverable': 'Complete original Dynamics claim correspondence, exact current proof evidence or precise remaining duties, source-faithful editable Typst and a qualified research draft.',
        'stop': 'Return exact attributable handoff or preserve bounded partial evidence and identify the precise stopped operation. Reconcile all native processes before returning.',
        'slots': slots,
    }
    task_state.orch.baseline(baseline, ROOT)
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    print(json.dumps(preserve(PREPARED.name, {'task': head, 'plan': plan_ref, 'policy': policy, 'memory': memory,
                      'common': common, 'baseline_template': baseline, 'counts': counts})), flush=True)


def define():
    prepared = load(ref(PREPARED))
    task = state()
    assert prepared['plan'] == ref(PLAN) and task['status'] == 'open'
    for field in ('policy', 'memory'):
        aid = f'G6-{field.upper()}-DYNAMICS'
        source = prepared[field]
        if aid not in task['orchestration']['artifacts']:
            task = put(task, 'artifact.register', {'artifact_id': aid, 'assignment_id': ASSIGNMENT, 'source_path': source['path']},
                       f'Registered the exact Dynamics {field} input.', f'Exact input SHA-256 {source["sha256"]}.',
                       'Bind both independent Dynamics solvers to identical frozen input.')
        assert artifact(task, aid)['sha256'] == source['sha256']
    baseline = prepared['baseline_template']
    baseline['inputs'] = [artifact(task, 'G6-POLICY-DYNAMICS'), prepared['common'], artifact(task, 'G6-MEMORY-DYNAMICS')]
    if SID not in task['orchestration']['subtasks']:
        task = put(task, 'subtask.define', {'subtask_id': SID, 'baseline': baseline},
                   'Defined original TASK-017 Dynamics from verified Foundations and Geometry results.',
                   f'Exact 41-claim Dynamics common packet SHA-256 {prepared["common"]["sha256"]}.',
                   'Admit the two independent native Dynamics solvers under the current exact grants.')
    s = task['orchestration']['subtasks'][SID]
    assert s['baseline'] == baseline and s['round'] == 1
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'baseline': artifact(task, 'baseline_' + s['digest'])}), flush=True)


if __name__ == '__main__':
    {'start-plan': start_plan, 'prepare': prepare, 'define': define}[sys.argv[1]]()
