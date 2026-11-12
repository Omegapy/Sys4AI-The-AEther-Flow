"""Freeze the original Geometry unit and prepare its canonical Task definition."""

from collections import Counter
from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, event, keep, read, ref, state, task_state


PLAN = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
SID = 'GEOMETRY'
UNIT = 'TASK-016'
PREPARED = MANAGER / 'geometry-prepared-r1824.json'
PREDECESSORS = ('FOUNDATIONS', 'CORPUS-INVENTORY', 'NATIVE-PROOF-MEMORY', 'PDF-RUNNER-PIN-REFRESH')
PERSPECTIVES = {
    'A': 'Independent full Geometry solution from exact tensor and linear-algebra constructions, with source correspondence, physical scope and complete native exposition.',
    'B': 'Independent full Geometry solution from observer congruence, source model and measurement distinctions, with exact formal constructions and complete native exposition.',
    'RA': 'Independent mapped A assessment of all formal, mathematical, scientific and native source duties.',
    'RB': 'Independent mapped B assessment of all formal, mathematical, scientific and native source duties.',
    'SEN': 'One coherent complete selection from both passed proposals and all material findings, preserving source meaning and exact proof scope.',
    'IMPL': 'Implement only the accepted current Geometry sources and evidence and obtain the actual integrated formal and qualified draft receipts.',
}


def rel(path):
    return path.relative_to(ROOT).as_posix()


def load(reference):
    return json.loads(read(reference))


def save(name, value):
    return keep(name, encoded(value))


def pair(value):
    return {key: value[key] for key in ('path', 'sha256')}


def deduplicate(references):
    output = {}
    for reference in references:
        item = pair(reference)
        assert output.setdefault(item['path'], item) == item, item
    return list(output.values())


def current_prerequisites(task):
    o = task['orchestration']

    @task_state.orch.versioned
    def inspect(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return {sid: task_state.orch.verified_current(o, sid, value, ROOT, TASK_DIR) for sid in PREDECESSORS}

    inspected = inspect(task)
    exact = {}
    for sid, decision in inspected.items():
        result = o['results'][decision['result_id']]
        assert set(result['artifact_ids']) <= set(decision['artifacts']) and len(result['artifact_ids']) == 1
        exact[sid] = {'result_id': decision['result_id'], 'baseline': decision['baseline'],
                      'round': decision['round'], 'artifact': artifact(task, result['artifact_ids'][0])}
    assert exact['FOUNDATIONS']['result_id'] == 'G6-RESULT-FOUNDATIONS-INTEGRATED-R6'
    return exact


def inspect_corpus(packet, inventory):
    cache = {}

    def resolve(binding):
        path = binding['leaf']['path']
        if path not in cache:
            cache[path] = load(binding['leaf'])
        value = cache[path]
        for name in binding['json_pointer'][1:].split('/'):
            value = value[int(name)] if isinstance(value, list) else value[name]
        return value

    claims = {claim: resolve(binding) for claim, binding in packet['claim_leaf_bindings'].items()}
    assert set(claims) == set(packet['claims'])
    assert all(value['claim_id'] == claim for claim, value in claims.items())
    assert set(packet['claims']) == set(packet['source_occurrence_claims']) | set(packet['home_owner_claims'])
    assert packet['consumer_correspondence_gates'] == ['G05T']
    assert set(packet['owned_obligations']) == {row['obligation']['id'] for row in packet['owned_obligation_resolution']}
    for duty in packet['owned_obligation_resolution']:
        claim = duty['claim_id']
        assert claims[claim] == resolve(duty['row']) and claims[claim]['obligation'] == duty['obligation'], claim
    view_ids = set(packet['source_view_ids'])
    refs = [*inventory['source_requirements'], *inventory['crosswalk'], inventory['shared_homes'],
            *[r for r in inventory['coverage'] if r['path'].endswith('/sections-geometry.json')],
            *[r for r in inventory['A_line_coverage_sources'] if r['path'].endswith('/coverage-G.json')],
            *[item['leaf'] for item in packet['claim_leaf_bindings'].values()]]
    counts = {'claims': len(claims), 'homes': len(packet['home_owner_claims']),
              'owner_duties': len(packet['owned_obligation_resolution']), 'reuse_edges': len(packet['dependency_reuse']),
              'source_occurrence_claims': len(packet['source_occurrence_claims']), 'source_views': len(view_ids)}
    assert tuple(counts.values()) == (70, 43, 43, 25, 67, 34), counts
    return counts, refs, dict(Counter(value['disposition'] for value in claims.values()))


def prepare():
    task = state()
    o = task['orchestration']
    task_ref, plan_ref = ref(TASK), ref(PLAN)
    assert (task['revision'], task['status'], o['stage'], task_ref['sha256']) == (
        1824, 'open', 'active', 'a67187aa9e2f7b935947bd1453065b461b77211a6ddb465acc2d972c8cd17e09')
    assert not task_state.orch.unresolved(o, manager=False) and SID not in o['subtasks']
    plan = load(plan_ref)
    units = {row['task_id']: row for row in plan['tasks']}
    unit = units[UNIT]
    assert plan['revision'] == 483 and len(units) == 34 and len(plan['requirements']) == 33
    assert unit['status'] == 'in_progress' and units['TASK-015']['status'] == 'completed'
    readiness_ref = ref(MANAGER / 'later-paper-input-readiness-r1697.json')
    readiness = load(readiness_ref)
    row = next(p for p in readiness['paper_packets'] if p['original_unit'] == UNIT)
    inventory_ref = readiness['accepted_inventory']
    packet_ref = row['exact_packet']
    packet, inventory = load(packet_ref), load(inventory_ref)
    assert packet['source'] == row['source'] and packet['historical_original_pdf'] == row['retained_original_pdf']
    assert (packet['action'], packet['plan_dependencies'], packet['native_entrypoint']) == (
        unit['action'], unit['dependencies'], row['exact_proposed_destination'])
    counts, scientific_refs, frozen_dispositions = inspect_corpus(packet, inventory)
    proposed = packet['proposed_exclusive_writes']
    assert len(proposed) == len(set(proposed)) == 21 and packet['native_entrypoint'] in proposed
    assert all(not (ROOT / path).exists() and not (ROOT / path).is_symlink() for path in proposed)

    prior = current_prerequisites(task)
    foundation = load(prior['FOUNDATIONS']['artifact'])
    corpus = load(prior['CORPUS-INVENTORY']['artifact'])
    proof = load(prior['NATIVE-PROOF-MEMORY']['artifact'])
    delivery = load(prior['PDF-RUNNER-PIN-REFRESH']['artifact'])
    assert pair(corpus['accepted_inventory']) == inventory_ref
    assert proof['profile'] == delivery['native_profile']
    assert (proof['limits']['total_seconds'], proof['limits']['observed_rss_bytes']) == (300, 8 << 30)
    assert (delivery['delivery_limits']['total_milliseconds'], delivery['delivery_limits']['memory_bytes']) == (300_000, 4 << 30)
    statements = foundation['current_statement_only_checks']
    assert len(foundation['current_proof_records']) == 4
    assert (statements['Logic_definition_count'], statements['ModelIdentity_inductive_count'], statements['proof']) == (4, 2, 'unverified')
    manager_inspection = ref(MANAGER / 'native-proof-memory-r1697/foundations-final-manager-verification-r1820.json')
    accepted_foundation = load(manager_inspection)
    assert accepted_foundation['current_theorems'] == 23 and accepted_foundation['statement_only_declarations'] == 6
    native = {'proof_profile': proof['profile'], 'proof_boundary': proof['boundary'], 'import_qualification': proof['import_qualification'],
              'proof_limits': proof['limits'], 'delivery_profile': delivery['combined_runtime'], 'pdf_profile': delivery['profile'],
              'pdf_qualification': delivery['qualification'], 'pdf_profile_shards': delivery['profile_shards'],
              'delivery_limits': delivery['delivery_limits']}
    original = Path(packet['source']['path']).parent
    shared = ROOT / 'aether-flow-ontology/publication/shared'
    gr = 'aether-flow-ontology/lean/AEtherFlow/GRBenchmark'
    shared_lean = [f'{gr}/{name}.lean' for name in ('Observer', 'Spacetime', 'RestSpace', 'RestProjectorModel',
                                                   'RestSpaceDecomposition', 'RestSpaceDimension', 'RestSpaceSignature')]
    governance_sources = ['SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', 'README.md', 'project.json', 'document-ownership.json',
                          'Policies/physics-research.md', 'Policies/physics-publication.md',
                          '.agents/skills/communication/SKILL.md', '.agents/skills/communication-physics-writing/SKILL.md',
                          '.agents/skills/communication-physics-writing/references/lean-typst-publication.md',
                          '.agents/skills/collaborate/SKILL.md']
    selected = deduplicate([
        readiness_ref, inventory_ref, packet_ref, packet['source'], packet['historical_original_pdf'],
        *[v for v in packet['accepted_predecessor'].values() if isinstance(v, dict)], ref(packet['canonical_pdf']),
        *[ref(original / 'shared' / name) for name in ('preamble.tex', 'references.bib')],
        pair(corpus['installed_map']), *scientific_refs, *[v['artifact'] for v in prior.values()],
        manager_inspection, foundation['current_manuscript'], foundation['correspondence_index'],
        *accepted_foundation['exact_formal_records'].values(), accepted_foundation['current_individual_export_duties'],
        *[native[k] for k in ('proof_profile', 'proof_boundary', 'import_qualification', 'delivery_profile', 'pdf_profile', 'pdf_qualification')],
        *native['pdf_profile_shards'], *[ref(p) for p in sorted(shared.iterdir()) if p.is_file() and not p.name.startswith('.')],
        *[ref(path) for path in shared_lean],
        *[ref(p) for p in governance_sources],
    ])
    for reference in selected:
        read(reference)

    previous_sizing = ref(MANAGER / 'task-capacity-r1751/sizing.json')
    band = next(x['per_unit_bytes'] for x in load(previous_sizing)['bands'] if UNIT in x['units'])
    size = TASK.stat().st_size
    limits = task_state.capacity_policy(TASK_DIR)
    assert (size, limits['state_max_bytes'], limits['intent_max_bytes'], band) == (8_691_434, 9_500_000, 10_500_000, [650_000, 900_000])
    forecast = save('geometry-task-capacity-forecast-r1824.json', {
        'at': datetime.now(timezone.utc).isoformat(), 'task': task_ref, 'plan': plan_ref,
        'plan_revision': plan['revision'], 'frozen_paper': packet_ref, 'observed_comparables': previous_sizing,
        'canonical_bytes': size, 'selected_state_bytes': limits['state_max_bytes'], 'selected_intent_bytes': limits['intent_max_bytes'],
        'selected_headroom_bytes': limits['state_max_bytes'] - size, 'geometry_growth_bytes': band,
        'projected_geometry_completion_bytes': [size + delta for delta in band],
        'high_end_over_current_state_ceiling_bytes': size + band[1] - limits['state_max_bytes'],
        'candidate_state_bytes': 10_000_000, 'candidate_intent_bytes': 11_000_000,
        'high_end_candidate_reserve_bytes': 10_000_000 - size - band[1],
        'method': 'Original same-class compact event band applied to the exact completed Foundations head. Initial intake is supported by existing capacity. The high forecast guides staged testing and is not an acceptance requirement.',
    })

    original_unit = {k: v for k, v in unit.items() if k not in {'status', 'evidence', 'completed_at', 'blocker_reason', 'pause_reason', 'skip_reason', 'skip_authority'}}
    common = save('geometry-common-inputs-r1824.json', {
        'kind': 'frozen_original_Geometry_common_inputs', 'plan_boundary': plan_ref, 'original_unit': original_unit,
        'requirements': [r for r in plan['requirements'] if r['requirement_id'] in unit['requirement_ids']],
        'paper_packet': packet_ref, 'accepted_corpus_inventory': inventory_ref, 'current_prerequisites': prior,
        'source_and_formal_evidence': selected, 'counts': counts, 'frozen_claim_dispositions': frozen_dispositions,
        'native': native, 'proposed_exclusive_writes': proposed,
        'scientific_duties': [
            'Cover every selected claim and each owned duty, with exact source occurrences, assumptions, dependency direction and current evidence or an individually named remaining obligation with its retained argument.',
            'Preserve rest-space and congruence definitions, ordered contraction and index placement, curvature and Raychaudhuri sign conventions, local and global scope, and exact versus weak-wave conclusions. Retain source hypotheses, adopted GR, diagnostics, and mathematical and empirical status as distinct claims.',
            'Give OB-G04M and OB-G05T exact dispositions. G05T requires a covariant tensor, first-index raising with inverse metric, equality of mixed action to unchanged ordered P, metric-dual contraction and mixed composition with checked basis conventions. Current G06/G07 and G11 retain only their exact accepted scopes. Test the exact well-specified algebra and record individually any remaining bridge, manifold, model or library need.',
            'Keep literal scope for local inertial coordinates, Frobenius, FLRW/focusing, static support and redshift, rotating observers and frame dragging, Weyl tides/geodesic deviation, deformation and weak-wave strain. Preserve the separate scientific arguments and their concrete assumptions.',
            'Port the exact Geometry narrative, mathematical notation, labels, citations and any meaningful figures to the pinned shared Typst format. Inspect each candidate page, and pass an exact checked draft to the separate all-page family review in TASK-030. Canonical PDF cutover belongs to TASK-031.',
            'Use actual confined native compile/replay and applicable formal acceptance for each new checked claim. Preserve exact raw refusal receipts when finite limits prevent an individual claim, and retain readable mathematics and explicit missing proof, definition, model or library support.',
        ],
        'boundary': 'Both independent solvers receive this exact common packet and their own specific role/namespace. The final geometry sources are installable only by the later separate implementer through manager acceptance. The shared map, runtime, prior source and canonical PDFs retain their owners.',
    })

    sys.path.insert(0, str(ROOT / '.agents/skills/memory/scripts'))
    import memory_packet
    frozen_memory = memory_packet.build_packet(ROOT, task_path=rel(TASK), execution_id=o['execution_id'], generation=6,
                                                actor=ACTOR, record_ids=[], max_records=0, subtask_id=SID)
    memory_ref = memory_packet.freeze_packet(ROOT, frozen_memory, rel(MANAGER / 'geometry-memory-r1824.json'), actor=ACTOR)
    old = o['subtasks']['FOUNDATIONS']['baseline']
    policy = load(artifact(task, 'G6-POLICY-FOUNDATIONS'))
    slots = deepcopy(old['slots'])
    participants = {ASSIGNMENT: {'namespace': rel(MANAGER / 'boards/GEOMETRY/collaboration'), 'subtask_id': None}}
    implementer = MANAGER.parent / 'work/G6-GEOMETRY-IMPL'
    for slot in slots:
        name = slot['slot']
        slot['perspective'] = PERSPECTIVES[name]
        aid = 'G6-GEOMETRY-' + name
        work = implementer if name == 'IMPL' else TASK_DIR / 'artifacts/orchestration/work' / aid
        participants[aid] = {'namespace': rel(work / 'collaboration'), 'subtask_id': SID}
    policy['participants'] = participants
    policy['subtasks'] = {SID: {**policy['subtasks']['FOUNDATIONS'], 'audience': list(participants)}}
    policy_ref = save('geometry-collaboration-policy-r1824.json', policy)
    baseline = {
        'objective': unit['action'], 'requirements': unit['requirement_ids'], 'criteria': unit['acceptance_criteria'],
        'category': 'extra-complex', 'rationale': 'Geometry independently requires the full tensor and covariant geometry analysis, scientifically calibrated source and model scope, and faithful native publication. Two distinct full proposals and separate mapped reviews are needed before one integrated selection.',
        'dependencies': ['FOUNDATIONS'], 'inputs': [policy_ref, common, memory_ref],
        'reads': list(dict.fromkeys([*governance_sources, 'Roles', '.agents/skills', 'docs', 'tools/physics', 'tools/runtime', '.venv',
                                     'Research/Problems', 'control_records/physics', '.sys4ai/physics',
                                     'aether-flow-ontology/lean', *[r['path'] for r in selected]])),
        'writes': [*proposed, rel(implementer)],
        'protected': ['Tasks', 'Roles', 'SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', 'Policies', '.agents/skills', 'tools', 'tests',
                      'control_records/physics', '.sys4ai/physics', 'Research', 'aether-flow-ontology/aether_flow_manuscript-sets',
                      'aether-flow-ontology/lean/.lake', 'aether-flow-ontology/lean/lakefile.lean',
                      'aether-flow-ontology/lean/lean-toolchain', 'aether-flow-ontology/publication/shared',
                      'aether-flow-ontology/publication/aether_flow_foundations.typ', *shared_lean],
        'authority': 'Original TASK-016 of the active approved migration. Independent producers write their exact namespaces. A separate later implementer may write only its evidence and the exact accepted subset of the proposed Geometry destinations.',
        'implementation_required': True,
        'deliverable': 'Complete original Geometry claim correspondence with exact formal evidence or individual remaining obligations, source-faithful editable Typst, and a qualified current draft PDF under the existing owners.',
        'stop': 'Return the exact attributable handoff, or preserve bounded partial evidence and report changed inputs, lost authority or the specific stopped operation. Every live native process must be reconciled before returning.',
        'slots': slots,
    }
    task_state.orch.baseline(baseline, ROOT)
    assert ref(TASK) == task_ref and ref(PLAN) == plan_ref
    receipt = save(PREPARED.name, {'task': task_ref, 'plan': plan_ref, 'forecast': forecast, 'common': common, 'policy': policy_ref,
                                  'memory': memory_ref, 'baseline_template': baseline, 'count': counts})
    print(json.dumps(receipt), flush=True)


def publish():
    prepared = load(ref(PREPARED))
    task = state()
    revision = task['revision']
    assert ref(PLAN) == prepared['plan'] and 1824 <= revision <= 1826
    for kind in ('policy', 'memory'):
        aid = f'G6-{kind.upper()}-GEOMETRY'
        source = prepared[kind]
        read(source)
        if aid not in task['orchestration']['artifacts']:
            task = event(revision, 'artifact.register', {'artifact_id': aid, 'assignment_id': ASSIGNMENT, 'source_path': source['path']},
                         f'Registered the exact Geometry {kind} input.', f'SHA-256 {source["sha256"]}.', 'Bind the identical current Geometry inputs to the six required logical functions.')
            revision = task['revision']
        assert artifact(task, aid)['sha256'] == source['sha256']
    baseline = prepared['baseline_template']
    baseline['inputs'] = [artifact(task, 'G6-POLICY-GEOMETRY'), prepared['common'], artifact(task, 'G6-MEMORY-GEOMETRY')]
    task = event(revision, 'subtask.define', {'subtask_id': SID, 'baseline': baseline},
                 'Defined original TASK-016 Geometry from the completed Foundations dependency and exact accepted corpus.',
                 f'Identical frozen common input SHA-256 {prepared["common"]["sha256"]}. The exact 70 claims, 43 owner duties, three criteria and six logical functions are preserved.',
                 'Reserve and launch the two independent Geometry solvers through the actual current native and Task gates.')
    geometry = task['orchestration']['subtasks'][SID]
    assert geometry['baseline'] == baseline and geometry['round'] == 1
    print(json.dumps(artifact(task, 'baseline_' + geometry['digest'])), flush=True)


if __name__ == '__main__':
    {'prepare': prepare, 'publish': publish}[sys.argv[1]]()
