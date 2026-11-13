"""Verify the stopped Relativistic Recovery synthesis and its precise proof boundaries."""

from functools import partial
import sys

from collect_consistency_synthesis import inspect
from collect_dynamics_synthesis import collect
from prepare_geometry import load
from prepare_relativistic import SID, UNIT
from task_operations import MANAGER, read, ref


def check_material(handoff, material, formal, details):
    from source_records import reference

    assert not material['board_material_dispositions']
    reviews = handoff['passing_reviews']
    assert {row['review_id'] for row in material['review_objections']} == set(reviews)
    for row in material['review_objections']:
        assert row['review'] == reviews[row['review_id']] and row['disposition']
        assert load(row['review'])['outcome'] == 'passed'
    scope = ref(MANAGER / 'relativistic-review-inherited-context-stop-r2058.json')
    for review in reviews.values():
        release = load(load(review)['release'])
        if 'actual_verified_ready' in release:
            verified = load(release['actual_verified_ready'])['observed']
            assert verified['isolated_context']['recipient_attestation']['fork'] == 'none'
    export = formal['export_dispositions']
    assert set(export) == set(formal['originating_modules'])
    for item in export.values():
        assert item['disposition'] and item['evidence']
        for receipt in item['evidence']:
            reference(receipt)
    common = load(details['common_packet'])
    assert common['counts']['claims'] == 51 and common['counts']['owned_obligations'] == 3
    senior_scope = ref(MANAGER / 'relativistic-senior-session-read-scope-disposition-r2101.json')
    observed = load(senior_scope)
    read(observed['initial_procedural_read'])
    assert observed['assignment'] == details['assignment_id']
    disposition = {'original_review_context': scope, 'senior_procedural_scope': senior_scope}
    release = load(handoff['release'])
    if 'packet' in release:
        final = load(release['packet'])
        assert handoff['selected_candidate_ref'] == final['selection']
        assert handoff['current_candidates'] == final['current_candidates']
        assert handoff['passing_reviews'] == final['passing_reviews']
        proof = load(final['proof_outcome'])
        disposition['selected_local_recovery'] = final['proof_outcome']
        if proof['selected']:
            row = export['AEtherFlow.GRBenchmark.LocalMeasurements']
            assert proof['structural'] in row['evidence'] and proof['type_comparison'] in row['evidence']
            assert load(proof['type_comparison'])['all_source_declared_types_equal'] is True
    return disposition


if __name__ == '__main__':
    fixed = int(sys.argv[1])
    collect(partial(inspect, fixed=fixed, scope=SID, unit=UNIT, material_check=check_material), scope=SID, fixed=fixed)
