"""Reserve and admit Dynamics solvers and mapped reviewers through the installed owners."""

import json
import re
import subprocess
import sys

from collect_geometry_reviews import put
from geometry_admission import inspect_identity
from geometry_assignment import ROLES, TOOLS
from geometry_board import preserve
from geometry_initial_stop import THREAD, latest_roster
from inspect_foundations_public_proof import log_rows
from prepare_dynamics import SID, UNIT
from prepare_geometry import PLAN, load, rel
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, keep, read, ref, state, task_state


def aid(slot, scope=SID, edition=None):
    assert slot in ('A', 'B', 'RA', 'RB', 'SEN', 'IMPL')
    return f'G6-{scope}-{slot}' + ('-' + edition if edition else '')


def native_name(slot, scope=SID, edition=None):
    parts = [scope.lower().replace('-', '_'), slot.lower()]
    if edition is not None:
        parts.append(edition.lower().replace('-', '_'))
    name = '_'.join(parts)
    assert re.fullmatch(r'[a-z0-9_]+', name)
    return f'{ACTOR}/{name}'


def contract_name(slot, scope=SID, edition=None):
    if scope == 'RELATIVISTIC' and slot == 'IMPL':
        return f'{aid(slot, scope, edition)}-contract-v2.json'
    if scope == 'CLOSURE-NOTE' and slot in ('A', 'B'):
        return f'{aid(slot, scope, edition)}-contract-native-v2.json'
    return f'{aid(slot, scope, edition)}-contract.json'


def contract(slot, scope=SID, edition=None):
    name = contract_name(slot, scope, edition)
    retained = MANAGER / (name.removesuffix('.json') + '-retained-plan.json')
    if retained.is_file():
        return ref(retained)
    return ref(MANAGER / name)


def native_font_inputs(common):
    runtime = load(common['native']['delivery_profile'])
    profile = load(runtime['native_profile'])
    selection = load(profile['selection'])
    inventory = selection['typst']['fonts']
    fonts = [{key: row[key] for key in ('path', 'sha256')} for row in load(inventory)]
    assert fonts and len({item['path'] for item in fonts}) == len(fonts)
    for item in fonts:
        read(item)
    return [inventory, *fonts]

def role_protocol(scope, function, work, release_directory):
    suffix = {'solver': '', 'reviewer': '-review', 'senior': '-senior', 'implementer': '-implementer'}
    phase = scope.lower() + suffix[function]
    ready = ['native_id', 'thread_id', 'turn_id', 'model', 'effort', 'contract_sha256', 'read_only', 'failed_reads',
             'common_sha256', 'baseline_sha256', 'memory_sha256', 'policy_sha256', 'selected_input_count',
             'native_font_inputs_sha256', 'agents_sha256', 'role_sha256']
    ready += {'solver': [], 'reviewer': ['mapped_candidate_sha256', 'mapped_evidence_sha256'],
              'senior': ['current_candidates', 'passing_reviews', 'board_snapshot_sha256'],
              'implementer': ['acceptance_id', 'synthesis_sha256', 'selected_source_digests']}[function]
    ready.append('shared_import_support_sha256')
    return {
        'ready_fields': ready,
        'ready_values': ('Use selected_input_count for the number of exact common_packet.source_and_formal_evidence references actually '
                         'reopened. List font digests and any fitted mapped-evidence digests in contract order. Candidate, review and selected '
                         'source maps use contract keys and digest strings. Include shared_import_support_sha256 when the contract includes '
                         'shared_import_support. For mapped_evidence_sha256, use exact_evidence, in exact_evidence order. '
                         'Return your actual native turn settings and identity. '
                         'Keep bootstrap read-only.'),
        'isolated_ready_attestation': {'fork': 'none', 'inherited_parent_history': False,
                                       'peer_candidate_or_verdict_seen': False, 'prior_project_conversation_visible': False},
        'admission_path': f'{release_directory}/{phase}-owner-admission-r{{revision}}.json',
        'checkpoint_path': f'{work}/round1/checkpoints/{phase}-admission-r{{revision}}.json',
        'checkpoint_fields': ['task', 'plan', 'binding', 'scope', 'retained_admission', 'before_start', 'before_shared_interface'],
        'admission_procedure': [
            'Use the manager-delivered exact current owner admission, Task/Plan references and binding. Do not inspect manager procedures.',
            'Through the installed tools/physics/source_records.py entry points, confirm admitted_scope(binding) matches the work root.',
            'Write an immutable byte-identical copy of the admitted Task within your own work root and verify retained_scope(binding, retained_ref).',
            'Use the installed collaborate CLI with the exact task path, execution, generation, assignment, actor and selected policy ref.',
            'At each named checkpoint use digest --subtask <subtask_id> --items 20 --offset 0 --unread.',
            'Process and acknowledge any eligible exact messages, then keep the genuine digest with version 1, remaining 0 and its digest checkpoint field.',
            'Write the checkpoint with both genuine digest refs, then send the exact checkpoint path and digest. Await the separate substantive release.',
        ],
        'release_path': f'{release_directory}/{phase}-scientific-release-r{{revision}}.json',
        'release_procedure': ('Reopen the exact manager-delivered substantive release, confirm its current Task/Plan, binding and checkpoint, '
                              'and use the handoff path and output schema in the fitted packet. Perform before_candidate_revision and '
                              'before_final_handoff checkpoints where applicable. Stop and provide exact handoff and terminal evidence.'),
    }


def reserve(reviews=False, *, scope=SID, import_support=None, review_protocol=None, edition=None, isolated=False, procedure=None):
    current = state()
    o = current['orchestration']
    subtask = o['subtasks'][scope]
    label = scope.title()
    baseline = subtask['baseline']
    assert current['status'] == 'open' and o['stage'] == 'active' and baseline['category'] == 'extra-complex'
    roster = latest_roster()
    running = {row['agent_name'] for row in roster['receipt']['result']['agents'] if row['agent_status'] in ('running', 'pending_init')}
    assert running == {'/root', ACTOR}
    baseline_ref = artifact(current, 'baseline_' + subtask['digest'])
    policy_ref, common_ref, memory_ref = baseline['inputs']
    policy, common = load(policy_ref), load(common_ref)
    font_inputs = native_font_inputs(common)
    shared_paths = []
    if import_support is not None:
        support = load(import_support)
        assert support['baseline'] == subtask['digest'] and support['plan'] == ref(PLAN)
        for reference in support['exact_references']:
            read(reference)
        shared_paths = [import_support['path'], *[item['path'] for item in support['exact_references']]]
    expected = {}
    if reviews:
        @task_state.orch.versioned
        def current_candidates(value):
            with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
                return task_state.orch.candidate_set(o, scope, value, ROOT, TASK_DIR)

        ids = current_candidates(current)
        assert len(ids) == 2
        for candidate_id in ids:
            row = o['candidates'][candidate_id]
            original = o['assignments'][row['assignment_id']]
            assert original['state'] == 'completed'
            assert len(original['fit']['writes']) == 1
            candidate = artifact(current, row['artifact_id'])
            release_ref = load(candidate)['release']
            release = load(release_ref)
            assert release['scope'] == original['fit']['writes'][0] and release['binding']['assignment'] == original['assignment_id']
            references = [release_ref, *[release[key] for key in ('owner_admission', 'solver_checkpoint', 'actual_verified_ready', 'contract')]]
            if 'prior_release' in release:
                references.extend((release['prior_release'], release['packet']))
            review_inputs = review_protocol(current, original, candidate, release) if review_protocol else {}
            references.extend(review_inputs.get('exact_evidence', []))
            for reference in references:
                read(reference)
            expected[original['slot']] = {'mapped_candidate_id': candidate_id,
                                          'mapped_candidate': candidate, 'mapped_scope': original['fit']['writes'][0],
                                          'mapped_operational_evidence': references, **review_inputs}
        assert set(expected) == {'A', 'B'}
    predecessor = task_state.capacity_policy(TASK_DIR)['successor']['predecessor']
    settings = ref(MANAGER.parent / 'bootstrap-g6/actual-manager-settings.json')
    selected = load(settings)
    assert (selected['model'], selected['effort']) == ('gpt-6.1-sol', 'max')
    raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                  '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(raw)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    role_kind = 'review' if reviews else 'solver'
    catalog_path = MANAGER / f'{scope.lower()}-{role_kind}-catalog.json'
    roles = ref(catalog_path) if catalog_path.exists() else keep(catalog_path.name, raw)
    assert read(roles) == raw
    result = {}
    for slot in (('RA', 'RB') if reviews else ('A', 'B')):
        assignment = aid(slot, scope, edition)
        native = native_name(slot, scope, edition)
        if assignment in current['orchestration']['assignments']:
            assert current['orchestration']['assignments'][assignment]['state'] == 'reserved'
            result[slot] = contract(slot, scope, edition)
            continue
        entry = next(item for item in catalog['valid_roles'] if item['name'] == ROLES[slot])
        role = {'name': entry['name'], 'agents_path': entry['agents_file'], 'role_path': entry['role_file'],
                'agents_sha256': entry['agents_sha256'], 'role_sha256': entry['role_sha256'], 'catalog': roles}
        assert ref(role['agents_path'])['sha256'] == role['agents_sha256']
        assert ref(role['role_path'])['sha256'] == role['role_sha256']
        logical = next(r for r in baseline['slots'] if r['slot'] == slot)
        function = logical['function']
        mapped = dict(expected[logical['solver_slot']]) if reviews else {}
        if import_support is not None:
            mapped['shared_import_support'] = import_support
        work = policy['participants'][assignment]['namespace'].removesuffix('/collaboration')
        releases = rel(MANAGER / 'releases' / scope / assignment)
        contract_file = contract_name(slot, scope, edition)
        candidates = [*baseline['reads'], *shared_paths, *[item['path'] for item in font_inputs],
                      rel(TASK), rel(PLAN), work, releases, rel(MANAGER / contract_file), predecessor['path'],
                      *[r['namespace'] for r in policy['participants'].values()], roles['path'], baseline_ref['path'],
                      *[r['path'] for r in baseline['inputs']]]
        if reviews:
            candidates.extend((mapped['mapped_candidate']['path'], mapped['mapped_scope']))
            candidates.extend(reference['path'] for reference in mapped['mapped_operational_evidence'])
        candidates = list(dict.fromkeys(candidates))
        reads = [p for p in candidates if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in candidates)]
        required = ['SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', role['agents_path'], role['role_path'],
                    'Policies/physics-research.md', 'Policies/physics-publication.md', '.agents/skills/communication/SKILL.md',
                    '.agents/skills/communication-physics-writing/SKILL.md',
                    '.agents/skills/communication-physics-writing/references/lean-typst-publication.md', '.agents/skills/collaborate/SKILL.md']
        objective = f'Independently verify the exact mapped {label} candidate against all original criteria.' if reviews else baseline['objective']
        deliverable = ('Immutable independent first assessment, exact candidate-version findings, pass or precise correction, and terminal process evidence.'
                       if reviews else baseline['deliverable'])
        protocol = role_protocol(scope, function, work, releases)
        if not reviews and (import_support is not None or scope == 'CLOSURE-NOTE'):
            protocol['checkpoint_fields'].extend(('shared_owner_evidence', 'verified_owner_evidence_count'))
            protocol['admission_procedure'].insert(-1, (
                'When owner admission includes shared_owner_evidence, read its exact reference and every item in its exact_references. '
                'Bind shared_owner_evidence to that reference and verified_owner_evidence_count to the exact number reopened in the checkpoint.'
            ))
        exact = preserve(contract_file, {
            'task_id': current['task_id'], 'execution_id': o['execution_id'], 'generation': o['generation'], 'subtask_id': scope,
            'assignment_id': assignment, 'native_id': native, 'slot': slot, 'function': function,
            'settings': {'model': selected['model'], 'effort': selected['effort']}, 'role': role, 'required_reads': required,
            'baseline': baseline_ref, 'inputs': baseline['inputs'], 'common_packet': common_ref, 'memory': memory_ref, 'policy': policy_ref,
            'owner_predecessor': predecessor, 'work': work, 'release_directory': releases, 'reads': reads, 'writes': [work],
            'native_font_inputs': font_inputs,
            'role_protocol': protocol,
            **({'procedure': procedure} if procedure is not None else {}),
            **({'native_context': 'isolated_empty_history'} if isolated else {}),
            'protected': baseline['protected'], 'objective': objective, 'perspective': logical['perspective'],
            'criteria': baseline['criteria'], 'deliverable': deliverable, 'stop': baseline['stop'], **mapped,
            'bootstrap': ('Read only until exact manager admission and substantive release. Keep the other independent solver candidate sealed. '
                          'Follow the four installed collaboration checkpoints and use only the actual selected board and existing owner tools.'),
        })
        fit = {'objective': objective, 'capabilities': [logical['perspective'], 'Lean formalization and source-faithful scientific Typst'],
               'reads': reads, 'writes': [work], 'deliverable': deliverable, 'tools': ['exec_command', 'view_image'],
               'skills': ['communication', 'communication-physics-writing', 'collaborate'], 'authority': baseline['authority'],
               'risk': 'Missing matter premises, unsupported variational or recovery claims, incomplete source correspondence or independent candidate exposure.',
               'stop': baseline['stop'], 'rationale': logical['perspective']}
        roster_digest = roster['native_output_row_sha256'][:12]
        runtime = preserve(f'{assignment}-reserve-runtime-r{current["revision"]}-{roster_digest}.json', {
            'actual_roster': roster, 'available_slots': 2, 'native_depth': 2, 'tools': TOOLS, 'selected_manager_settings': settings})
        current = put(current, 'assignment.reserve', {'assignment_id': assignment, 'subtask_id': scope, 'slot': slot,
                      'role': role, 'fit': fit, 'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [runtime]},
                      'settings': o['settings'], 'context': [baseline_ref, *baseline['inputs'], *([import_support] if import_support else []),
                                                             *([mapped['mapped_candidate']] if reviews else []), exact]},
                      f'Reserved the distinct {label} {function} {slot}.', f'Actual current role catalog and exact contract SHA-256 {exact["sha256"]}.',
                      'Launch only the exact reserved native actor and verify its actual receipt and paired role reads.')
        result[slot] = exact
    assert all(load(result[slot])['common_packet'] == common_ref for slot in result)
    assert common['counts']['claims'] == len(load(common['paper_packet'])['claims'])
    print(json.dumps({'contracts': result, 'task': ref(TASK), 'revision': current['revision']}), flush=True)


def observe_spawn(slot, *, scope=SID, edition=None, fitted_contract=None):
    details = load(fitted_contract or contract(slot, scope, edition))
    native = details['native_id']
    short = native.rsplit('/', 1)[-1]
    calls, observed = {}, None
    for row, digest in log_rows(THREAD):
        item = row.get('payload', {})
        call = item.get('call_id')
        if item.get('type') == 'function_call' and (item.get('namespace'), item.get('name')) == ('collaboration', 'spawn_agent'):
            args = json.loads(item['arguments'])
            if args.get('task_name') == short:
                expected_fork = 'none' if details.get('native_context') == 'isolated_empty_history' or edition == 'ISOLATED' else 'all'
                fork = args.get('fork_turns', 'all')
                assert fork == expected_fork or (fork == 'none' and details['function'] in ('senior', 'implementer'))
                assert not {'model', 'reasoning_effort'} & set(args)
                calls[call] = (digest, fork)
        if item.get('type') == 'function_call_output' and call in calls:
            try:
                result = json.loads(item['output'])
            except (json.JSONDecodeError, TypeError):
                continue
            assert result == {'task_name': native} and observed is None
            call_digest, fork = calls[call]
            observed = {'receipt': {'tool': 'collaboration.spawn_agent', 'result': result},
                        'native_call_row_sha256': call_digest, 'native_output_row_sha256': digest, 'fork_turns': fork}
    assert observed is not None
    task = state()
    assignment = details['assignment_id']
    assert task['orchestration']['assignments'][assignment]['state'] == 'reserved'
    exact = preserve(f'{assignment}-observed-spawn-r{task["revision"]}.json', observed)
    put(task, 'assignment.receipt', {'assignment_id': assignment, 'receipt': observed['receipt']},
        f'Recorded the actual {scope.title()} {details["function"]} {slot} native launch.', f'Exact native spawn evidence SHA-256 {exact["sha256"]}.',
        'Confirm the actual inherited settings and paired role and input reads.')


def observe_ready(slot, ack, *, scope=SID, edition=None, fitted_contract=None):
    task = state()
    contract_ref = fitted_contract or contract(slot, scope, edition)
    details = load(contract_ref)
    assignment = details['assignment_id']
    current = task['orchestration']['assignments'][assignment]
    assert current['state'] == 'active' and current['native_receipt'] and not current['role_reads']
    assert ack['native_id'] == current['native_id'] == details['native_id']
    assert ack['contract_sha256'] == contract_ref['sha256'] and ack['read_only'] and not ack['failed_reads']
    assert ack['common_sha256'] == details['common_packet']['sha256']
    required = ('baseline', 'policy') if details['function'] == 'worker' else ('baseline', 'memory', 'policy')
    assert all(ack[k + '_sha256'] == details[k]['sha256'] for k in required)
    if details['function'] == 'worker':
        assert ack['selected_input_count'] == details['exact_input_count']
    else:
        assert ack['selected_input_count'] == len(load(details['common_packet'])['source_and_formal_evidence'])
    if 'native_font_inputs' in details:
        assert ack['native_font_inputs_sha256'] == [item['sha256'] for item in details['native_font_inputs']]
    if 'shared_import_support' in details:
        assert ack['shared_import_support_sha256'] == details['shared_import_support']['sha256']
    role = current['role']
    assert all(ack[k] == role[k] == details['role'][k] for k in ('agents_sha256', 'role_sha256'))
    if details['function'] == 'reviewer':
        assert ack['mapped_candidate_sha256'] == details['mapped_candidate']['sha256']
        if 'exact_evidence' in details:
            assert ack['mapped_evidence_sha256'] == [item['sha256'] for item in details['exact_evidence']]
    if details['function'] == 'senior':
        for field in ('current_candidates', 'passing_reviews'):
            assert ack[field] == {key: value['sha256'] for key, value in details[field].items()}
        assert ack['board_snapshot_sha256'] == details['board_snapshot']['sha256']
    if details['function'] == 'implementer':
        assert ack['acceptance_id'] == current['acceptance_id'] == details['acceptance_id']
        assert ack['synthesis_sha256'] == details['synthesis']['sha256']
        assert ack['selected_source_digests'] == {path: item['source']['sha256'] for path, item in details['selected_sources'].items()}
    native = inspect_identity(ack)
    spawn = list(MANAGER.glob(f'{assignment}-observed-spawn-r*.json'))
    assert len(spawn) <= 1
    actual_fork = load(ref(spawn[0])).get('fork_turns') if spawn else None
    if details.get('native_context') == 'isolated_empty_history' or edition == 'ISOLATED' or actual_fork == 'none':
        from relativistic_review_isolation import verify_isolated_context
        native['isolated_context'] = verify_isolated_context(ack, native)
    exact = preserve(f'{assignment}-verified-ready.json', {'native_ready': ack, 'observed': native})
    next_step = ('Admit the exact current scoped worker.' if details['function'] == 'worker'
                 else 'Admit both independent actors on the same fixed current Task and Plan heads.')
    put(task, 'assignment.reads', {'assignment_id': assignment, 'role_reads': {'agents_sha256': ack['agents_sha256'],
        'role_sha256': ack['role_sha256'], 'evidence': f'Exact native settings, paired role reads and identical {scope.title()} input {exact["path"]} SHA-256 {exact["sha256"]}.'}},
        f'Verified the actual {scope.title()} {details["function"]} {slot} role and current-input reads.', f'Actual native and READY evidence SHA-256 {exact["sha256"]}.',
        next_step)


def admission(release=False, reviews=False, *, scope_id=SID, unit_id=UNIT, edition=None):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope, retained_scope

    task = state()
    head, plan_ref = ref(TASK), ref(PLAN)
    plan = load(plan_ref)
    unit = next(u for u in plan['tasks'] if u['task_id'] == unit_id)
    assert plan['status'] == unit['status'] == 'in_progress'
    o = task['orchestration']
    revision = task['revision']
    result = {}
    for slot in (('RA', 'RB') if reviews else ('A', 'B')):
        details_ref = contract(slot, scope_id, edition)
        details = load(details_ref)
        assignment = details['assignment_id']
        selected = o['assignments'][assignment]
        assert selected['state'] == 'active' and selected['native_receipt'] and selected['role_reads']
        binding = {'task_path': head['path'], 'assignment': assignment, 'actor': selected['native_id'],
                   'execution': o['execution_id'], 'generation': o['generation']}
        scope = admitted_scope(binding)
        assert scope == ROOT / details['work']
        releases = ROOT / details['release_directory']
        releases.mkdir(parents=True, exist_ok=True)
        phase = scope_id.lower() + ('-review' if reviews else '')
        name = f'{phase}-owner-admission-r{revision}.json'
        observed = {'task': head, 'plan': plan_ref, 'revision': revision, 'binding': binding, 'scope': rel(scope),
                    'baseline': details['baseline'], 'policy': details['policy'], 'common_packet': details['common_packet'],
                    'contract': details_ref, 'actual_verified_ready': ref(MANAGER / f'{assignment}-verified-ready.json')}
        support = None
        if not reviews:
            support = details.get('shared_import_support')
            if scope_id == 'CLOSURE-NOTE':
                support = selected['context'][-1]
        if support is not None:
            bound = load(support)
            assert bound['baseline'] == details['baseline']['sha256'] and bound['plan'] == plan_ref
            for item in [support, *bound['exact_references']]:
                assert any(item['path'] == path or item['path'].startswith(path.rstrip('/') + '/')
                           for path in selected['fit']['reads'])
            observed['shared_owner_evidence'] = support
        if reviews:
            assert artifact(task, o['candidates'][details['mapped_candidate_id']]['artifact_id']) == details['mapped_candidate']
            observed.update({k: details[k] for k in ('mapped_candidate', 'mapped_candidate_id')})
        if release:
            previous = ref(releases / name)
            assert load(previous) == observed
            checkpoint_ref = ref(scope / f'round1/checkpoints/{phase}-admission-r{revision}.json')
            checkpoint = load(checkpoint_ref)
            assert checkpoint['task'] == head and checkpoint['plan'] == plan_ref and checkpoint['binding'] == binding
            assert checkpoint['scope'] == rel(scope) and checkpoint['retained_admission']['sha256'] == head['sha256']
            assert retained_scope(binding, checkpoint['retained_admission']) == scope
            if 'shared_owner_evidence' in observed:
                assert checkpoint['shared_owner_evidence'] == observed['shared_owner_evidence']
                assert checkpoint['verified_owner_evidence_count'] == bound['counts']['exact_operating_refs']
            for key in ('before_start', 'before_shared_interface'):
                receipt = checkpoint[key]
                digest = load(receipt) if set(receipt) == {'path', 'sha256'} else receipt
                assert digest['version'] == 1 and digest['remaining'] == 0 and digest['checkpoint']
            name = f'{phase}-scientific-release-r{revision}.json'
            suffix = '-REVIEW' if reviews else ''
            observed = {**observed, 'status': f'exact_current_substantive_{scope_id.title()}_{details["function"]}_release', 'owner_admission': previous,
                        f'{details["function"]}_checkpoint': checkpoint_ref,
                        'handoff': rel(scope / f'round1/{scope_id}-{slot}-R1{suffix}-HANDOFF.json')}
        result[slot] = preserve(rel(releases / name).removeprefix(rel(MANAGER) + '/'), observed)
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    print(json.dumps({'task': head, 'revision': revision, 'plan': plan_ref, 'releases' if release else 'admissions': result}), flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode in ('reserve', 'reserve-review'):
        reserve(reviews=mode == 'reserve-review')
    elif mode == 'spawn':
        observe_spawn(sys.argv[2])
    elif mode == 'ready':
        observe_ready(sys.argv[2], json.load(sys.stdin))
    else:
        assert mode in ('admit', 'release', 'admit-review', 'release-review')
        admission(release=mode.startswith('release'), reviews=mode.endswith('-review'))
