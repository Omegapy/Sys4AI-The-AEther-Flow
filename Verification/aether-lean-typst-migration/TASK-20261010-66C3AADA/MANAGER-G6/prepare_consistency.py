"""Open the original Consistency work unit from verified Dynamics and Geometry."""

from copy import deepcopy
import json
import sys

from collect_geometry_reviews import put
from geometry_board import preserve
from inspect_consistency_inputs import UNIT
from prepare_geometry import PLAN, deduplicate, load, rel
from record_geometry_plan_closure import owner as plan_owner
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, read, ref, state, task_state


SID = 'CONSISTENCY'
PREPARED = 'consistency-prepared.json'
PERSPECTIVES = {
    'A': 'Independently derive the background, first variation, gauge and reduced radiative equations and port their exact scientific source and evidence.',
    'B': 'Independently derive the constraint, mode count, reduced action, energy and hyperbolicity boundaries and port their exact scientific source and evidence.',
    'RA': 'Independently review complete candidate A against the exact scoped mathematical, scientific and native source criteria.',
    'RB': 'Independently review complete candidate B against the exact scoped mathematical, scientific and native source criteria.',
    'SEN': 'Synthesize both exact current reviewed solutions into one coherent complete Consistency source and formal disposition.',
    'IMPL': 'Install only the exact accepted Consistency sources and verify their fresh qualified integrated draft and evidence.',
}


def start_plan():
    task = state()
    current, plan_ref = ref(TASK), ref(PLAN)
    prior = load(ref(MANAGER / 'dynamics-managed-plan-closure-r492.json'))
    assert prior['task'] == current and prior['task_revision'] == task['revision']
    assert prior['plan'] == plan_ref and prior['plan_revision'] == 492
    result, _ = plan_owner('update-task', UNIT, receipt_label='consistency', payload={
        'patch': {'status': 'in_progress'}, 'confirmed': True,
        'authority_basis': ('The user resumed the complete migration. The confirmed generation 6 manager is starting '
                            'the original Consistency unit after verified Geometry and Dynamics completion.'),
        'summary': 'Start original TASK-018 Consistency after verified Geometry and Dynamics completion.',
    })
    assert result['plan']['canonical_committed'] and result['plan']['revision'] == 493
    current_plan = load(ref(PLAN))
    units = {unit['task_id']: unit for unit in current_plan['tasks']}
    assert current_plan['status'] == units[UNIT]['status'] == 'in_progress'
    assert len(units) == 34 and len(current_plan['requirements']) == 33
    assert all(units[dep]['status'] == 'completed' for dep in units[UNIT]['dependencies'])
    assert ref(TASK) == current
    print(json.dumps({'task': current, 'plan': ref(PLAN), 'unit': UNIT, 'units_complete': 17}), flush=True)


def prepare():
    task = state()
    o = task['orchestration']
    current, plan_ref = ref(TASK), ref(PLAN)
    plan = load(plan_ref)
    units = {unit['task_id']: unit for unit in plan['tasks']}
    unit = units[UNIT]
    assert task['status'] == 'open' and o['stage'] == 'active' and SID not in o['subtasks']
    assert not task_state.orch.unresolved(o, manager=False)
    assert len(units) == 34 and len(plan['requirements']) == 33
    assert unit['dependencies'] == ['TASK-016', 'TASK-017'] and unit['status'] == 'in_progress'
    assert all(units[dep]['status'] == 'completed' for dep in unit['dependencies'])

    @task_state.orch.versioned
    def verified(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return {sid: task_state.orch.verified_current(o, sid, value, ROOT, TASK_DIR)
                    for sid in ('FOUNDATIONS', 'GEOMETRY', 'DYNAMICS', 'CORPUS-INVENTORY', 'NATIVE-PROOF-MEMORY', 'PDF-RUNNER-PIN-REFRESH')}

    previous = verified(task)
    assert previous['DYNAMICS']['result_id'] == 'G6-RESULT-DYNAMICS-INTEGRATED-R1'
    support = {sid: [artifact(task, aid) for aid in o['results'][row['result_id']]['artifact_ids']]
               for sid, row in previous.items()}
    dynamics_ref, = [item for item in previous['DYNAMICS']['inspection'] if 'dynamics-final-manager-verification-' in item['path']]
    geometry_ref, = [item for item in previous['GEOMETRY']['inspection'] if 'geometry-final-manager-verification-' in item['path']]
    dynamics, geometry = load(dynamics_ref), load(geometry_ref)
    assert dynamics['all_owned_processes_stopped'] and geometry['all_owned_processes_stopped']
    assert not dynamics['material_threads'] and not geometry['material_threads']
    integrated = load(dynamics['exact_delivery_inspection'])
    geometry_delivery = load(geometry['exact_delivery_inspection'])
    foundation = load(support['FOUNDATIONS'][0])
    native_proof = load(support['NATIVE-PROOF-MEMORY'][0])
    delivery = load(support['PDF-RUNNER-PIN-REFRESH'][0])
    assert native_proof['profile'] == delivery['native_profile']
    assert (native_proof['limits']['total_seconds'], native_proof['limits']['observed_rss_bytes']) == (300, 8 << 30)
    assert (delivery['delivery_limits']['total_milliseconds'], delivery['delivery_limits']['memory_bytes']) == (300_000, 4 << 30)
    native = {'proof_profile': native_proof['profile'], 'proof_boundary': native_proof['boundary'],
              'import_qualification': native_proof['import_qualification'], 'proof_limits': native_proof['limits'],
              'delivery_profile': delivery['combined_runtime'], 'pdf_profile': delivery['profile'],
              'pdf_qualification': delivery['qualification'], 'pdf_profile_shards': delivery['profile_shards'],
              'delivery_limits': delivery['delivery_limits']}
    readiness = ref(MANAGER / 'consistency-frozen-input-inspection-r1954.json')
    frozen = load(readiness)
    packet = load(frozen['packet'])
    assert packet['action'] == unit['action'] and packet['plan_dependencies'] == unit['dependencies']
    destinations = packet['proposed_exclusive_writes']
    assert len(set(destinations)) == 9 and all(not (ROOT / path).exists() and not (ROOT / path).is_symlink() for path in destinations)
    shared = [path for path in sorted((ROOT / 'aether-flow-ontology/publication/shared').iterdir())
              if path.is_file() and not path.name.startswith('.')]
    reused = [row['home'] for row in packet['dependency_reuse'] if (ROOT / row['home']).is_file()]
    prior_base = o['subtasks']['DYNAMICS']['baseline']
    protected = list(dict.fromkeys([*prior_base['protected'], *map(rel, shared), *integrated['installed_sources'],
                                    *geometry_delivery['installed_sources']]))
    protected_files = [ref(path) for path in protected if (ROOT / path).is_file()]
    governance = ['SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', 'README.md', 'project.json', 'document-ownership.json',
                  'Policies/physics-research.md', 'Policies/physics-publication.md', '.agents/skills/communication/SKILL.md',
                  '.agents/skills/communication-physics-writing/SKILL.md',
                  '.agents/skills/communication-physics-writing/references/lean-typst-publication.md', '.agents/skills/collaborate/SKILL.md']
    sources = deduplicate([
        readiness, *frozen['exact_source_evidence'], *[leaf for leaves in support.values() for leaf in leaves],
        dynamics_ref, dynamics['exact_delivery_inspection'], dynamics['claim_dispositions'], dynamics['formal_dispositions'],
        integrated['draft']['correspondence'], geometry_ref, geometry['exact_delivery_inspection'], geometry['formal_dispositions'],
        geometry_delivery['claim_dispositions'], foundation['current_manuscript'], foundation['correspondence_index'],
        *foundation['current_proof_records'].values(),
        *[native[key] for key in ('proof_profile', 'proof_boundary', 'import_qualification', 'delivery_profile', 'pdf_profile', 'pdf_qualification')],
        *native['pdf_profile_shards'], *protected_files, *[ref(path) for path in shared], *[ref(path) for path in reused],
        *[ref(path) for path in governance],
    ])
    for source in sources:
        read(source)
    immutable = {k: v for k, v in unit.items() if k not in {'status', 'evidence', 'completed_at', 'blocker_reason', 'pause_reason', 'skip_reason', 'skip_authority'}}
    common = preserve(f'consistency-common-inputs-r{task["revision"]}.json', {
        'kind': 'frozen_original_Consistency_common_inputs', 'plan_boundary': plan_ref, 'original_unit': immutable,
        'requirements': [row for row in plan['requirements'] if row['requirement_id'] in unit['requirement_ids']],
        'paper_packet': frozen['packet'], 'accepted_corpus_inventory': frozen['inventory'], 'counts': frozen['counts'],
        'current_prerequisites': {sid: {'result_id': row['result_id'], 'artifacts': support[sid], 'baseline': row['baseline']}
                                  for sid, row in previous.items()},
        'source_and_formal_evidence': sources, 'native': native, 'proposed_exclusive_writes': destinations,
        'scientific_boundaries': frozen['scientific_boundaries'],
        'scientific_duties': [
            'Cover every frozen claim and each named home duty with exact current support or its precise individual mathematical or specification obligation and retained argument.',
            'Require a background solving the stated coupled equations. Keep Ricci-flat curvature and Minkowski vacuum conditions, trace reversal, and active diffeomorphism and de Donder scope explicit.',
            'Separate regular first-class ADM counting from a derivation of the constraints, and separate flat-vacuum SVT/TT existence and polarization from the two-amplitude finite example.',
            'Keep the action, reduced energy, sign, finite-wavenumber dispersion and hyperbolic local-evolution claims within their actual assumptions. Preserve all unresolved model, PDE and global boundaries.',
            'Preserve the original scientific text and equation roles, exact claim views, citations, figures where present, and native editable Typst with a qualified research draft. The family visual review and cutover retain their original later units.',
            'Retain all exact proof attempt evidence and inherited individual duties. Separate qualified Lean compilation and replay from public formal acceptance and the open source-to-GR derivation.',
        ],
    })

    sys.path.insert(0, str(ROOT / '.agents/skills/memory/scripts'))
    import memory_packet
    captured = memory_packet.build_packet(ROOT, task_path=rel(TASK), execution_id=o['execution_id'], generation=o['generation'],
                                          actor=ACTOR, record_ids=[], max_records=0, subtask_id=SID)
    memory = memory_packet.freeze_packet(ROOT, captured, rel(MANAGER / f'consistency-memory-r{task["revision"]}.json'), actor=ACTOR)
    slots = deepcopy(prior_base['slots'])
    participants = {ASSIGNMENT: {'namespace': rel(MANAGER / 'boards/CONSISTENCY/collaboration'), 'subtask_id': None}}
    implementation = MANAGER.parent / 'work/G6-CONSISTENCY-IMPL'
    for row in slots:
        slot = row['slot']
        row['perspective'] = PERSPECTIVES[slot]
        actor = f'G6-CONSISTENCY-{slot}'
        work = implementation if slot == 'IMPL' else TASK_DIR / 'artifacts/orchestration/work' / actor
        participants[actor] = {'namespace': rel(work / 'collaboration'), 'subtask_id': SID}
    previous_policy = load(artifact(task, 'G6-POLICY-DYNAMICS'))
    policy = preserve(f'consistency-collaboration-policy-r{task["revision"]}.json', {
        **previous_policy, 'participants': participants,
        'subtasks': {SID: {**previous_policy['subtasks']['DYNAMICS'], 'audience': list(participants)}},
    })
    baseline = {
        'objective': unit['action'], 'requirements': unit['requirement_ids'], 'criteria': unit['acceptance_criteria'],
        'category': 'extra-complex', 'rationale': 'Independent variational and constrained-evolution analysis and exact native review cover the complete Consistency result and manuscript.',
        'dependencies': ['GEOMETRY', 'DYNAMICS'], 'inputs': [policy, common, memory],
        'reads': list(dict.fromkeys([*governance, 'Roles', '.agents/skills', 'docs', 'tools/physics', 'tools/runtime', '.venv',
                                     'Research/Problems', 'control_records/physics', '.sys4ai/physics', 'aether-flow-ontology/lean',
                                     *[leaf['path'] for leaf in sources]])),
        'writes': [*destinations, rel(implementation)], 'protected': protected,
        'authority': 'Original TASK-018 of the active approved migration. Current Geometry and Dynamics evidence binds all approved input scope.',
        'implementation_required': True,
        'deliverable': 'Complete original Consistency claim correspondence, exact scoped formal evidence and retained individual duties, native editable Typst and qualified research draft.',
        'stop': 'Return exact attributable handoff or preserve bounded partial evidence and the precise stopped operation. Reconcile every native process.',
        'slots': slots,
    }
    task_state.orch.baseline(baseline, ROOT)
    assert ref(TASK) == current and ref(PLAN) == plan_ref
    result = preserve(PREPARED, {'task': current, 'plan': plan_ref, 'policy': policy, 'memory': memory,
                                 'common': common, 'baseline_template': baseline, 'exact_read_count': len(sources)})
    print(json.dumps(result), flush=True)


def define(*, scope=SID, prepared_name=PREPARED):
    prepared = load(ref(MANAGER / prepared_name))
    task = state()
    assert prepared['plan'] == ref(PLAN) and task['status'] == 'open'
    label = scope.title()
    common = load(prepared['common'])
    for field in ('policy', 'memory'):
        leaf = prepared[field]
        identifier = f'G6-{field.upper()}-{scope}'
        if identifier not in task['orchestration']['artifacts']:
            task = put(task, 'artifact.register', {'artifact_id': identifier, 'assignment_id': ASSIGNMENT, 'source_path': leaf['path']},
                       f'Registered the exact {label} {field} input.', f'Exact input SHA-256 {leaf["sha256"]}.',
                       f'Bind both independent {label} solvers to identical frozen input.')
        assert artifact(task, identifier)['sha256'] == leaf['sha256']
    baseline = prepared['baseline_template']
    baseline['inputs'] = [artifact(task, f'G6-POLICY-{scope}'), prepared['common'], artifact(task, f'G6-MEMORY-{scope}')]
    if scope not in task['orchestration']['subtasks']:
        unit = common['original_unit']['task_id']
        count = common['counts']['claims']
        task = put(task, 'subtask.define', {'subtask_id': scope, 'baseline': baseline},
                   f'Defined original {unit} from its verified prerequisites.',
                   f'Exact {count}-claim {label} common packet SHA-256 {prepared["common"]["sha256"]}.',
                   f'Admit the two independent {label} solvers under the exact common scope.')
    current = task['orchestration']['subtasks'][scope]
    assert current['baseline'] == baseline and current['round'] == 1
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'baseline': artifact(task, 'baseline_' + current['digest'])}), flush=True)


def prepare_imports():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from formal_check import _trusted_references

    current = state()
    head, plan = ref(TASK), ref(PLAN)
    dynamics = load(ref(MANAGER / 'dynamics-final-manager-verification-r1955.json'))
    integrated = load(dynamics['exact_delivery_inspection'])
    lineage = load(integrated['draft']['correspondence'])['originating_qualified_module_pairs']
    geometry = load(ref(MANAGER / 'geometry-final-manager-verification-r1896.json'))
    definition = load(geometry['exact_delivery_inspection'])['candidate_definition']['AEtherFlow.GRBenchmark.Curvature.ordered']
    imports = {name: row for name, row in lineage.items() if name.rsplit('.', 1)[1] in ('Action', 'Matter', 'MetricVariation', 'EinsteinEquation')}
    assert len(imports) == 4
    imports['AEtherFlow.GRBenchmark.Curvature'] = {
        'source': definition['canonical_source'], 'compile': definition['originating_compile'], 'replay': definition['originating_replay']}
    compilation = []
    observations = []
    for module, row in imports.items():
        build, replay = load(row['compile']), load(row['replay'])
        assert build['request']['module'] == replay['request']['module'] == module
        assert build['sources'] == replay['sources'] and build['sources'][0]['sha256'] == row['source']['sha256']
        assert ref(row['source']['path']) == row['source'] and replay['compile'] == row['compile']
        assert load(build['observation'])['status'] == load(replay['observation'])['status'] == 'passed'
        compilation.append(row['compile'])
        observations.extend((row['source'], row['replay'], replay['observation']))
    exact = deduplicate([*observations, *[leaf for leaf in _trusted_references(compilation) if not leaf['path'].startswith('/')]])
    assert ref(TASK) == head and ref(PLAN) == plan
    return preserve('consistency-accepted-import-support.json', {
        'kind': 'exact_optional_predecessor_Lean_import_support', 'task': head, 'plan': plan,
        'baseline': current['orchestration']['subtasks'][SID]['digest'], 'selected_modules': imports,
        'exact_references': exact,
        'scope': 'Use only where the actual Consistency construction depends on these exact previously verified modules. Their scientific and public formal statuses are carried from the original claims.',
    })


if __name__ == '__main__':
    mode = sys.argv[1]
    preparation = {'start-plan': start_plan, 'prepare': prepare, 'define': define}
    if mode in preparation:
        preparation[mode]()
    elif mode.endswith(('-senior', '-implementer')):
        import dynamics_integration_admission as integration

        phase, function = mode.split('-')
        slot = 'SEN' if function == 'senior' else 'IMPL'
        if phase == 'reserve':
            support = ref(MANAGER / 'consistency-accepted-import-support.json')
            integration.reserve(slot, scope=SID, import_support=support)
        else:
            assert phase in ('admit', 'release')
            integration.admission(slot, release=phase == 'release', scope_id=SID, unit_id=UNIT)
    else:
        import dynamics_solver_admission as solver

        if mode in ('reserve', 'reserve-review'):
            support = ref(MANAGER / 'consistency-accepted-import-support.json') if (MANAGER / 'consistency-accepted-import-support.json').exists() else prepare_imports()
            solver.reserve(reviews=mode.endswith('-review'), scope=SID, import_support=support)
        elif mode == 'spawn':
            solver.observe_spawn(sys.argv[2], scope=SID)
        elif mode == 'ready':
            solver.observe_ready(sys.argv[2], json.load(sys.stdin), scope=SID)
        else:
            assert mode in ('admit', 'release', 'admit-review', 'release-review')
            solver.admission(release=mode.startswith('release'), reviews=mode.endswith('-review'), scope_id=SID, unit_id=UNIT)
