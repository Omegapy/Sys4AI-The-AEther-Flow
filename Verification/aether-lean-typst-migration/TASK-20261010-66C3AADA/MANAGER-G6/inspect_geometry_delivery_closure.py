"""Reopen the exact current Geometry manuscript and claim coverage before Task closure."""

from functools import cache
import json

from geometry_board import preserve
from geometry_integration_release import IMPL
from prepare_geometry import PLAN, SID, UNIT, load
from task_operations import MANAGER, TASK, artifact, read, ref, state


SYNTHESIS = 'G6-GEOMETRY-SEN-R1-SYNTHESIS'
SOURCE = 'G6-GEOMETRY-IMPL-R1-SOURCES'


@cache
def exact_json(path, digest):
    return load({'path': path, 'sha256': digest})


def pointed(binding):
    value = exact_json(binding['leaf']['path'], binding['leaf']['sha256'])
    for name in binding['json_pointer'].split('/')[1:]:
        name = name.replace('~1', '/').replace('~0', '~')
        value = value[int(name)] if isinstance(value, list) else value[name]
    return value


def inspect():
    task = state()
    head, plan_ref = ref(TASK), ref(PLAN)
    o = task['orchestration']
    subtask = o['subtasks'][SID]
    assert task['status'] == 'open' and o['stage'] == 'active' and subtask['round'] == 1
    assert o['assignments'][IMPL]['acceptance_id'] == 'G6-ACCEPTANCE-GEOMETRY-R1'
    plan = load(plan_ref)
    unit = next(u for u in plan['tasks'] if u['task_id'] == UNIT)
    assert unit['status'] == 'in_progress' and unit['acceptance_criteria'] == subtask['baseline']['criteria']

    source_ref, synthesis_ref = artifact(task, SOURCE), artifact(task, SYNTHESIS)
    source, synthesis = load(source_ref), load(synthesis_ref)
    assert source['synthesis'] == synthesis_ref and source['claim_dispositions'] == synthesis['claim_dispositions']
    assert source['formal_selection'] == synthesis['formal_selection_and_target_needs']
    assert source['baseline'] == synthesis['baseline']
    assert {path: item['sha256'] for path, item in source['installed_sources'].items()} == {
        path: item['source']['sha256'] for path, item in synthesis['selected_sources'].items()}
    for path, item in source['installed_sources'].items():
        assert ref(path) == item
    for item in source['protected_files_reopened']:
        read(item)
    previous = ref(MANAGER / 'geometry-implementation-source-manager-inspection-r1885.json')
    previous_source = load(previous)
    assert previous_source['installed_sources'] == source['installed_sources']
    assert previous_source['current_draft'] == source['current_draft']

    disposition = load(source['claim_dispositions'])
    packet = load(disposition['paper_packet'])
    read(packet['source'])
    read(packet['historical_original_pdf'])
    assert set(disposition['source_occurrence_claims']) == set(packet['source_occurrence_claims'])
    assert disposition['reuse_edges'] == packet['dependency_reuse']
    counts = disposition['counts']
    assert tuple(counts[k] for k in ('claims', 'owners', 'reuse', 'source_occurrence_claims', 'view_groups')) == (70, 43, 25, 67, 34)
    rows = [row for shard in disposition['claim_shards'] for row in load(shard)['rows']]
    claims = {r['claim_id']: r for r in rows}
    assert len(rows) == len(claims) == len(packet['claims']) and set(claims) == set(packet['claims'])
    owned = {r['claim_id']: r for r in rows if r['owner_unit'] == UNIT}
    assert set(owned) == set(packet['home_owner_claims'])
    assert {r['geometry_owner_duty'] for r in owned.values()} == set(packet['owned_obligations'])
    for claim, row in claims.items():
        assert row['frozen_claim'] == packet['claim_leaf_bindings'][claim]
        frozen = pointed(row['frozen_claim'])
        assert (frozen['claim_id'], frozen['disposition']) == (claim, row['frozen_disposition'])
        assert pointed(row['retained_A_row'])['claim_id'] == pointed(row['retained_B_row'])['claim_id'] == claim
        if claim in owned:
            pending = row['individually_remaining_duty']
            assert pending['id'] == row['geometry_owner_duty']
            assert pending['specific_remaining_work'].strip() and row['retained_argument'].strip()
            read(pending['frozen_target_and_requirement']['leaf'])
    read(disposition['source_views'])
    read(disposition['forward_source_coverage'])
    for reference in disposition['retained_correspondence'].values():
        read(reference)

    formal = load(source['formal_selection'])
    assert formal['formal_module_count'] == len(formal['modules']) == 14
    target_needs = {}
    definition_needs = {}
    for module in formal['modules']:
        source_loc = source['installed_sources'][module['destination']]
        assert source_loc['sha256'] == module['candidate_source']['sha256']
        compile_record = load(module['originating_compile'])
        replay_record = load(module['originating_replay'])
        assert compile_record['request']['module'] == replay_record['request']['module'] == module['module']
        assert compile_record['sources'] == replay_record['sources'] == [module['candidate_source']]
        assert replay_record['compile'] == module['originating_compile']
        for execution in (compile_record, replay_record):
            observation = load(execution['observation'])
            assert observation['status'] == 'passed' and observation['terminal_reaped'] and observation['descendants_terminal']
            assert not observation['remaining_processes']
        for name, need in module['public_theorem_target_needs'].items():
            loc = need['candidate_statement_locator']
            assert loc['source'] == module['candidate_source']
            qualified_name = f'{module["module"]}.{name}'
            related = [row for row in owned.values() if any(
                candidate['module'] == module['module'] and name in candidate['declarations']
                for candidate in row['candidate_proof_or_definition'])]
            if not related:
                related = [owned[claim] for claim in module['scope_claims']]
            value = {'canonical_source': source_loc, 'retained_statement': loc, 'target_semantics': need['semantics_to_elaborate_independently'],
                     'originating_compile': module['originating_compile'], 'originating_replay': module['originating_replay'],
                     'specific_correspondence': [{'claim': r['claim_id'], 'duty': r['individually_remaining_duty'],
                                                  'retained_argument': r['retained_argument']} for r in related]}
            if need['kind'] == 'theorem':
                target_needs[qualified_name] = value
            else:
                assert need['kind'] == 'def'
                definition_needs[qualified_name] = value
    assert len(target_needs) == formal['new_candidate_theorem_count'] == 36
    assert list(definition_needs) == ['AEtherFlow.GRBenchmark.Curvature.ordered']

    manuscript = source['current_draft']
    correspondence = load(source['source_correspondence'])
    native = load(manuscript['record'])
    assert manuscript['source'] == correspondence['canonical_source'] == source['installed_sources'][packet['native_entrypoint']]
    assert correspondence['accepted_claim_dispositions'] == source['claim_dispositions']
    assert correspondence['retained_original_equation_labels'] == 36 and len(correspondence['citation_keys']) == 4
    assert correspondence['all_native_label_spans_revalidated'] == manuscript['label_count'] == 77
    assert native['state'] == manuscript['state'] == 'pending_review' and len(native['documents']) == 1
    assert native['owner'] == source['binding']
    for key in ('source', 'record', 'pdf', 'manifest', 'composition', 'all_page_observation', 'dependency_observation'):
        read(manuscript[key])
    senior_native = load(synthesis['current_draft']['record'])
    previews = native['documents'][0]['page_previews']
    assert len(previews) == manuscript['page_count'] == 8
    for actual, approved in zip(previews, senior_native['documents'][0]['page_previews'], strict=True):
        assert read(actual) == read(approved)
    assert manuscript['pdf']['sha256'] == synthesis['current_draft']['pdf']['sha256']
    assert source['scope']['native_draft_review'] == 'TASK-030' and source['scope']['canonical_pdf_cutover'] == 'TASK-031'
    for pair in synthesis['passing_reviews'].values():
        read(pair)
    read(synthesis['material_dispositions'])
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    return preserve(f'geometry-exact-delivery-closure-inspection-r{task["revision"]}.json', {
        'status': 'exact_integrated_geometry_sources_correspondence_and_qualified_draft_reopened',
        'task': head, 'plan': plan_ref, 'baseline': subtask['digest'], 'criteria': unit['acceptance_criteria'],
        'source': source_ref, 'synthesis': synthesis_ref, 'prior_manager_source_observation': previous,
        'installed_sources': source['installed_sources'], 'claim_dispositions': source['claim_dispositions'],
        'counts': counts, 'draft': manuscript, 'correspondence': source['source_correspondence'],
        'named_candidate_theorems': target_needs, 'candidate_definition': definition_needs,
        'actual_native_draft_status': 'qualified_research_draft', 'family_review_unit': 'TASK-030',
        'canonical_cutover_unit': 'TASK-031'})


if __name__ == '__main__':
    print(json.dumps(inspect()), flush=True)
