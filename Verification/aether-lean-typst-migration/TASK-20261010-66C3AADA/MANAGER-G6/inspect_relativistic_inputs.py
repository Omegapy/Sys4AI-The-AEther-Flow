"""Reopen the original Relativistic Recovery packet and current dependency scope."""

import json

from geometry_board import preserve
from inspect_geometry_delivery_closure import pointed
from prepare_geometry import PLAN, deduplicate, load
from task_operations import MANAGER, ROOT, TASK, read, ref, state


UNIT = 'TASK-019'


def inspect(*, persist=False, unit_id=UNIT, slug='relativistic_recovery', view_prefix='R', expected_counts=(51, 3, 3, 44, 51, 22, 3)):
    task = state()
    head, plan_ref = ref(TASK), ref(PLAN)
    plan = load(plan_ref)
    units = {row['task_id']: row for row in plan['tasks']}
    unit = units[unit_id]
    assert unit['status'] in ('planned', 'in_progress')
    if persist:
        assert all(units[item]['status'] == 'completed' for item in unit['dependencies'])
        assert units[f'TASK-{int(unit_id.removeprefix("TASK-")) - 1:03}']['status'] == 'completed'
    readiness = ref(MANAGER / 'later-paper-input-readiness-r1697.json')
    selected = load(readiness)
    row = next(item for item in selected['paper_packets'] if item['original_unit'] == unit_id)
    packet_ref, inventory_ref = row['exact_packet'], selected['accepted_inventory']
    packet, inventory = load(packet_ref), load(inventory_ref)
    assert packet['source'] == row['source'] and packet['native_entrypoint'] == row['exact_proposed_destination']
    assert packet['historical_original_pdf'] == row['retained_original_pdf']
    assert packet['action'] == unit['action'] and packet['plan_dependencies'] == unit['dependencies']
    keys = ('claims', 'home_owner_claims', 'owned_obligations', 'dependency_reuse', 'source_occurrence_claims',
            'source_view_ids', 'proposed_exclusive_writes')
    counts = {key: len(packet[key]) for key in keys}
    assert tuple(counts.values()) == expected_counts
    claims = {claim: pointed(binding) for claim, binding in packet['claim_leaf_bindings'].items()}
    assert set(claims) == set(packet['claims']) == set(packet['source_occurrence_claims'])
    assert all(claim == item['claim_id'] for claim, item in claims.items())
    duties = {item['claim_id']: item for item in packet['owned_obligation_resolution']}
    assert set(duties) <= set(packet['home_owner_claims'])
    assert {entry['obligation']['id'] for entry in duties.values()} == set(packet['owned_obligations'])
    for claim in set(packet['home_owner_claims']) - set(duties):
        assert claims[claim]['obligation'] is None
        assert claims[claim]['disposition'] == 'interpretive_or_methodological'
    if unit_id == UNIT:
        assert set(duties) == {'R02', 'R07', 'R08'}
    for claim, duty in duties.items():
        assert claims[claim] == pointed(duty['row']) and claims[claim]['obligation'] == duty['obligation']
        assert duty['obligation']['missing'].strip()
    gates = packet['consumer_correspondence_gates']
    assert gates in ([], ['G05T'])
    geometry_formal, gate_refs = None, []
    if gates:
        geometry = ref(MANAGER / 'geometry-final-manager-verification-r1896.json')
        geometry_formal = load(geometry)['formal_dispositions']
        g05t = load(geometry_formal)['individually_unresolved_G05T']
        assert g05t['public_acceptance'] == 'unverified' and len(g05t['named_declarations']) == 7
        assert any(row['claim_id'] == 'G05T' and row['responsible_unit'] == 'TASK-016' for row in packet['dependency_reuse'])
        gate_refs = [geometry, geometry_formal,
                     *[g05t[key] for key in ('target', 'candidate', 'scientific_review', 'nonvacuity_review', 'actual_public_timeout')]]
    destinations = packet['proposed_exclusive_writes']
    assert len(set(destinations)) == counts['proposed_exclusive_writes'] and packet['native_entrypoint'] in destinations
    assert all(not (ROOT / path).exists() and not (ROOT / path).is_symlink() for path in destinations)
    source = (ROOT / packet['source']['path']).parent
    if not (source / 'shared/preamble.tex').is_file():
        source = ROOT / 'aether-flow-ontology/aether_flow_manuscript-sets/TeX'
    coverage, = [leaf for leaf in inventory['coverage'] if leaf['path'].endswith(f'/sections-{slug}.json')]
    line_coverage, = [leaf for leaf in inventory['A_line_coverage_sources'] if leaf['path'].endswith(f'/coverage-{view_prefix}.json')]
    exact_line_coverage = load(line_coverage)
    assert exact_line_coverage['document_id'] == packet['document_id'] and exact_line_coverage['source'] == packet['source']
    refs = deduplicate([
        readiness, packet_ref, inventory_ref, packet['source'], packet['historical_original_pdf'],
        ref(packet['canonical_pdf']), *[value for value in packet['accepted_predecessor'].values() if isinstance(value, dict)],
        ref(source / 'shared/preamble.tex'), ref(source / 'shared/references.bib'),
        *inventory['source_requirements'], *inventory['crosswalk'], inventory['shared_homes'], coverage, line_coverage,
        *[binding['leaf'] for binding in packet['claim_leaf_bindings'].values()], *gate_refs,
    ])
    for item in refs:
        read(item)
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    facts = {'task': head, 'plan': plan_ref, 'unit': unit_id, 'packet': packet_ref, 'inventory': inventory_ref, 'counts': counts,
             'exact_source_evidence': refs, 'proposed_exclusive_writes': destinations, 'native_entrypoint': packet['native_entrypoint'],
             'scientific_boundaries': duties, 'retained_G05T_disposition': geometry_formal,
             'line_coverage': line_coverage, 'original_source_lines': exact_line_coverage['source_line_count']}
    label = 'relativistic' if unit_id == UNIT else slug.replace('_', '-')
    return preserve(f'{label}-frozen-input-inspection-r{task["revision"]}.json', facts) if persist else facts


if __name__ == '__main__':
    import sys

    result = inspect(persist=sys.argv[1:] == ['--preserve'])
    if 'exact_source_evidence' in result:
        result = {k: result[k] for k in ('task', 'plan', 'unit', 'packet', 'counts', 'retained_G05T_disposition')}
    print(json.dumps(result), flush=True)
