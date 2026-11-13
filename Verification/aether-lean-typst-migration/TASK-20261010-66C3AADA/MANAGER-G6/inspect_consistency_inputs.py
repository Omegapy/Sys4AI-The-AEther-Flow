"""Reopen the exact original Consistency packet before its managed admission."""

import json

from geometry_board import preserve
from inspect_geometry_delivery_closure import pointed
from prepare_geometry import PLAN, deduplicate, load
from task_operations import MANAGER, ROOT, TASK, read, ref, state


UNIT = 'TASK-018'


def inspect():
    task = state()
    head, plan_ref = ref(TASK), ref(PLAN)
    plan = load(plan_ref)
    unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    assert unit['status'] in ('planned', 'in_progress')
    assert unit['dependencies'] == ['TASK-016', 'TASK-017']
    readiness = ref(MANAGER / 'later-paper-input-readiness-r1697.json')
    selection = load(readiness)
    selected = next(row for row in selection['paper_packets'] if row['original_unit'] == UNIT)
    packet_ref, inventory_ref = selected['exact_packet'], selection['accepted_inventory']
    packet, inventory = load(packet_ref), load(inventory_ref)
    assert packet['source'] == selected['source'] and packet['native_entrypoint'] == selected['exact_proposed_destination']
    assert packet['historical_original_pdf'] == selected['retained_original_pdf']
    assert packet['action'] == unit['action'] and packet['plan_dependencies'] == unit['dependencies']
    counts = {name: len(packet[name]) for name in ('claims', 'home_owner_claims', 'owned_obligations', 'dependency_reuse',
                                                  'source_occurrence_claims', 'source_view_ids', 'proposed_exclusive_writes')}
    assert list(counts.values()) == [34, 17, 17, 17, 34, 19, 9]
    claims = {claim: pointed(binding) for claim, binding in packet['claim_leaf_bindings'].items()}
    assert set(claims) == set(packet['claims']) == set(packet['source_occurrence_claims'])
    assert all(claim == row['claim_id'] for claim, row in claims.items())
    duties = {row['claim_id']: row for row in packet['owned_obligation_resolution']}
    assert set(duties) == set(packet['home_owner_claims'])
    assert {row['obligation']['id'] for row in duties.values()} == set(packet['owned_obligations'])
    for claim, duty in duties.items():
        assert claims[claim] == pointed(duty['row']) and claims[claim]['obligation'] == duty['obligation']
        assert duty['obligation']['missing'].strip()
    assert not packet['consumer_correspondence_gates']
    assert {row['responsible_unit'] for row in packet['dependency_reuse']} == {'TASK-015', 'TASK-016', 'TASK-017', 'TASK-022'}
    assert len({row['claim_id'] for row in packet['dependency_reuse']}) == 17
    destinations = packet['proposed_exclusive_writes']
    assert len(set(destinations)) == 9 and packet['native_entrypoint'] in destinations
    assert all(not (ROOT / path).exists() and not (ROOT / path).is_symlink() for path in destinations)
    original = (ROOT / packet['source']['path']).parent
    coverage, = [leaf for leaf in inventory['coverage'] if leaf['path'].endswith('/sections-consistency.json')]
    line_coverage, = [leaf for leaf in inventory['A_line_coverage_sources'] if leaf['path'].endswith('/coverage-C.json')]
    sources = deduplicate([
        readiness, packet_ref, inventory_ref, packet['source'], packet['historical_original_pdf'],
        ref(packet['canonical_pdf']), *[value for value in packet['accepted_predecessor'].values() if isinstance(value, dict)],
        ref(original / 'shared/preamble.tex'), ref(original / 'shared/references.bib'),
        *inventory['source_requirements'], *inventory['crosswalk'], inventory['shared_homes'], coverage, line_coverage,
        *[row['leaf'] for row in packet['claim_leaf_bindings'].values()],
    ])
    for leaf in sources:
        read(leaf)
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    return preserve(f'consistency-frozen-input-inspection-r{task["revision"]}.json', {
        'status': 'exact_frozen_Consistency_inputs_reopened', 'task': head, 'plan': plan_ref,
        'packet': packet_ref, 'inventory': inventory_ref, 'counts': counts, 'exact_source_evidence': sources,
        'proposed_exclusive_writes': destinations, 'native_entrypoint': packet['native_entrypoint'],
        'scientific_boundaries': {claim: duties[claim] for claim in ('C02', 'C06', 'C09', 'C12', 'C16', 'C17', 'C18')},
        'scope': 'Frozen source readiness only. Verified Dynamics and Geometry results and the installed managed Plan govern admission.',
    })


if __name__ == '__main__':
    print(json.dumps(inspect()), flush=True)
