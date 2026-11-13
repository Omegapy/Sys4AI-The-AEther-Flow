"""Verify both complete sealed Relativistic Recovery candidates."""

import re
import sys

from collect_consistency_candidates import inspect as inspect_pair, run_reference
from collect_dynamics_candidates import collect
from dynamics_solver_admission import contract
from inspect_geometry_delivery_closure import pointed
from prepare_geometry import load
from prepare_relativistic import SID, UNIT
from task_operations import ROOT, read


def inspect(task, fixed):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from records_v2 import span

    stopped = inspect_pair(task, fixed, scope_id=SID, unit=UNIT, delivery_rebind=True)
    for slot, evidence in stopped['solvers'].items():
        details = load(contract(slot, SID))
        common = load(details['common_packet'])
        paper = load(common['paper_packet'])
        candidate = load(evidence['handoff'])
        claims = load(candidate['claim_dispositions'])
        original = read(paper['source']).decode('utf-8')
        labels = re.findall(r'\\label\{([^}]+)\}', original)
        cited = {key for line in re.findall(r'\\(?:textcite|parencite|autocite)\{([^}]+)\}', original) for key in line.split(',')}
        assert claims['original_equation_labels'] == labels and len(labels) == 27
        assert set(claims['original_citations']) == cited and len(cited) == 5
        selected_source = candidate['selected_sources'][paper['native_entrypoint']]['source']
        draft = candidate['current_draft']
        assert selected_source == draft['source']
        views = set(paper['source_view_ids'])
        for claim, item in claims['claim_index'].items():
            row = pointed(item)
            assert row['claim'] == claim
            for location in row.get('original_occurrences', []):
                assert location['source'] == paper['source']
                span(location)
            for loc in row.get('current_native_locators', []):
                assert loc['span']['source'] == selected_source
                span(loc['span'])
        assert set(claims['source_view_group_ids']) == views and len(views) == 22
        assert {row['claim_id'] for row in paper['owned_obligation_resolution']} == {'R02', 'R07', 'R08'}
        release = load(evidence['release'])
        prior_release = load(release['prior_release'])
        packet = load(release['packet'])
        partial = load(packet['prior_partial'])
        assert partial['release'] == release['prior_release'] and prior_release['task'] == partial['task']
        assert partial['terminal'] == packet['prior_terminal']
        final_run_refs = [run_reference(row) for row in load(candidate['terminal'])['native_runs']]
        prior_run_refs = [run_reference(row) for row in load(partial['terminal'])['native_runs']]
        assert all(item in final_run_refs for item in prior_run_refs)
        evidence['prior_font_read_hold'] = packet['prior_partial']
        evidence['retained_proof_run_count'] = len(prior_run_refs)
        evidence['exact_original_equation_labels'] = len(labels)
        evidence['exact_original_citations'] = len(cited)
    return stopped


if __name__ == '__main__':
    fixed = int(sys.argv[1])
    collect(lambda task: inspect(task, fixed), scope=SID, inspection_name=f'relativistic-solver-stop-inspection-r{fixed}.json')
