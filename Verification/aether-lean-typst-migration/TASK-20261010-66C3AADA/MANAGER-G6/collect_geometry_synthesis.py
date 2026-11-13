"""Inspect and record the exact current Geometry synthesis and acceptance."""

import json
import re
import sys

from collect_geometry_reviews import put, references
from geometry_admission import contract, inspect_identity
from geometry_board import capture
from geometry_initial_stop import latest_roster
from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, keep, read, ref, state, task_state


FIXED = 1875
SENIOR = 'G6-GEOMETRY-SEN'
LEAF = 'G6-GEOMETRY-SEN-R1-SYNTHESIS'
SYNTHESIS = 'G6-SYNTHESIS-GEOMETRY-R1'
ACCEPTANCE = 'G6-ACCEPTANCE-GEOMETRY-R1'
INSPECTED = f'geometry-senior-manager-inspection-r{FIXED}.json'
HANDOFF_SHA = 'e1c43514d7cf6710300665aaf654c41789cf3b33c7ff71a445aaccf277909632'
VISUALLY_REOPENED = {
    4: 'e9780943f53ed6b6296c985e6fcadb94d5aa51301541ed1c6659431d9012924e',
    6: '8cfe43273ee309a85cb978c938173e90af7741078d9e66efab5a4917d671db2b',
}


@task_state.orch.versioned
def current_pair(task):
    o = task['orchestration']
    with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(task, TASK_DIR)):
        candidate_ids = task_state.orch.candidate_set(o, SID, task, ROOT, TASK_DIR)
        review_ids = task_state.orch.review_set(o, SID, candidate_ids, ROOT, TASK_DIR)
    return candidate_ids, review_ids


def sources_and_claims(handoff, details):
    formal = load(handoff['formal_selection_and_target_needs'])
    selection = load(handoff['source_selection'])
    claims = load(handoff['claim_dispositions'])
    frozen = load(claims['paper_packet'])
    for value in (formal, selection, claims):
        assert value['task'] == handoff['task'] and value['plan'] == handoff['plan']
    assert formal['baseline'] == claims['baseline'] == handoff['baseline']
    assert formal['current_candidates'] == handoff['current_candidates']
    assert formal['passing_reviews'] == handoff['passing_reviews']
    selected = handoff['selected_sources']
    unselected = handoff['unselected_allowed_destinations']
    assert selected == formal['selected_sources'] and unselected == formal['unselected_allowed_destinations']
    assert set(selected) | set(unselected) == set(frozen['proposed_exclusive_writes'])
    assert not set(selected) & set(unselected)
    for destination, proposed in selected.items():
        assert proposed['preimage'] == {'state': 'absent'}
        target = ROOT / destination
        assert not target.exists() and not target.is_symlink()
        read(proposed['source'])
    b = load(details['current_candidates']['G6-CANDIDATE-GEOMETRY-B-R1-V2'])
    lean = {path: data['source'] for path, data in selected.items() if path.endswith('.lean')}
    assert lean == {path: data for path, data in b['proposed_installation_sources'].items() if path.endswith('.lean')}
    assert len(lean) == len(formal['modules']) == formal['formal_module_count'] == 14
    assert {row['destination'] for row in formal['modules']} == set(lean)
    theorems, definitions = [], []
    for row in formal['modules']:
        source = row['candidate_source']
        assert source == lean[row['destination']]
        actual = read(source).decode('utf-8')
        needs = row['public_theorem_target_needs']
        expected_theorems = {name for name, spec in needs.items() if spec['kind'] == 'theorem'}
        assert set(re.findall(r'^theorem (\w+)', actual, re.M)) == expected_theorems
        for name, spec in needs.items():
            if spec['kind'] == 'theorem':
                theorems.append(row['module'] + '.' + name)
            else:
                assert spec['kind'] == 'def' and re.search(r'^def ' + re.escape(name) + r'\b', actual, re.M)
                definitions.append(row['module'] + '.' + name)
        for reference in references([row['originating_compile'], row['originating_replay'], row['originating_export']]):
            read(reference)
    assert len(set(theorems)) == len(theorems) == formal['new_candidate_theorem_count'] == 36
    assert definitions == ['AEtherFlow.GRBenchmark.Curvature.ordered']
    assert formal['current_public_G05T'] == 'pending'
    assert formal['proof_limits']['total_seconds'] == 300 and formal['proof_limits']['observed_rss_bytes'] == 8 << 30
    assert formal['delivery_limits']['total_milliseconds'] == 300_000 and formal['delivery_limits']['memory_bytes'] == 4 << 30
    rows = [row for shard in claims['claim_shards'] for row in load(shard)['rows']]
    assert len(rows) == len({row['claim_id'] for row in rows}) == 70
    assert {row['claim_id'] for row in rows} == set(frozen['claims'])
    owned = [row for row in rows if row['geometry_owner_duty']]
    assert {row['claim_id'] for row in owned} == set(frozen['home_owner_claims'])
    assert {row['geometry_owner_duty'] for row in owned} == set(frozen['owned_obligations'])
    assert all(row['retained_argument'] and row['individually_remaining_duty'] for row in owned)
    assert claims['reuse_edges'] == frozen['dependency_reuse']
    assert claims['source_occurrence_claims'] == frozen['source_occurrence_claims']
    views = load(claims['source_views'])
    assert {row['source_group'] for row in views['views']} == set(frozen['source_view_ids'])
    forward = load(claims['forward_source_coverage'])
    assert len(forward['line_runs']) == 89 and forward['current_source'] == selection['selected_native']
    native = handoff['current_draft']['source']
    assert native == selected[frozen['native_entrypoint']]['source'] == selection['selected_native'] == claims['current_native_source']
    native_text = read(native).decode('utf-8')
    assert all(fragment in native_text for fragment in (
        'first spatial derivatives of the lapse remainder', 'first and second spatial derivatives',
        'g(u, xi) = 0', 'Ricci-flatness suffices', '#v(0.45em)'))
    return {'native_source': native, 'selected_lean': lean, 'source_destinations': list(selected), 'candidate_theorems': theorems,
            'definition_only': definitions, 'claims': len(rows), 'owned_duties': len(owned),
            'reuse_edges': len(claims['reuse_edges']), 'source_occurrence_claims': len(claims['source_occurrence_claims']),
            'source_view_groups': len(frozen['source_view_ids'])}


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import native_delivery
    from run_confined import native_processes
    from source_records import retained_scope

    assert task['revision'] == FIXED
    details = load(contract('SEN'))
    release = ref(ROOT / details['release_directory'] / f'geometry-senior-release-r{FIXED}.json')
    admitted = load(release)
    task_ref, plan = ref(TASK), ref(PLAN)
    assert admitted['task'] == task_ref and admitted['plan'] == plan
    scope = ROOT / details['work']
    source = ref(admitted['handoff'])
    assert source['sha256'] == HANDOFF_SHA and (ROOT / source['path']).is_relative_to(scope)
    h = load(source)
    assert h['status'] == 'coherent_proposal_complete_stopped' and h['release'] == release
    assert h['task'] == task_ref and h['plan'] == plan and h['binding'] == admitted['binding']
    assert h['baseline'] == admitted['baseline'] and h['round'] == 1 and not h['resolved_conflicts']
    retained = h['retained_task']
    assert retained['sha256'] == task_ref['sha256'] and retained_scope(h['binding'], retained) == scope
    actual = inspect_identity(h['native_identity'])
    manager_admission = load(admitted['current_admission'])
    assert actual == load(manager_admission['ready'])['observed']
    roster = latest_roster()
    assert roster['observed_at'] > manager_admission['actual_roster']['observed_at']
    states = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert states['/root'] == states[ACTOR] == 'running'
    assert set(states[actual['native_id']]) == {'completed'}
    o = task['orchestration']
    assert o['assignments'][SENIOR]['state'] == 'active'
    ids, rids = current_pair(task)
    assert h['candidate_ids'] == ids and h['review_ids'] == rids
    assert h['current_candidates'] == {cid: artifact(task, o['candidates'][cid]['artifact_id']) for cid in ids}
    assert h['passing_reviews'] == {rid: artifact(task, o['reviews'][rid]['findings']) for rid in rids}
    selection = sources_and_claims(h, details)
    for reference in references(h['original_and_predecessor']):
        read(reference)
    draft = h['current_draft']
    record, manifest, delivery_scope = native_delivery._inspect(ROOT / draft['record']['path'], reviewed=False)
    assert delivery_scope == scope and record['manifest'] == draft['manifest']
    assert record['owner'] == h['binding'] and record['owner_admission']['sha256'] == task_ref['sha256']
    assert record['state'] == draft['state'] == 'pending_review'
    document, = record['documents']
    declaration, = manifest['documents']
    assert declaration['channel'] == draft['channel'] == 'research_draft'
    assert declaration['composition'] == draft['composition'] and document['id'] == 'aether-flow-geometry'
    assert document['page_count'] == draft['page_count'] == 8 and len(load(draft['label_inventory'])['labels']) == draft['label_count'] == 77
    visual = load(draft['all_page_observation'])
    assert visual['record'] == draft['record'] and visual['pdf'] == draft['pdf'] and visual['source'] == draft['source']
    assert visual['pages_inspected'] == list(range(1, 9))
    assert [row['preview'] for row in visual['pages']] == document['page_previews']
    assert visual['context_sufficient'] and not (visual['material_clipping'] or visual['material_glyph_collision'] or visual['missing_glyphs_observed'])
    inspected_pages = {n: document['page_previews'][n - 1] for n in VISUALLY_REOPENED}
    assert {n: p['sha256'] for n, p in inspected_pages.items()} == VISUALLY_REOPENED
    for reference in [*inspected_pages.values(), draft['pdf'], draft['owner_reopen']]:
        read(reference)
    material = load(h['material_dispositions'])
    assert material['both_current_passes'] == h['passing_reviews']
    assert material['historical_verdicts'] == details['previous_reviews']
    assert material['exact_visual_observation'] == draft['all_page_observation']
    assert len(material['mapped_findings_and_local_layout']) == 5 and not material['eligible_material_threads']
    assert load(h['current_board_assessment'])['eligible'] and not load(h['current_board_assessment'])['pending']
    assert load(h['current_board_snapshot'])['payload']['included'] == 0
    for checkpoint in h['board_checkpoints'].values():
        assert load(checkpoint)['remaining'] == 0
    terminal = load(h['terminal'])
    assert terminal['task'] == task_ref and terminal['plan'] == plan and terminal['binding'] == h['binding']
    assert terminal['all_native_runs_reaped'] and not terminal['current_matching'] and terminal['new_lean_runs'] == 0
    assert len(terminal['native_runs']) == len(terminal['native_identities']) == 6
    observed = native_processes()
    for reference in terminal['native_runs']:
        run = load(reference)
        assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal']
        assert not run['remaining_processes']
        assert not [p for p in run['observed_processes'] if p['pid'] in observed and observed[p['pid']]['start'] == p['start']]
    assert ref(TASK) == task_ref and ref(PLAN) == plan
    return {'status': 'independently_inspected_exact_current_geometry_synthesis', 'task': task_ref, 'plan': plan,
            'handoff': source, 'senior': actual, 'actual_native_roster': roster, 'terminal': h['terminal'],
            'retained_admission': retained, 'current_candidates': h['current_candidates'], 'current_reviews': h['passing_reviews'],
            'inspected_source_and_coverage': selection, 'current_draft': draft, 'manager_visual_pages': inspected_pages,
            'manager_visual_findings': 'Page 4 has readable clearance above the boxed equation. Page 6 shows the spatial premise, weak-static derivative scope and Ricci-flat condition with distinct text and equation baselines.',
            'material_dispositions': h['material_dispositions']}


def collect():
    task = state()
    assert FIXED <= task['revision'] <= FIXED + 4
    path = MANAGER / INSPECTED
    if not path.exists():
        keep(INSPECTED, encoded(inspect(task)))
    inspected = ref(path)
    checked = load(inspected)
    assert checked['plan'] == ref(PLAN)
    print(json.dumps({'manager_inspection': inspected}), flush=True)
    proposal = checked['handoff']
    h = load(proposal)
    if task['orchestration']['assignments'][SENIOR]['state'] != 'completed':
        task = put(task, 'assignment.observe', {'assignment_id': SENIOR, 'receipt': checked['actual_native_roster']['receipt'],
                   'changes': [proposal, h['terminal'], inspected]}, 'Reconciled the stopped Geometry senior and all six delivery processes.',
                   f'Exact actual native receipt and direct manager inspection SHA-256 {inspected["sha256"]}.',
                   'Register the exact coherent senior proposal.')
    if LEAF not in task['orchestration']['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': LEAF, 'assignment_id': SENIOR, 'source_path': proposal['path']},
                   'Registered the exact independently inspected Geometry senior proposal.', f'Handoff SHA-256 {proposal["sha256"]}.',
                   'Record the one coherent implementation proposal against both current mapped passes.')
    registered = artifact(task, LEAF)
    assert registered['sha256'] == proposal['sha256']
    ids, rids = current_pair(task)
    assert ids == h['candidate_ids'] and rids == h['review_ids']
    if SYNTHESIS not in task['orchestration']['syntheses']:
        data = {'synthesis_id': SYNTHESIS, 'assignment_id': SENIOR, 'candidate_ids': ids, 'review_ids': rids,
                'baseline': h['baseline']['sha256'], 'round': h['round'], 'artifact_id': LEAF,
                'dispositions': h['dispositions'], 'resolved_conflicts': h['resolved_conflicts']}
        task = put(task, 'synthesis.record', data, 'Recorded one coherent Geometry synthesis using both current mapped passes.',
                   f'Exact proposal and independent check SHA-256 {inspected["sha256"]}.',
                   'Refresh current collaboration assessment before accepting the exact implementation scope.')
    if ACCEPTANCE not in task['orchestration']['acceptances']:
        assert task['revision'] == FIXED + 3
        board = capture('pre-acceptance', [])
        assessed = load(board)
        assert assessed['task'] == ref(TASK) and not assessed['material']
        assert assessed['assessment']['eligible'] and not assessed['assessment']['pending']
        data = {'acceptance_id': ACCEPTANCE, 'synthesis_id': SYNTHESIS,
                'inspection': [inspected, board, h['source_selection'], h['claim_dispositions'],
                               h['formal_selection_and_target_needs'], h['material_dispositions'], h['current_draft']['all_page_observation']]}
        task = put(task, 'acceptance.record', data, 'Accepted the exact Geometry proposal for separate implementation and current verification.',
                   'Current mapped passes, 70 claim dispositions, 43 named duties, absent preimages and qualified eight-page draft were independently reopened.',
                   'Reserve the distinct implementer and use the independent exact proof-target and public acceptance route.')
    assert task['revision'] == FIXED + 4
    outcome = keep(f'geometry-accepted-synthesis-r{task["revision"]}.json', encoded({
        'status': 'current_exact_geometry_proposal_accepted_for_implementation', 'task': ref(TASK), 'plan': ref(PLAN),
        'proposal': registered, 'synthesis': SYNTHESIS, 'acceptance': ACCEPTANCE, 'inspection': inspected,
        'current_candidates': h['current_candidates'], 'current_reviews': h['passing_reviews'],
    }))
    print(json.dumps({'accepted': outcome}), flush=True)


if __name__ == '__main__':
    collect()
