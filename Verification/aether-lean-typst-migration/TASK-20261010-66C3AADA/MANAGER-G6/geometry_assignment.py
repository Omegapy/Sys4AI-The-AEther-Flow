"""Reserve a Geometry solver, mapped reviewer or senior through the Task owner."""

import json
import subprocess
import sys

from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, event, keep, read, ref, state, task_state


ROLES = {'A': 'physics-mathematics-researcher', 'B': 'physics-mathematics-philosophy-researcher',
         'RA': 'physics-mathematics-researcher', 'RB': 'physics-mathematics-philosophy-researcher',
         'SEN': 'physics-mathematics-philosophy-researcher', 'IMPL': 'physics-delivery-engineer'}
TOOLS = ['spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent']


def reserve(slot, observed_roster):
    task = state()
    o = task['orchestration']
    revision = task['revision']
    s = o['subtasks'][SID]
    assert (task['status'], o['stage'], s['baseline']['category']) == ('open', 'active', 'extra-complex')
    active = [row for row in observed_roster['agents'] if row['agent_status'] == 'running' or row['agent_status'] == 'pending_init']
    assert any(row['agent_name'] == ACTOR for row in active)
    capacity = 4 - len(active)
    assert capacity > 0
    assignment = f'G6-GEOMETRY-{slot}'
    native = f'{ACTOR}/geometry_{slot.lower()}'
    assert assignment not in o['assignments'] and not any(row['agent_name'] == native for row in observed_roster['agents'])
    baseline = s['baseline']
    logical = next(row for row in baseline['slots'] if row['slot'] == slot)
    function, perspective = logical['function'], logical['perspective']
    baseline_ref = artifact(task, 'baseline_' + s['digest'])
    policy_ref, common_ref, memory_ref = baseline['inputs']
    common = load(common_ref)
    policy = load(policy_ref)
    assert policy['generation'] == 6 and policy['manager'] == 'MANAGER-G6'
    work = policy['participants'][assignment]['namespace'].removesuffix('/collaboration')
    assert policy['participants'][assignment]['namespace'] == work + '/collaboration'
    release = rel(MANAGER / 'releases' / SID / assignment)
    predecessor = task_state.capacity_policy(TASK_DIR)['successor']['predecessor']
    read(predecessor)
    mapped, target_refs, material_refs, source_scopes = {}, [], [], []
    writes = [work]
    if function in ('reviewer', 'senior'):
        @task_state.orch.versioned
        def current_candidates(value):
            with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
                candidates = task_state.orch.candidate_set(o, SID, value, ROOT, TASK_DIR)
                reviews = task_state.orch.review_set(o, SID, candidates, ROOT, TASK_DIR) if function == 'senior' else []
                return candidates, reviews

        candidate_ids, review_ids = current_candidates(task)
        current = [o['candidates'][cid] for cid in candidate_ids]
        assert all(o['assignments'][row['assignment_id']]['state'] == 'completed' for row in current)
        if function == 'reviewer':
            candidate = next(row for row in current if o['assignments'][row['assignment_id']]['slot'] == logical['solver_slot'])
            origin = o['assignments'][candidate['assignment_id']]
            target_refs = [artifact(task, candidate['artifact_id'])]
            source_scopes = origin['fit']['writes']
            assert len(source_scopes) == 1
            mapped = {'mapped_candidate_id': candidate['candidate_id'], 'mapped_candidate': target_refs[0],
                      'mapped_solver_slot': logical['solver_slot'], 'candidate_scope': source_scopes[0],
                      'first_assessment': 'Use only the assigned exact candidate and its cited evidence. Preserve the first assessment before any peer review verdict. Do not read another candidate, peer reviewer output or raw board files.'}
        else:
            from geometry_board import capture

            reviews = [o['reviews'][rid] for rid in review_ids]
            assert len(reviews) == len(current) and all(o['assignments'][r['assignment_id']]['state'] == 'completed' for r in reviews)
            candidate_refs = {row['candidate_id']: artifact(task, row['artifact_id']) for row in current}
            review_refs = {row['review_id']: artifact(task, row['findings']) for row in reviews}
            target_refs = [*candidate_refs.values(), *review_refs.values()]
            source_scopes = [p for row in [*current, *reviews] for p in o['assignments'][row['assignment_id']]['fit']['writes']]
            prior = load(ref(MANAGER / 'geometry-mapped-reviews-r1856.json'))['reviewers']
            previous_reviews = {row['review_id']: row['registered_review'] for row in prior.values()}
            previous_assessments = {row['review_id']: row['first_assessment'] for row in prior.values()}
            previous_candidates = {row['candidate_id']: artifact(task, o['candidates'][row['candidate_id']]['artifact_id']) for row in prior.values()}
            correction_packets = {cid: load(value)['correction_packet'] for cid, value in candidate_refs.items()}
            material_board = capture('pre-senior')
            board = load(material_board)
            assert board['task'] == ref(TASK) and board['plan'] == ref(PLAN)
            material_refs = [*previous_reviews.values(), *previous_assessments.values(),
                             *previous_candidates.values(), *correction_packets.values(),
                             material_board, board['snapshot'], *board['exact_message_sources']]
            for reference in material_refs:
                read(reference)
            mapped = {'current_candidates': candidate_refs, 'passing_reviews': review_refs,
                      'previous_candidates': previous_candidates, 'previous_reviews': previous_reviews,
                      'previous_first_assessments': previous_assessments, 'correction_packets': correction_packets,
                      'current_board': material_board, 'board_snapshot': board['snapshot'], 'material_messages': board['material'],
                      'required_synthesis': 'Return one coherent selection with exact source bytes, claim and proof dispositions, all material findings, differences, independent target needs and finite stop conditions.',
                      'source_boundary': 'Keep all 70 claims, 43 homes and owner duties, 25 reuse edges, 67 source occurrence claims and 34 source views. Carry the actual corrected weak-static and Einstein-space premises into the selected manuscript wherever applicable. Keep both exact lineages and distinguish private compile/replay or structural evidence from current public theorem acceptance.',
                      'integration_boundary': 'Choose only exact proposals within the frozen destinations. Bind every selected source and each remaining individual proof obligation to its retained argument. Specify the independent target and acceptance route for proposed new theorems, including the exact OB-G05T tensor claim. Preserve previously accepted dependencies and the separate TASK-030 family review and TASK-031 canonical publication.'}
    elif function == 'implementer':
        from collect_geometry_synthesis import ACCEPTANCE, LEAF, SENIOR, SYNTHESIS

        @task_state.orch.versioned
        def current_acceptance(value):
            with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
                return task_state.orch.acceptance_current(o, ACCEPTANCE, value, ROOT, TASK_DIR)

        acceptance = current_acceptance(task)
        assert acceptance['synthesis_id'] == SYNTHESIS and acceptance['artifact_id'] == LEAF
        assert o['assignments'][SENIOR]['state'] == 'completed'
        proposal_ref = artifact(task, LEAF)
        proposal = load(proposal_ref)
        selected = proposal['selected_sources']
        assert len(selected) == 15 and set(selected) <= set(baseline['writes']) and work in baseline['writes']
        for destination, source in selected.items():
            assert source['preimage'] == {'state': 'absent'}
            assert not (ROOT / destination).exists() and not (ROOT / destination).is_symlink()
            read(source['source'])
        writes.extend(selected)
        target_refs = [proposal_ref]
        material_refs = [proposal['source_selection'], proposal['claim_dispositions'],
                         proposal['formal_selection_and_target_needs'], proposal['material_dispositions']]
        for reference in material_refs:
            read(reference)
        source_scopes = [row['source']['path'] for row in selected.values()]
        source_scopes.extend(row['path'] for row in proposal['current_draft'].values()
                             if isinstance(row, dict) and set(row) == {'path', 'sha256'})
        mapped = {'acceptance_id': ACCEPTANCE, 'synthesis_id': SYNTHESIS, 'synthesis': proposal_ref,
                  'selected_sources': selected, 'source_selection': proposal['source_selection'],
                  'claim_dispositions': proposal['claim_dispositions'], 'formal_selection': proposal['formal_selection_and_target_needs'],
                  'integrated_boundary': 'Install only the 15 exact selected files from absent preimages. Qualify the integrated Typst draft and preserve the exact input, label, correspondence and delivery evidence. Public theorem proof execution uses a separately approved independent target and exact current scientific/nonvacuity reviews.',
                  'preserved_scope': 'All 70 claims and 43 duties, 25 reuse edges, 67 occurrence claims and 34 source views, 36 candidate theorems and one definition-only target; current public proof status requires its genuine current gates.',
                  'current_proof_release': 'The initial source/delivery release does not include public formal execution. Keep the 300-second/8 GiB proof ceilings and separate delivery limits.'}

    raw_catalog = subprocess.check_output([sys.executable, '-B', str(ROOT / '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'),
                                           '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(raw_catalog)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    entry = next(row for row in catalog['valid_roles'] if row['name'] == ROLES[slot])
    catalog_ref = keep(f'{assignment}-catalog-r{revision}.json', raw_catalog)
    role = {'name': entry['name'], 'agents_path': entry['agents_file'], 'role_path': entry['role_file'],
            'agents_sha256': entry['agents_sha256'], 'role_sha256': entry['role_sha256'], 'catalog': catalog_ref}
    assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
    assert ref(role['role_path'])['sha256'] == role['role_sha256']
    settings = ref(MANAGER.parent / 'bootstrap-g6/actual-manager-settings.json')
    assert load(settings)['effort'] == 'max' and load(settings)['model'] == 'gpt-6.1-sol'
    independence = {
        'solver': 'Both native solver forks inherit the selected settings and launch before either Geometry solution is released.',
        'reviewer': 'Both mapped reviewer forks inherit the selected settings and receive only the mapped candidate and common inputs before independent first assessments.',
        'senior': 'The distinct senior inherits the selected settings and receives the complete current candidate and mapped-review set.',
        'implementer': 'The distinct implementer inherits the selected settings and receives the exact accepted synthesis after both independent mapped passes and separate senior synthesis.',
    }[function]
    runtime = keep(f'{assignment}-runtime-r{revision}.json', encoded({
        'actual_roster': {'tool': 'collaboration.list_agents', 'result': observed_roster}, 'available_slots': capacity,
        'native_depth': 2, 'tools': TOOLS, 'selected_manager_settings': settings,
        'independence': independence,
    }))

    contract_name = f'{assignment}-contract.json'
    candidate_refs = [catalog_ref, baseline_ref, *baseline['inputs'], *common['source_and_formal_evidence'], *target_refs, *material_refs]
    names = list(dict.fromkeys([*baseline['reads'], *source_scopes, rel(TASK), rel(PLAN), work, release, predecessor['path'], rel(MANAGER / contract_name),
                               *[row['namespace'] for row in policy['participants'].values()], *[r['path'] for r in candidate_refs]]))
    reads = [p for p in names if not any(p != q and p.startswith(q + '/') for q in names)]
    objective, deliverable = {
        'solver': (baseline['objective'], baseline['deliverable']),
        'reviewer': ('Independently verify the exact mapped Geometry candidate against all original criteria.',
                     'Immutable mapped first assessment, precise pass or actionable correction, evidence and stopped-process handoff.'),
        'senior': ('Synthesize the complete current Geometry candidate and review set into one coherent implementation proposal.',
                   'Exact selected proposal and material dispositions, or one precise shared conflict, with stopped-process handoff.'),
        'implementer': ('Implement and verify the exact accepted Geometry source and native delivery scope.',
                        'Exact integrated source bytes, qualified current draft, later approved proof results, and an attributable stopped handoff.'),
    }[function]
    required = ['SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', role['agents_path'], role['role_path'],
                'Policies/physics-research.md', 'Policies/physics-publication.md',
                '.agents/skills/communication/SKILL.md', '.agents/skills/communication-physics-writing/SKILL.md',
                '.agents/skills/communication-physics-writing/references/lean-typst-publication.md', '.agents/skills/collaborate/SKILL.md']
    contract = keep(contract_name, encoded({
        'task_id': task['task_id'], 'execution_id': o['execution_id'], 'generation': 6, 'subtask_id': SID,
        'assignment_id': assignment, 'native_id': native, 'slot': slot, 'function': function,
        'settings': {'model': 'gpt-6.1-sol', 'effort': 'max'}, 'role': role, 'required_reads': required,
        'baseline': baseline_ref, 'inputs': baseline['inputs'], 'common_packet': common_ref, 'memory': memory_ref, 'policy': policy_ref,
        'owner_predecessor': predecessor, 'work': work, 'release_directory': release, 'reads': reads, 'writes': writes,
        'protected': baseline['protected'], 'objective': objective, 'perspective': perspective,
        'criteria': baseline['criteria'], 'deliverable': deliverable, 'stop': baseline['stop'], **mapped,
        'bootstrap': 'Read only until the manager confirms the actual native receipt, exact paired role reads and a current release. Return only identity, input paths/digests and operational status until both independent first proposals are sealed.',
        'collaboration': 'Use the current installed helper under the exact registered policy. Other participant namespaces are usable only through permitted helper-filtered board calls. Keep all four checkpoint receipts and comply with the first-pass seal and exchange stop.',
        'owner_predecessor_access': 'The digest-bound predecessor is only for the existing owner verification and optional digest confirmation. The historical Task body and individual other candidate material are outside the solver reading scope.',
    }))
    fit = {'objective': objective, 'capabilities': [perspective, 'Lean formalization and source-faithful scientific Typst'],
           'reads': reads, 'writes': writes, 'deliverable': deliverable, 'tools': ['exec_command', 'view_image'],
           'skills': ['communication', 'communication-physics-writing', 'collaborate'], 'authority': baseline['authority'],
           'risk': 'Silent premise change, incomplete index transformation or source correspondence, numerical/approximation overclaim, or sibling exposure.',
           'stop': baseline['stop'], 'rationale': perspective}
    after = event(revision, 'assignment.reserve', {'assignment_id': assignment, 'subtask_id': SID, 'slot': slot,
                  'role': role, 'fit': fit, 'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': capacity, 'evidence': [runtime]},
                  'settings': o['settings'], 'context': [baseline_ref, *baseline['inputs'], *target_refs, *material_refs, contract]},
                  f'Reserved the distinct Geometry {function} {slot}.', f'Fresh live role catalog and exact input contract SHA-256 {contract["sha256"]}.',
                  'Launch the exact reserved agent once, then verify its actual native receipt and paired role reads.')
    assert after['orchestration']['assignments'][assignment]['state'] == 'reserved'
    print(json.dumps({'contract': contract, 'native': native, 'role': role, 'work': work, 'baseline': baseline_ref, **mapped}), flush=True)


if __name__ == '__main__':
    reserve(sys.argv[1], json.load(sys.stdin))
