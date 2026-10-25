"""Inspect the completed pilot handoff without repeating scientific validation."""
from operate import *
import argparse
import copy


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--handoff-sha256', required=True)
    parser.add_argument('--terminal-observation', required=True)
    args = parser.parse_args()
    q = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PILOT-DELIVERY/round3')
    stage = q / 'stage013'
    research_root = ROOT / 'Research/Problems/observer-rest-projector'
    read = lambda p: json.loads(p.read_bytes())
    reference = lambda p: ref(str(p.relative_to(ROOT)))
    s = state()
    assert s['revision'] == 985 and s['status'] == 'open'
    assert s['orchestration']['writer'] == '/root/migration_manager_g5'
    assert s['orchestration']['generation'] == 5 and s['orchestration']['stage'] == 'active'
    assignment = s['orchestration']['assignments']['G5-PILOT-DELIVERY']
    assert assignment['state'] == 'active' and assignment['round'] == 3
    handoff_ref = reference(stage / 'handoff.json')
    assert handoff_ref['sha256'] == args.handoff_sha256
    h = read(ROOT / handoff_ref['path'])
    assert h['status'] == 'current_pilot_delivery_complete_for_manager_verification'
    assert h['all_six_criteria_supported'] is True
    assert h['native_id'] == assignment['native_id'] == '/root/migration_manager_g5/pilot_delivery'
    assert h['assignment_id'] == 'G5-PILOT-DELIVERY' and h['round'] == 3 and h['generation'] == 5
    criteria = s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
    assert len(criteria) == 6 and [row['criterion'] for row in h['criteria']] == criteria
    assert all(row['status'] == 'supported_for_manager_verification' for row in h['criteria'])
    contract = read(ROOT / h['contract']['path'])
    assert h['contract']['sha256'] == 'b4829e8ef3e70e556427bc074890fcbcd52ed1d3aee5040b02f4c8082ecef1bf'
    assert contract['criteria'] == criteria
    terminal_ref = ref(args.terminal_observation)
    terminal = read(ROOT / terminal_ref['path'])
    assert terminal['receipt']['tool'] == 'collaboration.list_agents'
    observed = next(a for a in terminal['receipt']['result']['agents'] if a['agent_name'] == assignment['native_id'])
    assert isinstance(observed['agent_status'], dict) and set(observed['agent_status']) == {'completed'}
    assert terminal['handoff'] == handoff_ref and terminal['handoff_writer_exit_code'] == 0
    assert terminal['handoff_writer_return_attribution'] == 'Actual worker message reporting its observed tool return; manager did not consume the worker session.'
    assert terminal['remaining_owned_helpers'] == [] and terminal['owner_terminal_message']
    binding = read(stage / 'final-source-and-claim-bindings.json')
    freshness = read(stage / 'freshness-result.json')
    promotion = read(stage / 'promote-result.json')
    linked = read(stage / 'linked.json')
    build = read(stage / 'build-result.json')
    pointer = read(stage / 'delivery/current.json')
    manifest = read(stage / 'manifest.json')
    accepted_ref = promotion['result']['record']
    accepted = read(ROOT / accepted_ref['path'])
    candidate = read(ROOT / build['result']['record']['path'])
    expected = copy.deepcopy(candidate)
    expected.update(state='accepted', candidate=build['result']['record'],
                    layout_review=reference(stage / 'layout-review.json'))
    assert accepted == expected
    assert promotion['result']['status'] == 'accepted' and promotion['native_calls'] == 0
    assert linked['delivery'] == promotion['result'] == h['accepted_delivery']
    assert freshness['result']['status'] == 'current' and freshness['native_calls'] == 0
    assert freshness['result']['checkpoint'] == 'final_delivery'
    assert accepted_ref == binding['accepted'] == freshness['result']['record']
    assert pointer == {'latest_failure': None, 'manifest': reference(stage / 'manifest.json'),
                       'publication': None, 'record': accepted_ref, 'state': 'current'}
    assert binding['status'] == 'current_after_genuine_scientific_promotion_and_public_freshness'
    assert reference(TASKDIR / 'task.json')['sha256'] == reference(stage / 'admission.json')['sha256']
    assert h['documents'] == binding['documents']
    assert h['native_operation_counts'] == binding['native_operation_counts'] == {'new': 3, 'reused': 3}
    research = read(research_root / 'research-manifest.json')
    prior = read(stage / 'preimages/research-manifest.json')
    assert h['current_research_manifest'] == linked['research_manifest'] == freshness['research_manifest'] == reference(research_root / 'research-manifest.json')
    assert set(k for k in prior if prior[k] != research[k]) == {'documents', 'owner', 'update'}
    assert len(research['documents']) == len(manifest['documents']) == len(h['documents']) == 2
    for before, after, declaration in zip(prior['documents'], research['documents'], manifest['documents']):
        assert {k: v for k, v in before.items() if k not in ('channel', 'delivery')} == {
            k: v for k, v in after.items() if k not in ('channel', 'delivery')}
        assert after['channel'] == declaration['channel'] and after['delivery']['record'] == accepted_ref
    assert [d['channel'] for d in research['documents']] == ['accepted_result', 'research_draft']
    assert research['owner'] == {**prior['owner'], 'admission': reference(stage / 'admission.json')}
    assert research['update'] == {'mode': prior['update']['mode'],
                                 'previous': prior['update']['previous'] + [reference(stage / 'preimages/research-manifest.json')]}
    assert manifest['documents'][1] == read(q / 'manifest-stage012.json')['documents'][1]
    refs = {}
    historical = {}

    def collect(value):
        if isinstance(value, dict):
            if set(value) == {'path', 'sha256'} and all(isinstance(v, str) for v in value.values()):
                refs[(value['path'], value['sha256'])] = value
            else:
                for item in value.values():
                    collect(item)
        elif isinstance(value, list):
            for item in value:
                collect(item)

    def remove_exact_historical_original(rows):
        for change in rows:
            before = change.pop('original')
            assert before['sha256'] == change['preserved']['sha256']
            assert change['current'] == ref(before['path'])
            historical[(before['path'], before['sha256'])] = {
                'original': before, 'preserved': change['preserved'], 'current': change['current']}

    handoff_for_refs = copy.deepcopy(h)
    binding_for_refs = copy.deepcopy(binding)
    remove_exact_historical_original(handoff_for_refs['scientific_stage_research_changes'])
    remove_exact_historical_original(handoff_for_refs['preservation']['scientific_stage_research_changes'])
    remove_exact_historical_original(binding_for_refs['preservation']['scientific_stage_research_changes'])
    for obj in (handoff_for_refs, binding_for_refs, freshness, promotion, linked, pointer,
                manifest, accepted, research, contract['sources'], terminal_ref):
        collect(obj)
    collect(reference(BASE / 'pilot-stage013-manager-page-observations-round3.json'))
    for document in h['documents']:
        detail = read(ROOT / document['detail']['path'])
        collect(detail)
        for operation in ('compile_run', 'query_run', 'pdf_run'):
            run = read(ROOT / detail[operation]['path'])
            assert run['status'] == 'passed' and run['exit_code'] == 0
            assert run['terminal_reaped'] and run['descendants_terminal']
            assert not run['descendant_inventory_unknown'] and not run['remaining_processes']
            assert not run['errors'] and not run['stderr']
            collect(run)
    preserved = read(stage / 'preservation-before.json')
    assert len(preserved['old_own_files']) == 285 and len(preserved['research_preimages']) == 10
    collect(preserved['old_own_files'])
    for row in preserved['research_preimages']:
        assert row['original']['sha256'] == row['preserved']['sha256']
        collect(row['preserved'])
    collect(preserved['stage012_current_pointer'])
    collect(preserved['stage012_accepted'])
    total = 0
    for row in refs.values():
        p = ROOT / row['path']
        assert not p.is_symlink() and p.resolve().is_relative_to(ROOT)
        assert reference(p) == row, row
        total += p.stat().st_size
    for name in ('exposition.typ', 'incomplete-note.typ'):
        assert (research_root / name).read_bytes() == (stage / 'preimages' / name).read_bytes()
    shell = read(stage / 'shell-terminal-observations.json')
    assert set(shell['operations']) == {'build', 'promotion', 'link', 'freshness', 'final_checks'}
    for name, observation in shell['operations'].items():
        assert observation['returns'] and observation['terminal'] == observation['returns'][-1]
        assert observation['terminal']['exit_code'] == 0 and 'session_id' not in observation['terminal']
    assert shell['operations']['build']['session_id'] == 68644
    assert shell['operations']['promotion']['session_id'] == 5887
    processes = read(ROOT / h['processes']['path'])
    assert processes['producer_processes_absent'] is True
    assert h['timing']['scientific_promotion_wrapper_seconds'] == promotion['wrapper_seconds']
    assert h['timing']['final_freshness_wrapper_seconds'] == freshness['wrapper_seconds']
    inspection = {
        'status': 'six_criterion_pilot_inspection_passed_pending_canonical_verification',
        'handoff': handoff_ref, 'actual_terminal_observation': terminal_ref,
        'task_revision_at_inspection': 985, 'criteria': h['criteria'],
        'reference_check': {'unique_refs': len(refs), 'bytes': total, 'mismatches': [], 'refs': list(refs.values())},
        'historical_reference_bindings': list(historical.values()),
        'scope': 'Exact packet, accepted edition, linkage, source/label/process evidence and preserved predecessors. No repeated full scientific validator, native build, proof or qualification execution.',
        'current_pointer': reference(stage / 'delivery/current.json'),
        'research_manifest': h['current_research_manifest'],
        'timing': h['timing'],
        'source_and_page_inspection': reference(BASE / 'pilot-stage013-manager-page-observations-round3.json'),
        'remaining_scope': 'Original012/013 pilot criteria only. All 33 requirements, 34 units and nine papers remain the full scope. Original014 and later units are not completed by this result.',
    }
    output = BASE / 'pilot-stage013-manager-inspection-round3.json'
    with output.open('x') as stream:
        json.dump(inspection, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'inspection': reference(output), 'refs': len(refs), 'bytes': total}), flush=True)


if __name__ == '__main__':
    main()
