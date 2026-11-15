"""Admit the distinct Dynamics senior and originating implementer in sequence."""

import json
import subprocess
import sys

from collect_geometry_reviews import put, references
from dynamics_solver_admission import aid, contract, contract_name, native_font_inputs, native_name, role_protocol
from geometry_assignment import ROLES, TOOLS
from geometry_board import capture, preserve
from geometry_initial_stop import latest_roster
from paper_evidence import bounded_record, shard_refs
from prepare_dynamics import SID, UNIT
from prepare_geometry import PLAN, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, keep, read, ref, state, task_state


SYNTHESIS_ID = 'G6-SYNTHESIS-DYNAMICS-R1'
SYNTHESIS_ARTIFACT = 'G6-DYNAMICS-SEN-R1-SYNTHESIS'
ACCEPTANCE_ID = 'G6-ACCEPTANCE-DYNAMICS-R1'


def current_evidence(task, slot, scope=SID):
    o = task['orchestration']

    @task_state.orch.versioned
    def inspect(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            if slot == 'IMPL':
                return task_state.orch.acceptance_current(o, f'G6-ACCEPTANCE-{scope}-R1', value, ROOT, TASK_DIR)
            candidates = task_state.orch.candidate_set(o, scope, value, ROOT, TASK_DIR)
            return candidates, task_state.orch.review_set(o, scope, candidates, ROOT, TASK_DIR)

    return inspect(task)


def stage_senior(task, scope=SID):
    o = task['orchestration']
    candidates, reviews = current_evidence(task, 'SEN', scope)
    assert len(candidates) == len(reviews) == 2
    candidate_refs = {cid: artifact(task, o['candidates'][cid]['artifact_id']) for cid in candidates}
    review_refs = {rid: artifact(task, o['reviews'][rid]['findings']) for rid in reviews}
    rows = [o['candidates'][cid] for cid in candidates] + [o['reviews'][rid] for rid in reviews]
    assigned = [o['assignments'][row['assignment_id']] for row in rows]
    assert all(a['state'] == 'completed' and len(a['fit']['writes']) == 1 for a in assigned)
    board_ref = capture('pre-senior', subtask=scope)
    board = load(board_ref)
    assert board['task'] == ref(TASK) and board['plan'] == ref(PLAN)
    pointers = [*candidate_refs.values(), *review_refs.values(), board_ref, board['snapshot'], *board['exact_message_sources']]
    lineage = []
    for candidate in candidate_refs.values():
        selected = load(candidate)
        claims = load(selected['claim_dispositions'])
        if 'source_coverage' in claims:
            draft = selected['current_draft']
            document, = load(draft['record'])['documents']
            detail = load(document['detail'])
            lineage.extend((selected['claim_dispositions'], *claims['claim_shards'], claims['source_coverage'], selected['terminal'],
                            *references(draft), document['detail'], *document['page_previews'],
                            *(detail[key] for key in ('compile_run', 'query_run', 'pdf_run'))))
            if scope == 'COMPREHENSIVE-MANUSCRIPT':
                lineage.extend(shard_refs(bounded_record(claims['source_coverage']), key='coverage_shards'))
            for key in ('shared_source_checks', 'source_delta'):
                if key in selected:
                    lineage.append(selected[key])
        release_ref = selected['release']
        release = load(release_ref)
        while 'originating_candidate' in selected:
            packet = load(selected['packet'])
            lineage.extend((release_ref, selected['packet'], selected['retained_admission'], selected['originating_candidate'],
                            packet['mapped_review'], packet['first_assessment']))
            selected = load(selected['originating_candidate'])
            release_ref = selected['release']
            release = load(release_ref)
        lineage.extend((release_ref, *[release[k] for k in ('contract', 'solver_checkpoint', 'owner_admission', 'actual_verified_ready')]))
        if 'prior_release' in release:
            lineage.extend((release['prior_release'], release['packet'], selected['retained_admission']))
        if scope == 'RELATIVISTIC':
            solver = o['assignments'][selected['binding']['assignment']]
            for item in solver['context']:
                if not item['path'].endswith('/relativistic-policy-revalidation-input.json'):
                    continue
                revalidated = ref(load(item)['handoff'])
                receipt = load(revalidated)
                lineage.extend((item, revalidated, receipt['retained_admission']))
    for review in review_refs.values():
        value = load(review)
        release = load(value['release'])
        lineage.extend((value['release'], value['first_assessment'], value['terminal']))
        while 'packet' in release:
            lineage.extend((release['packet'], value['retained_admission']))
            selected_packet = load(release['packet'])
            previous = selected_packet['previous_review']
            value = load(previous)
            lineage.extend((previous, value['first_assessment'], value['release']))
            if 'retained_candidate_plan' in selected_packet:
                lineage.extend((selected_packet['retained_candidate_plan'], value['retained_admission']))
            for key in ('prior_scope_disposition', 'previous_scope_verification'):
                if key in selected_packet:
                    lineage.append(selected_packet[key])
            release = load(value['release'])
        lineage.extend(release[k] for k in ('contract', 'reviewer_checkpoint', 'owner_admission', 'actual_verified_ready'))
    lineage = list({reference['path']: reference for reference in lineage}.values())
    for reference in lineage:
        read(reference)
    return ({'current_candidates': candidate_refs, 'passing_reviews': review_refs, 'board': board_ref,
             'board_snapshot': board['snapshot'], 'material_messages': board['material'], 'lineage': lineage},
            [a['fit']['writes'][0] for a in assigned], [*pointers, *lineage], pointers, [])


def stage_implementation(task, scope=SID):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import reference

    acceptance = current_evidence(task, 'IMPL', scope)
    synthesis_id, synthesis_artifact = f'G6-SYNTHESIS-{scope}-R1', f'G6-{scope}-SEN-R1-SYNTHESIS'
    acceptance_id = f'G6-ACCEPTANCE-{scope}-R1'
    assert acceptance['synthesis_id'] == synthesis_id and acceptance['artifact_id'] == synthesis_artifact
    synthesis = artifact(task, synthesis_artifact)
    proposal = load(synthesis)
    selected = proposal['selected_sources']
    o = task['orchestration']
    assert o['assignments'][aid('SEN', scope)]['state'] == 'completed'
    baseline = o['subtasks'][scope]['baseline']
    allowed = set(baseline['writes'])
    paper = load(load(baseline['inputs'][1])['paper_packet'])
    assert selected and set(selected) < allowed and paper['native_entrypoint'] in selected
    for path, item in selected.items():
        assert item['preimage'] == {'state': 'absent'}
        assert not (ROOT / path).exists() and not (ROOT / path).is_symlink()
        read(item['source'])
    precise = [proposal[k] for k in ('claim_dispositions', 'formal_selection', 'material_dispositions')]
    for item in precise:
        reference(item)
    sources = [item['source']['path'] for item in selected.values()]
    sources.extend(item['path'] for item in references(proposal['current_draft']))
    manager, = [r for r in o['acceptances'][acceptance_id]['inspection'] if f'{scope.lower()}-senior-manager-inspection-' in r['path']]
    inspected = load(manager)
    assert inspected['inspected_sources_and_coverage']['selected_sources'] == selected
    claims = load(proposal['claim_dispositions'])
    supporting = [manager, proposal['retained_admission'], *claims['claim_shards'],
                  *inspected['reopened_previews'], *references(load(proposal['formal_selection'])),
                  *[item['source'] for item in selected.values()]]
    coverage = claims.get('source_coverage')
    if coverage:
        supporting.extend([coverage, *references(load(coverage))])
        if scope == 'COMPREHENSIVE-MANUSCRIPT':
            for leaf in shard_refs(bounded_record(coverage), key='coverage_shards'):
                supporting.extend(references(bounded_record(leaf)))
    current_draft = proposal['current_draft']
    record = load(current_draft['record'])
    selected_composition = load(current_draft['composition'])
    supporting.extend(references(selected_composition))
    layout = current_draft['all_page_observation']
    if set(layout) == {'path', 'sha256'}:
        supporting.extend(references(load(layout)))
    for document in record['documents']:
        detail = load(document['detail'])
        supporting.extend([document['detail'], *document['page_previews'],
                           *[detail[key] for key in ('compile_run', 'query_run', 'pdf_run')]])
        supporting.extend(row['original'] for row in detail['source_bundle'])
    if scope == 'RELATIVISTIC':
        selected_candidate = load(inspected['inspected_sources_and_coverage']['selected_candidate'])
        for export in selected_candidate['formal_exports'].values():
            supporting.extend(references(export))
    for row in inspected['inspected_sources_and_coverage']['originating_modules'].values():
        supporting.append(row['source'])
        for phase in ('compile', 'replay'):
            execution = load(row[phase])
            supporting.extend((row[phase], execution['observation'], execution['owner']['admission']))
    supporting = list({(item['path'], item['sha256']): item for item in supporting}.values())
    for item in supporting:
        if item['path'] not in (rel(TASK), rel(PLAN)):
            reference(item)
    sources.extend(item['path'] for item in supporting)
    return ({'acceptance_id': acceptance_id, 'synthesis_id': synthesis_id, 'synthesis': synthesis,
             'selected_sources': selected, 'claim_dispositions': proposal['claim_dispositions'],
             'formal_selection': proposal['formal_selection'], 'current_draft': proposal['current_draft'],
             'manager_synthesis_inspection': manager},
            sources, [synthesis, *precise], [synthesis, *precise, manager], list(selected))


def reserve(slot, *, scope=SID, import_support=None, procedure=None, retained_support_plan=None):
    task = state()
    o = task['orchestration']
    s = o['subtasks'][scope]
    baseline = s['baseline']
    assignment = aid(slot, scope)
    label = scope.title()
    assert task['status'] == 'open' and o['stage'] == 'active' and not s['verified']
    assert not task_state.orch.unresolved(o, manager=False) and assignment not in o['assignments']
    roster = latest_roster()
    active = {row['agent_name'] for row in roster['receipt']['result']['agents'] if row['agent_status'] in ('running', 'pending_init')}
    assert active == {'/root', ACTOR}
    mapped, extra_reads, refs, context, destinations = stage_senior(task, scope) if slot == 'SEN' else stage_implementation(task, scope)
    if procedure is not None:
        mapped['procedure'] = procedure
    if import_support is not None:
        support = load(import_support)
        assert support['baseline'] == s['digest']
        if retained_support_plan is None:
            assert support['plan'] == ref(PLAN)
        else:
            retained = load(retained_support_plan)
            current = load(ref(PLAN))
            unit_id = load(load(baseline['inputs'][1])['paper_packet'])['unit']
            assert support['plan']['sha256'] == retained_support_plan['sha256']
            assert next(row for row in retained['tasks'] if row['task_id'] == unit_id) == next(
                row for row in current['tasks'] if row['task_id'] == unit_id)
            extra_reads.append(retained_support_plan['path'])
            mapped['retained_support_plan'] = retained_support_plan
        for item in support['exact_references']:
            read(item)
        extra_reads.extend([import_support['path'], *[item['path'] for item in support['exact_references']]])
        context.append(import_support)
        mapped['shared_import_support'] = import_support
    plan_ref, task_ref = ref(PLAN), ref(TASK)
    policy_ref, common_ref, memory_ref = baseline['inputs']
    policy = load(policy_ref)
    font_inputs = native_font_inputs(load(common_ref))
    baseline_ref = artifact(task, 'baseline_' + s['digest'])
    logical = next(r for r in baseline['slots'] if r['slot'] == slot)
    function, perspective = logical['function'], logical['perspective']
    native = native_name(slot, scope)
    work = policy['participants'][assignment]['namespace'].removesuffix('/collaboration')
    release = rel(MANAGER / 'releases' / scope / assignment)
    predecessor = task_state.capacity_policy(TASK_DIR)['successor']['predecessor']
    read(predecessor)
    raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                  '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(raw)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    entry = next(item for item in catalog['valid_roles'] if item['name'] == ROLES[slot])
    catalog_path = MANAGER / f'{assignment}-catalog-r{task["revision"]}.json'
    catalog_ref = ref(catalog_path) if catalog_path.exists() else keep(catalog_path.name, raw)
    assert read(catalog_ref) == raw
    role = {'name': entry['name'], 'agents_path': entry['agents_file'], 'role_path': entry['role_file'],
            'agents_sha256': entry['agents_sha256'], 'role_sha256': entry['role_sha256'], 'catalog': catalog_ref}
    assert ref(role['agents_path'])['sha256'] == role['agents_sha256'] and ref(role['role_path'])['sha256'] == role['role_sha256']
    selected_settings = ref(MANAGER.parent / 'bootstrap-g6/actual-manager-settings.json')
    settings = load(selected_settings)
    assert (settings['model'], settings['effort']) == ('gpt-6.1-sol', 'max')
    contract_file = contract_name(slot, scope)
    if retained_support_plan is not None:
        contract_file = contract_file.removesuffix('.json') + '-retained-plan.json'
    paths = [*baseline['reads'], *extra_reads, *[item['path'] for item in font_inputs], *destinations, rel(TASK), rel(PLAN), work, release, predecessor['path'],
             rel(MANAGER / contract_file), catalog_ref['path'], baseline_ref['path'],
             *[v['namespace'] for v in policy['participants'].values()], *[r['path'] for r in [*baseline['inputs'], *refs]]]
    paths = list(dict.fromkeys(paths))
    reads = [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]
    writes = [work, *destinations]
    objective = {'SEN': f'Synthesize both exact independent {label} proposals and current mapped reviews into one coherent selection.',
                 'IMPL': f'Install and verify the exact accepted current {label} selection, including its qualified integrated native draft.'}[slot]
    deliverable = {'SEN': 'Exact source selection, claim and formal dispositions, current qualified draft and material review dispositions with stopped evidence.',
                   'IMPL': 'Exact installed sources, verified integrated claim and formal dispositions, current qualified draft and terminal evidence.'}[slot]
    required = ['SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', role['agents_path'], role['role_path'],
                'Policies/physics-research.md', 'Policies/physics-publication.md', '.agents/skills/communication/SKILL.md',
                '.agents/skills/communication-physics-writing/SKILL.md', '.agents/skills/communication-physics-writing/references/lean-typst-publication.md',
                '.agents/skills/collaborate/SKILL.md']
    details = preserve(contract_file, {
        'task_id': task['task_id'], 'execution_id': o['execution_id'], 'generation': o['generation'], 'subtask_id': scope,
        'assignment_id': assignment, 'native_id': native, 'slot': slot, 'function': function,
        'settings': {'model': settings['model'], 'effort': settings['effort']}, 'role': role, 'required_reads': required,
        'baseline': baseline_ref, 'inputs': baseline['inputs'], 'common_packet': common_ref, 'memory': memory_ref, 'policy': policy_ref,
        'owner_predecessor': predecessor, 'work': work, 'release_directory': release, 'reads': reads, 'writes': writes,
        'native_font_inputs': font_inputs,
        'role_protocol': role_protocol(scope, function, work, release),
        'protected': baseline['protected'], 'objective': objective, 'perspective': perspective, 'criteria': baseline['criteria'],
        'deliverable': deliverable, 'stop': baseline['stop'], **mapped,
        'bootstrap': 'Read only until the manager verifies the actual native receipt and paired role reads and issues both current admission and substantive release.',
    })
    fit = {'objective': objective, 'capabilities': [perspective, 'Lean formalization and source-faithful scientific Typst'],
           'reads': reads, 'writes': writes, 'deliverable': deliverable, 'tools': ['exec_command', 'view_image'],
           'skills': ['communication', 'communication-physics-writing', 'collaborate'], 'authority': baseline['authority'],
           'risk': 'Loss of source premises, an unsupported proof or recovery claim, incompatible source selection or evidence drift.',
           'stop': baseline['stop'], 'rationale': perspective}
    roster_digest = roster['native_output_row_sha256'][:12]
    runtime = preserve(f'{assignment}-reserve-runtime-r{task["revision"]}-{roster_digest}.json', {
        'actual_roster': roster, 'available_slots': 2, 'native_depth': 2, 'tools': TOOLS, 'selected_manager_settings': selected_settings})
    assert ref(TASK) == task_ref and ref(PLAN) == plan_ref
    after = put(task, 'assignment.reserve', {'assignment_id': assignment, 'subtask_id': scope, 'slot': slot, 'role': role,
                'fit': fit, 'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [runtime]},
                'settings': o['settings'], 'context': [baseline_ref, *baseline['inputs'], *context, details]},
                f'Reserved the distinct {label} {function}.', f'Fresh current role catalog and exact contract SHA-256 {details["sha256"]}.',
                'Verify the actual native launch, inherited settings, and exact role and input reads before substantive release.')
    assert after['orchestration']['assignments'][assignment]['state'] == 'reserved'
    print(json.dumps({'contract': details, 'native': native, 'task': ref(TASK), 'revision': after['revision']}), flush=True)


def admission(slot, release=False, *, scope_id=SID, unit_id=UNIT):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope, retained_scope

    task = state()
    head, plan_ref = ref(TASK), ref(PLAN)
    plan = load(plan_ref)
    unit = next(row for row in plan['tasks'] if row['task_id'] == unit_id)
    assert unit['status'] == plan['status'] == 'in_progress'
    o = task['orchestration']
    assignment = aid(slot, scope_id)
    current = o['assignments'][assignment]
    assert current['state'] == 'active' and current['native_receipt'] and current['role_reads']
    revision, details_ref = task['revision'], contract(slot, scope_id)
    details = load(details_ref)
    binding = {'task_path': head['path'], 'assignment': assignment, 'actor': current['native_id'],
               'execution': o['execution_id'], 'generation': o['generation']}
    scope = admitted_scope(binding)
    assert rel(scope) == details['work']
    release_dir = ROOT / details['release_directory']
    release_dir.mkdir(parents=True, exist_ok=True)
    phase = f'{scope_id.lower()}-{details["function"]}'
    name = f'{phase}-owner-admission-r{revision}.json'
    observed = {'task': head, 'plan': plan_ref, 'revision': revision, 'binding': binding, 'scope': rel(scope),
                'baseline': details['baseline'], 'policy': details['policy'], 'common_packet': details['common_packet'],
                'contract': details_ref, 'actual_verified_ready': ref(MANAGER / f'{assignment}-verified-ready.json')}
    if slot == 'IMPL' and scope_id == SID:
        protected_path = 'aether-flow-ontology/publication/aether_flow_geometry.typ'
        geometry = ref(MANAGER / 'geometry-final-manager-verification-r1896.json')
        geometry_source = load(load(geometry)['exact_delivery_inspection'])['installed_sources'][protected_path]
        assert protected_path in details['protected'] and protected_path not in details['writes']
        assert ref(protected_path) == geometry_source
        observed['manager_protected_source'] = preserve(f'dynamics-implementer-manager-protected-r{revision}.json', {
            'task': head, 'plan': plan_ref, 'binding': binding, 'verified_geometry': geometry,
            'before_implementation': geometry_source,
        })
    if release:
        previous = ref(release_dir / name)
        assert load(previous) == observed
        checkpoint = ref(scope / f'round1/checkpoints/{phase}-admission-r{revision}.json')
        checked = load(checkpoint)
        assert checked['task'] == head and checked['plan'] == plan_ref and checked['binding'] == binding and checked['scope'] == rel(scope)
        assert checked['retained_admission']['sha256'] == head['sha256'] and retained_scope(binding, checked['retained_admission']) == scope
        for key in ('before_start', 'before_shared_interface'):
            observed_board = checked[key]
            board = load(observed_board) if set(observed_board) == {'path', 'sha256'} else observed_board
            assert board['version'] == 1 and board['remaining'] == 0 and board['checkpoint']
        name = f'{phase}-scientific-release-r{revision}.json'
        suffix = 'SYNTHESIS' if slot == 'SEN' else 'INTEGRATION'
        observed = {**observed, 'status': f'exact_current_substantive_{scope_id.title()}_{details["function"]}_release',
                    'owner_admission': previous, 'checkpoint': checkpoint, 'handoff': rel(scope / f'round1/{scope_id}-{slot}-R1-{suffix}-HANDOFF.json')}
    exact = preserve(rel(release_dir / name).removeprefix(rel(MANAGER) + '/'), observed)
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    print(json.dumps({'task': head, 'revision': revision, 'plan': plan_ref, 'release' if release else 'admission': exact}), flush=True)


if __name__ == '__main__':
    mode, slot = sys.argv[1:]
    assert slot in ('SEN', 'IMPL')
    if mode == 'reserve':
        reserve(slot)
    else:
        assert mode in ('admit', 'release')
        admission(slot, release=mode == 'release')
