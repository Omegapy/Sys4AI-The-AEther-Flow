"""Reopen the exact stopped Dynamics synthesis and record its scoped acceptance."""

import hashlib
import json
import sys

from collect_dynamics_candidates import process_identities
from collect_geometry_reviews import put, references
from dynamics_integration_admission import ACCEPTANCE_ID, SYNTHESIS_ARTIFACT, SYNTHESIS_ID, current_evidence
from dynamics_solver_admission import aid, contract
from geometry_board import capture, preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_dynamics import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref, state


FIXED = 1948
INSPECTION = f'dynamics-senior-manager-inspection-r{FIXED}.json'


def originating_formal(candidate, slot):
    current = load(candidate)
    original = load(current['originating_candidate'])
    if slot == 'A':
        entries = {row['module']: row for ref in original['formal_run_indexes'] for row in load(ref)['modules'].values() if row.get('replay')}
    else:
        entries = {row['qualified_module']: row for row in original['qualified_Lean_modules'].values()}
    assert len(entries) == 12
    return entries


def inspect_sources(handoff, details):
    common = load(details['common_packet'])
    frozen = load(common['paper_packet'])
    selected = handoff['selected_sources']
    assert set(selected) == set(frozen['proposed_exclusive_writes']) and len(selected) == 14
    for destination, value in selected.items():
        assert value['preimage'] == {'state': 'absent'}
        assert not (ROOT / destination).exists() and not (ROOT / destination).is_symlink()
        read(value['source'])
    modules = {destination.removeprefix('aether-flow-ontology/lean/').removesuffix('.lean').replace('/', '.'): value['source']
               for destination, value in selected.items() if destination.endswith('.lean')}
    formal = load(handoff['formal_selection'])
    selected_slot, = [slot for slot in ('A', 'B') if
                      handoff['current_candidates'][f'G6-CANDIDATE-DYNAMICS-{slot}-R1-V2'] == formal['selected_candidate']]
    chain = originating_formal(formal['selected_candidate'], selected_slot)
    assert len(modules) == 12 and set(chain) == set(modules)
    selected_formal_modules = formal['modules']
    assert {row['qualified_module'] for row in selected_formal_modules.values()} == set(modules)
    for name, row in chain.items():
        assert row['source']['sha256'] == modules[name]['sha256']
        compile_run, replay_run = load(row['compile']), load(row['replay'])
        assert compile_run['request']['module'] == replay_run['request']['module'] == name
        assert compile_run['sources'] == replay_run['sources'] == [row['source']]
        assert compile_run['objects'] == replay_run['objects'] and replay_run['compile'] == row['compile']
        assert compile_run['imports'] == replay_run['imports'] == row['imports']
        assert compile_run['profile'] == replay_run['profile'] == common['native']['proof_profile']
        assert compile_run['qualification'] == replay_run['qualification'] == common['native']['proof_boundary']
        for step in (compile_run, replay_run):
            receipt = load(step['observation'])
            assert receipt['status'] == 'passed' and receipt['terminal_reaped'] and receipt['descendants_terminal']
            assert not receipt['remaining_processes']
    for module in selected_formal_modules.values():
        name = module['qualified_module']
        assert module['source']['sha256'] == modules[name]['sha256']
        assert all(module[phase] == chain[name][phase] for phase in ('compile', 'replay'))
    assert formal['compile_replay_count'] == 24 and formal['public_acceptance'] == 'unverified'
    assert formal['source_to_GR_recovery'] is False and formal['declaration_count'] == len(formal['declarations']) == 63
    declaration_claim_pairs = set()
    for name, row in formal['declarations'].items():
        module = selected_formal_modules[row['module']]
        span = row['source_span']
        assert span['source'] == module['source']
        lines = read(span['source']).splitlines(keepends=True)
        assert 0 < span['start_line'] <= span['end_line'] <= len(lines)
        raw_span = b''.join(lines[span['start_line'] - 1:span['end_line']])
        assert hashlib.sha256(raw_span).hexdigest() == span['span_sha256']
        assert name.rsplit('.', 1)[1].encode() in raw_span
        assert row['public_acceptance'] == 'unverified' and row['required_independent_gate']
        assert row['named_remaining_scope'] and row['qualified_compile_replay'] == 'reopened_exact_successful_candidate_evidence'
        declaration_claim_pairs.update((name, claim) for claim in row['claim_ids'])
    for leaf in references(formal):
        if leaf['path'] == handoff['task']['path']:
            assert leaf == handoff['task']
        else:
            read(leaf)
    claims = load(handoff['claim_dispositions'])
    assert claims['paper_packet'] == common['paper_packet']
    assert {name: claims['counts'][name] for name in common['counts']} == common['counts']
    assert claims['current_formal_selection'] == handoff['formal_selection']
    rows = {}
    for shard in claims['claim_shards']:
        for index, row in enumerate(load(shard)['rows']):
            claim = row['claim']
            assert claim not in rows and claims['claim_index'][claim] == {'leaf': shard, 'json_pointer': f'/rows/{index}'}
            assert row['frozen_claim'] == frozen['claim_leaf_bindings'][claim]
            read(row['frozen_claim']['leaf'])
            assert row['source_to_GR_recovery'] is False
            rows[claim] = row
    assert len(rows) == 41 and set(rows) == set(claims['claim_index']) == set(frozen['claims'])
    assert claims['dependency_reuse'] == frozen['dependency_reuse']
    assert claims['source_view_group_ids'] == frozen['source_view_ids']
    owner_rows = {claim: row for claim, row in rows.items() if row['owner_unit'] == 'TASK-017'}
    assert set(owner_rows) == set(frozen['home_owner_claims']) and len(owner_rows) == 22
    assert {row['named_duty']['id'] for row in owner_rows.values()} == set(frozen['owned_obligations'])
    for claim, row in owner_rows.items():
        assert row['named_duty']['id'] == row['frozen_obligation']['id']
        assert row['specific_remaining_work'] and row['retained_argument'] and row['public_acceptance'] == 'unverified'
        for named in row['candidate_declarations']:
            assert (named['declaration'], claim) in declaration_claim_pairs
    return {'selected_sources': selected, 'originating_formal_slot': selected_slot, 'originating_modules': chain,
            'counts': common['counts'], 'formal_selection': handoff['formal_selection'], 'claim_dispositions': handoff['claim_dispositions']}


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import native_delivery
    from run_confined import native_processes
    from source_records import retained_scope

    assert task['revision'] == FIXED
    head, plan = ref(TASK), ref(PLAN)
    details = load(contract('SEN'))
    release_ref = ref(ROOT / details['release_directory'] / f'dynamics-senior-scientific-release-r{FIXED}.json')
    release = load(release_ref)
    handoff_ref = ref(release['handoff'])
    h = load(handoff_ref)
    assert release['task'] == h['task'] == head and release['plan'] == h['plan'] == plan
    assert h['release'] == release_ref and h['binding'] == release['binding']
    assert h['status'] == 'coherent_proposal_complete_stopped' and not h['resolved_conflicts']
    own = h['retained_admission']
    assert own['sha256'] == head['sha256'] and retained_scope(h['binding'], own) == ROOT / details['work']
    ids, rids = current_evidence(task, 'SEN')
    o = task['orchestration']
    assert h['current_candidates'] == details['current_candidates'] == {cid: artifact(task, o['candidates'][cid]['artifact_id']) for cid in ids}
    assert h['passing_reviews'] == details['passing_reviews'] == {rid: artifact(task, o['reviews'][rid]['findings']) for rid in rids}
    inspected = inspect_sources(h, details)
    draft = h['current_draft']
    assert draft['source'] == h['selected_sources']['aether-flow-ontology/publication/aether_flow_dynamics.typ']['source']
    for leaf in references(draft):
        read(leaf)
    record, manifest, _ = native_delivery._inspect(ROOT / draft['record']['path'], reviewed=False)
    assert record['manifest'] == draft['manifest'] and record['state'] == 'pending_review'
    document, = record['documents']
    declared, = manifest['documents']
    assert declared['channel'] == 'research_draft' and declared['composition'] == draft['composition']
    assert document['id'] == 'aether-flow-dynamics' and document['page_count'] == draft['page_count']
    assert len(document['page_previews']) == draft['page_count']
    for leaf in document['page_previews']:
        read(leaf)
    visual = load(draft['all_page_observation'])
    assert visual
    page_receipts = [ref(path) for path in MANAGER.glob(f'dynamics-senior-manager-rendered-pages-r{FIXED}*.json')]
    manager_visual, = [item for item in page_receipts if load(item)['owner_record'] == draft['record']]
    observed_pages = load(manager_visual)
    assert observed_pages['task'] == head and observed_pages['plan'] == plan and observed_pages['owner_record'] == draft['record']
    assert observed_pages['inspected_previews'] == {str(n): document['page_previews'][n - 1] for n in (2, 3, 4, 5)}
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    assert set(statuses[details['native_id']]) == {'completed'}
    stopped = last_stop(details['native_id'], load(release['actual_verified_ready'])['observed'])
    for board in references(h['board_checkpoints']):
        assert load(board)['remaining'] == 0
    terminal = load(h['terminal'])
    assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == h['binding']
    assert terminal['all_native_runs_reaped'] and not terminal['current_matching'] and terminal['new_lean_runs'] == 0
    for leaf in references(terminal):
        read(leaf)
    assert len(terminal['native_runs']) == 6 and len(terminal['delivery_attempts']) == 2
    for leaf in terminal['native_runs']:
        run = load(leaf)
        assert run['status'] == 'passed' and run['terminal_reaped'] and run['descendants_terminal']
        assert not run['remaining_processes'] and not run['descendant_inventory_unknown']
    now = native_processes()
    identities = set(process_identities(terminal))
    assert not [(pid, start) for pid, start in identities if pid in now and tuple(now[pid]['start']) == start]
    assert not h['dispositions']['unresolved']
    read(h['material_dispositions'])
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'status': 'exact_current_Dynamics_synthesis_reopened', 'task': head, 'plan': plan,
            'handoff': handoff_ref, 'actual_roster': roster, 'native_stop': stopped, 'terminal': h['terminal'],
            'current_draft': draft, 'inspected_sources_and_coverage': inspected, 'material_dispositions': h['material_dispositions'],
            'candidate_ids': ids, 'review_ids': rids, 'reopened_previews': document['page_previews'], 'manager_visual': manager_visual}


def collect(inspect_synthesis=inspect, *, scope=SID, fixed=FIXED):
    task = state()
    assert fixed <= task['revision'] <= fixed + 4
    label = scope.title()
    synthesis_id, synthesis_artifact = f'G6-SYNTHESIS-{scope}-R1', f'G6-{scope}-SEN-R1-SYNTHESIS'
    acceptance_id = f'G6-ACCEPTANCE-{scope}-R1'
    name = f'{scope.lower()}-senior-manager-inspection-r{fixed}.json'
    path = MANAGER / name
    if not path.exists():
        preserve(name, inspect_synthesis(task))
    inspected = ref(path)
    checked = load(inspected)
    h = load(checked['handoff'])
    assert checked['plan'] == ref(PLAN)
    senior = aid('SEN', scope)
    if task['orchestration']['assignments'][senior]['state'] != 'completed':
        task = put(task, 'assignment.observe', {'assignment_id': senior, 'receipt': checked['actual_roster']['receipt'],
                   'changes': [checked['handoff'], checked['terminal'], inspected]}, f'Reconciled the stopped {label} senior and exact delivery evidence.',
                   f'Exact native stop and independent manager inspection SHA-256 {inspected["sha256"]}.', f'Register the coherent exact {label} proposal.')
    if synthesis_artifact not in task['orchestration']['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': synthesis_artifact, 'assignment_id': senior, 'source_path': checked['handoff']['path']},
                   f'Registered the exact stopped {label} senior synthesis.', f'Handoff SHA-256 {checked["handoff"]["sha256"]}.',
                   'Record exact selected proof, manuscript and mapped-review dispositions.')
    selected = artifact(task, synthesis_artifact)
    assert selected['sha256'] == checked['handoff']['sha256']
    ids, rids = current_evidence(task, 'SEN', scope)
    assert ids == checked['candidate_ids'] and rids == checked['review_ids']
    baseline = task['orchestration']['subtasks'][scope]
    if synthesis_id not in task['orchestration']['syntheses']:
        data = {'synthesis_id': synthesis_id, 'assignment_id': senior, 'candidate_ids': ids, 'review_ids': rids,
                'baseline': baseline['digest'], 'round': baseline['round'], 'artifact_id': synthesis_artifact,
                'dispositions': checked.get('canonical_dispositions', h['dispositions']), 'resolved_conflicts': h['resolved_conflicts']}
        task = put(task, 'synthesis.record', data, f'Recorded one coherent {label} selection against both exact current mapped approvals.',
                   f'Exact source, formal, claim and qualified draft inspection SHA-256 {inspected["sha256"]}.',
                   'Reopen material dispositions before accepting the exact implementation grant.')
    if acceptance_id not in task['orchestration']['acceptances']:
        board_ref = capture('pre-acceptance', [], subtask=scope)
        board = load(board_ref)
        assert board['task'] == ref(TASK) and board['plan'] == ref(PLAN) and not board['material']
        assert board['assessment']['eligible'] and not board['assessment']['pending']
        coverage = checked['inspected_sources_and_coverage']
        counts = coverage['counts']
        layout = h['current_draft']['all_page_observation']
        if set(layout) != {'path', 'sha256'}:
            layout = layout['record']
        read(layout)
        task = put(task, 'acceptance.record', {'acceptance_id': acceptance_id, 'synthesis_id': synthesis_id,
                   'inspection': [inspected, board_ref, h['formal_selection'], h['claim_dispositions'], h['material_dispositions'],
                                  layout, checked['manager_visual']]},
                   f'Accepted the exact {label} source and evidence selection for separate implementation.',
                   (f'Verified {counts["claims"]} claim rows, {counts["owned_obligations"]} home duties, '
                    f'{len(coverage["originating_modules"])} exact Lean source and native evidence pairs, and the qualified selected draft.'),
                   'Reserve a distinct originating implementer for the exact accepted destinations and integrated draft.')
    assert task['revision'] == fixed + 4
    result = preserve(f'{scope.lower()}-accepted-synthesis-r{task["revision"]}.json', {
        'task': ref(TASK), 'plan': ref(PLAN), 'synthesis': synthesis_id, 'acceptance': acceptance_id,
        'proposal': selected, 'inspection': inspected, 'current_draft': h['current_draft']})
    print(json.dumps({'accepted': result, 'task': ref(TASK), 'revision': task['revision']}), flush=True)


if __name__ == '__main__':
    collect()
