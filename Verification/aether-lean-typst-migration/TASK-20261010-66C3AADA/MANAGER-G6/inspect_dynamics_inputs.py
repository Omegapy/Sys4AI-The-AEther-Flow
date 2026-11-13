"""Reopen the existing frozen Dynamics input before admitting its original unit."""

import json

from geometry_board import preserve
from inspect_geometry_delivery_closure import pointed
from prepare_geometry import PLAN, deduplicate, load
from task_operations import MANAGER, ROOT, TASK, read, ref, state


UNIT = 'TASK-017'


def inspect():
    task = state()
    current, plan_ref = ref(TASK), ref(PLAN)
    plan = load(plan_ref)
    unit = next(u for u in plan['tasks'] if u['task_id'] == UNIT)
    assert unit['status'] in ('planned', 'in_progress') and unit['dependencies'] == ['TASK-015', 'TASK-016']
    readiness = ref(MANAGER / 'later-paper-input-readiness-r1697.json')
    selected = load(readiness)
    entry = next(r for r in selected['paper_packets'] if r['original_unit'] == UNIT)
    packet_ref = entry['exact_packet']
    packet = load(packet_ref)
    inventory_ref = selected['accepted_inventory']
    inventory = load(inventory_ref)
    assert (packet['source'], packet['historical_original_pdf'], packet['native_entrypoint']) == (
        entry['source'], entry['retained_original_pdf'], entry['exact_proposed_destination'])
    assert packet['action'] == unit['action'] and packet['plan_dependencies'] == unit['dependencies']
    assert set(packet['claims']) == set(packet['claim_leaf_bindings']) == set(packet['source_occurrence_claims']) | set(packet['home_owner_claims'])
    claims = {claim: pointed(binding) for claim, binding in packet['claim_leaf_bindings'].items()}
    assert all(claim == row['claim_id'] for claim, row in claims.items())
    owned = {r['claim_id']: r for r in packet['owned_obligation_resolution']}
    assert set(owned) == set(packet['home_owner_claims'])
    for claim, duty in owned.items():
        assert claims[claim] == pointed(duty['row']) and claims[claim]['obligation'] == duty['obligation']
        assert duty['obligation']['missing'].strip()
    assert {r['obligation']['id'] for r in owned.values()} == set(packet['owned_obligations'])
    counts = {name: len(packet[name]) for name in ('claims', 'home_owner_claims', 'owned_obligations', 'dependency_reuse',
                                                     'source_occurrence_claims', 'source_view_ids', 'proposed_exclusive_writes')}
    assert list(counts.values()) == [41, 22, 22, 18, 40, 28, 14]
    matter = claims['D02']
    assert matter['disposition'] == 'requires_specification' and matter['obligation']['id'] == 'OB-D02'
    assert matter['obligation']['status'] == 'open' and matter['source_to_GR_recovery'] is False
    assert not packet['consumer_correspondence_gates']
    proposed = packet['proposed_exclusive_writes']
    assert len(set(proposed)) == len(proposed) and packet['native_entrypoint'] in proposed
    assert all(not (ROOT / path).exists() and not (ROOT / path).is_symlink() for path in proposed)
    assert {r['responsible_unit'] for r in packet['dependency_reuse']} == {'TASK-015', 'TASK-016', 'TASK-022'}
    original = (ROOT / packet['source']['path']).parent
    references = deduplicate([
        readiness, inventory_ref, packet_ref, packet['source'], packet['historical_original_pdf'],
        ref(packet['canonical_pdf']), *[v for v in packet['accepted_predecessor'].values() if isinstance(v, dict)],
        ref(original / 'shared/preamble.tex'), ref(original / 'shared/references.bib'),
        *inventory['source_requirements'], *inventory['crosswalk'], inventory['shared_homes'],
        *[r for r in inventory['coverage'] if r['path'].endswith('/sections-dynamics.json')],
        *[r for r in inventory['A_line_coverage_sources'] if r['path'].endswith('/coverage-D.json')],
        *[row['leaf'] for row in packet['claim_leaf_bindings'].values()],
    ])
    for reference in references:
        read(reference)
    assert ref(TASK) == current and ref(PLAN) == plan_ref
    return preserve(f'dynamics-frozen-input-inspection-r{task["revision"]}.json', {
        'status': 'exact_frozen_Dynamics_inputs_reopened', 'task': current, 'plan': plan_ref,
        'packet': packet_ref, 'inventory': inventory_ref, 'counts': counts, 'exact_source_evidence': references,
        'matter_interface': {'claim': packet['claim_leaf_bindings']['D02'], 'obligation': matter['obligation']},
        'proposed_exclusive_writes': proposed, 'native_entrypoint': packet['native_entrypoint'],
        'scope': 'Readiness inspection of frozen material. Task and Plan admission still follow actual verified Foundations and Geometry results.',
    })


if __name__ == '__main__':
    print(json.dumps(inspect()), flush=True)
