"""Reopen the exact current Consistency synthesis before manager acceptance."""

from functools import partial
import sys

from collect_consistency_candidates import inspect_sources
from collect_dynamics_candidates import process_identities
from collect_dynamics_synthesis import collect
from collect_geometry_reviews import references
from dynamics_integration_admission import current_evidence
from dynamics_solver_admission import contract
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_consistency import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref


def inspect(task, fixed, *, scope=SID, unit='TASK-018', material_check=None, disposition_check=None):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from native_delivery import _inspect
    from records_v2 import span
    from run_confined import native_processes
    from source_records import reference, retained_scope

    assert task['revision'] == fixed
    head, plan = ref(TASK), ref(PLAN)
    details = load(contract('SEN', scope))
    release_ref = ref(ROOT / details['release_directory'] / f'{scope.lower()}-senior-scientific-release-r{fixed}.json')
    release = load(release_ref)
    handoff_ref = ref(release['handoff'])
    h = load(handoff_ref)
    assert h['task'] == release['task'] == head and h['plan'] == release['plan'] == plan
    assert h['status'] == 'coherent_proposal_complete_stopped' and h['release'] == release_ref
    assert h['binding'] == release['binding'] and not h['resolved_conflicts']
    own = h['retained_admission']
    assert own['sha256'] == head['sha256'] and retained_scope(h['binding'], own) == ROOT / details['work']
    o = task['orchestration']
    candidates, reviews = current_evidence(task, 'SEN', scope)
    current_set = release if 'current_candidates' in release else details
    assert h['current_candidates'] == current_set['current_candidates'] == {cid: artifact(task, o['candidates'][cid]['artifact_id']) for cid in candidates}
    assert h['passing_reviews'] == current_set['passing_reviews'] == {rid: artifact(task, o['reviews'][rid]['findings']) for rid in reviews}
    chosen = h.get('selected_candidate_ref', h['selected_candidate'])
    chosen_id, = [cid for cid, item in h['current_candidates'].items() if item == chosen]
    assert h['selected_candidate'] in (chosen_id, chosen)
    selected = load(chosen)
    assert h['selected_sources'] == selected['selected_sources'] and h['claim_dispositions'] == selected['claim_dispositions']
    assert h['current_draft'] == selected['current_draft']
    common = load(details['common_packet'])
    paper = load(common['paper_packet'])
    candidate_scope = retained_scope(selected['binding'], selected['retained_admission'])
    inspect_sources(selected, paper, common['native'], candidate_scope, unit=unit)
    formal = load(h['formal_selection'])
    assert formal.get('selected_candidate_ref', formal['selected_candidate']) == chosen
    assert formal['selected_candidate'] in (chosen_id, chosen) and formal['originating_modules'] == selected['formal_module_pairs']
    assert formal['public_formal_acceptance'] == 'unverified' and formal['source_to_GR_recovery'] is False
    exact_formal = {(item['path'], item['sha256']): item for item in references(formal)}
    for item in exact_formal.values():
        if item['path'] == head['path'] and item != head:
            historical = [row['retained_admission'] for row in selected['formal_module_pairs'].values()
                          if row.get('proof_task') == item and row['retained_admission']['sha256'] == item['sha256']]
            if selected['task'] == item and selected['retained_admission']['sha256'] == item['sha256']:
                historical.append(selected['retained_admission'])
            assert historical and all(retained_scope(selected['binding'], ref_) == candidate_scope for ref_ in historical)
        else:
            reference(item)
    inspected_sources = {'selected_sources': h['selected_sources'], 'originating_modules': formal['originating_modules'],
                         'counts': common['counts'], 'selected_candidate': chosen, 'selected_candidate_id': chosen_id}
    material = load(h['material_dispositions'])
    assert material['task'] == head and material['plan'] == plan and material['binding'] == h['binding']
    if material_check is None:
        assert material['status'] == 'both_prior_source_fidelity_findings_addressed' and material['source_finding'] == release['senior_finding']
        assert not material['board_material_dispositions'] and len(material['dispositions']) == 2
        assert {row['current_candidate']['sha256'] for row in material['dispositions']} == {item['sha256'] for item in h['current_candidates'].values()}
        for row in material['dispositions']:
            assert row['disposition'] == 'addressed'
            for locator in (*row['current_source_spans'], *row['frozen_source_spans']):
                span(locator)
        rb_scope = ref(MANAGER / 'consistency-RB-r2017-recheck-scope-verification.json')
        checked_scope = load(rb_scope)
        assert checked_scope['current_pass'] and not checked_scope['ungranted_collector_or_peer_path_argument_matches']
        assert checked_scope['review']['sha256'] == material['prior_procedural_scope']['current_mapped_review']['sha256']
    else:
        rb_scope = material_check(h, material, formal, details)
    for item in references(material):
        read(item)

    dispositions = h['dispositions']
    named_duties = formal['retained_individual_duties']
    selected_claims = load(h['claim_dispositions'])
    expected_duties = {item['claim_id']: item['obligation']['id'] for item in paper['owned_obligation_resolution']}
    assert {row['claim']: row['id'] for row in named_duties} == expected_duties
    assert set(expected_duties.values()) == set(paper['owned_obligations']) and len(named_duties) == len(expected_duties)
    for row in named_duties:
        assert row['candidate_row'] == selected_claims['claim_index'][row['claim']]
        assert row['retained_argument'] and row['remaining']
    bounded = [f'{row["id"]} ({row["claim"]}) — {row["remaining"]}' for row in named_duties]
    bounded.append('Public formal acceptance remains unverified and source-to-GR recovery remains open. Original family all-page delivery review belongs to TASK-030.')
    if unit == 'TASK-018':
        assert dispositions['unresolved'] == bounded
        canonical = {**dispositions, 'unresolved': [], 'risks': [*dispositions['risks'], *bounded]}
    elif disposition_check is not None:
        canonical, inherited_limits = disposition_check(handoff_ref, h, selected_claims, rb_scope)
        bounded.extend(inherited_limits)
    else:
        assert not dispositions['unresolved']
        canonical = dispositions

    draft = h['current_draft']
    record, manifest, _ = _inspect(ROOT / draft['record']['path'], reviewed=False)
    assert record['owner'] == selected['binding'] and record['state'] == 'pending_review' and record['manifest'] == draft['manifest']
    document, = record['documents']
    declaration, = manifest['documents']
    assert declaration['channel'] == 'research_draft' and declaration['composition'] == draft['composition']
    assert document['id'] == paper['document_id'] and document['page_count'] == draft['page_count']
    assert draft['source'] == h['selected_sources'][paper['native_entrypoint']]['source']
    for leaf in [*references(draft), *document['page_previews']]:
        read(leaf)
    visual_ref = ref(MANAGER / f'{scope.lower()}-senior-manager-rendered-pages-r{fixed}.json')
    visual = load(visual_ref)
    assert visual['task'] == head and visual['plan'] == plan and visual['owner_record'] == draft['record']
    assert visual['inspected_previews'] == document['page_previews'] and not visual['unresolved_visual_findings']

    checkpoints = h['board_checkpoints']
    assert {'before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'} <= set(checkpoints)
    for item in checkpoints.values():
        checkpoint = load(item) if set(item) == {'path', 'sha256'} else item
        assert checkpoint['remaining'] == 0
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running' and set(statuses[details['native_id']]) == {'completed'}
    identity = release.get('native_identity') or load(release['actual_verified_ready'])['observed']
    stopped = last_stop(details['native_id'], identity)
    terminal = load(h['terminal'])
    assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == h['binding']
    assert terminal['new_native_runs'] in (0, []) and not terminal['current_matching']
    live = native_processes()
    identities = set(process_identities(terminal))
    assert not [(pid, start) for pid, start in identities if pid in live and tuple(live[pid]['start']) == start]
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'status': f'exact_current_{scope.title()}_synthesis_reopened', 'task': head, 'plan': plan,
            'handoff': handoff_ref, 'actual_roster': roster, 'native_stop': stopped, 'terminal': h['terminal'],
            'current_draft': draft, 'inspected_sources_and_coverage': inspected_sources, 'material_dispositions': h['material_dispositions'],
            'candidate_ids': candidates, 'review_ids': reviews, 'reopened_previews': document['page_previews'],
            'manager_visual': visual_ref, 'current_mapped_scope_inspection': rb_scope, 'canonical_dispositions': canonical,
            'individual_retained_limitations': bounded}


if __name__ == '__main__':
    fixed = int(sys.argv[1])
    collect(partial(inspect, fixed=fixed), scope=SID, fixed=fixed)
