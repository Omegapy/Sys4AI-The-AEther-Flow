"""Inspect the actual final pilot packet without repeating its scientific reader."""
from operate import *
import argparse
import copy


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--handoff-sha256', required=True)
    parser.add_argument('--terminal-observation', required=True)
    args = parser.parse_args()
    q = ROOT / ('Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PILOT-DELIVERY/round2')
    stage = q / 'stage013'
    resumed = stage / 'resume-20261017'
    research_root = ROOT / 'Research/Problems/observer-rest-projector'
    read = lambda p: json.loads(p.read_bytes())
    relative = lambda p: str(p.relative_to(ROOT))
    reference = lambda p: ref(relative(p))
    s = state()
    assert s['revision'] == 818 and s['status'] == 'open'
    assert s['orchestration']['writer'] == '/root/migration_manager_g5'
    assert s['orchestration']['generation'] == 5 and s['orchestration']['stage'] == 'active'
    assignment = s['orchestration']['assignments']['G5-PILOT-DELIVERY']
    assert assignment['state'] == 'active' and assignment['round'] == 2
    handoff_ref = reference(resumed / 'handoff.json')
    assert handoff_ref['sha256'] == args.handoff_sha256
    h = read(ROOT / handoff_ref['path'])
    assert h['status'] == 'scoped_scientific_pilot_complete_pending_manager_verification'
    assert h['all_six_original_criteria_supported'] is True
    assert h['native_id'] == assignment['native_id'] == '/root/migration_manager_g5/pilot_delivery'
    assert h['assignment_id'] == 'G5-PILOT-DELIVERY' and h['round'] == 2 and h['generation'] == 5
    criteria = s['orchestration']['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
    assert len(criteria) == 6 and [row['criterion'] for row in h['criteria']] == criteria
    assert all(row['status'] in ('supported', 'supported_with_explicit_applicability') for row in h['criteria'])
    contract = read(ROOT / h['contract']['path'])
    assert h['contract']['sha256'] == '49a95ef4359c8eb7e63630661156d739354474fdc5588a448952df136e7f4d3a'
    assert contract['criteria'] == criteria
    terminal_ref = ref(args.terminal_observation)
    terminal = read(ROOT / terminal_ref['path'])
    assert terminal['receipt']['tool'] == 'collaboration.list_agents'
    observed = next(a for a in terminal['receipt']['result']['agents'] if a['agent_name'] == assignment['native_id'])
    assert isinstance(observed['agent_status'], dict) and set(observed['agent_status']) == {'completed'}
    assert terminal['handoff'] == handoff_ref and terminal['handoff_writer_exit_code'] == 0
    assert terminal['handoff_writer_return_attribution'] == 'Actual worker message reporting its observed tool return; manager did not consume the worker session.'
    assert terminal['remaining_owned_helpers'] == [] and terminal['owner_terminal_message']
    binding = read(resumed / 'final-source-and-claim-bindings.json')
    freshness = read(resumed / 'freshness-result.json')
    promotion = read(resumed / 'promote-result.json')
    linked = read(resumed / 'linked.json')
    pointer = read(stage / 'delivery/current.json')
    manifest = read(stage / 'manifest.json')
    accepted = read(ROOT / h['accepted']['path'])
    candidate = read(ROOT / promotion['retained_candidate']['path'])
    expected = copy.deepcopy(candidate)
    expected.update(state='accepted', candidate=promotion['retained_candidate'], layout_review=reference(stage / 'layout-review.json'))
    assert accepted == expected
    assert promotion['result']['status'] == 'accepted' and promotion['new_native_calls'] == 0
    assert linked['delivery'] == promotion['result']
    assert freshness['result']['status'] == 'current' and freshness['native_calls'] == 0
    assert h['accepted'] == binding['accepted'] == linked['delivery']['record'] == freshness['result']['record']
    assert pointer == {'latest_failure': None, 'manifest': reference(stage / 'manifest.json'),
                       'publication': None, 'record': h['accepted'], 'state': 'current'}
    assert binding['status'] == 'current_after_actual_scientific_promotion_and_freshness'
    assert reference(TASKDIR / 'task.json')['sha256'] == reference(resumed / 'admission.json')['sha256']
    research = read(research_root / 'research-manifest.json')
    prior = read(resumed / 'preimages/research-manifest.json')
    assert h['current_research_manifest'] == linked['research_manifest'] == freshness['research_manifest'] == reference(research_root / 'research-manifest.json')
    assert set(k for k in prior if prior[k] != research[k]) == {'documents', 'owner', 'update'}
    assert len(research['documents']) == len(manifest['documents']) == len(h['documents']) == 2
    for before, after, declaration in zip(prior['documents'], research['documents'], manifest['documents']):
        assert {k: v for k, v in before.items() if k not in ('channel', 'delivery')} == {k: v for k, v in after.items() if k not in ('channel', 'delivery')}
        assert after['channel'] == declaration['channel'] and after['delivery']['record'] == h['accepted']
    assert [d['channel'] for d in research['documents']] == ['accepted_result', 'research_draft']
    assert research['owner'] == {**prior['owner'], 'admission': reference(resumed / 'admission.json')}
    assert research['update'] == {'mode': prior['update']['mode'], 'previous': prior['update']['previous'] + [reference(resumed / 'preimages/research-manifest.json')]}
    refs = {}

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

    binding_for_refs = copy.deepcopy(binding)
    historical_refs = []
    for change in binding_for_refs['preservation']['research_changes']:
        before = change.pop('before')
        assert before['sha256'] == change['preserved']['sha256']
        assert change['current'] == ref(before['path'])
        historical_refs.append({'original': before, 'preserved': change['preserved'], 'current': change['current']})
    for obj in (h, binding_for_refs, freshness, promotion, linked, pointer, manifest, accepted, research, contract['sources']):
        collect(obj)
    collect(terminal_ref)
    for document in h['documents']:
        collect(read(ROOT / document['detail']['path']))
    for folder, key in ((stage, 'prior_own_files'), (resumed, 'old_own_files')):
        preserved = read(folder / 'preservation-before.json')
        collect(preserved[key])
        for row in preserved['research_preimages']:
            assert row['original']['sha256'] == row['preserved']['sha256']
            collect(row['preserved'])
        for key2 in ('stage012_current_pointer', 'stage012_accepted'):
            if key2 in preserved:
                collect(preserved[key2])
    total = 0
    for row in refs.values():
        p = ROOT / row['path']
        assert not p.is_symlink() and p.resolve().is_relative_to(ROOT)
        assert reference(p) == row, row
        total += p.stat().st_size
    for name in ('exposition.typ', 'incomplete-note.typ'):
        assert (research_root / name).read_bytes() == (resumed / 'preimages' / name).read_bytes()
    shell = read(resumed / 'shell-terminal-observations.json')
    assert set(shell['terminal_returns']) == {'promotion', 'freshness', 'final-checks'}
    for name, observation in shell['terminal_returns'].items():
        assert observation['returns'] and observation['terminal_return'] == observation['returns'][-1]
        assert observation['terminal_return']['exit_code'] == 0 and 'session_id' not in observation['terminal_return']
    assert shell['terminal_returns']['promotion']['session_id'] == 13498
    assert shell['terminal_returns']['freshness']['session_id'] == 35979
    assert not h['processes']['remaining_owned_helpers_at_capture']
    assert h['processes']['new_native_operations_on_oct17_resume'] == 0
    inspection = {
        'status': 'six_criterion_pilot_inspection_passed_pending_canonical_verification',
        'handoff': handoff_ref, 'actual_terminal_observation': terminal_ref, 'task_revision_at_inspection': 818,
        'criteria': h['criteria'], 'reference_check': {'unique_refs': len(refs), 'bytes': total, 'mismatches': [], 'refs': list(refs.values())},
        'historical_reference_bindings': historical_refs,
        'scope': 'Direct packet, current bindings, accepted edition, native document metadata, protected contract inputs and explicit preserved predecessors. No duplicate full scientific validator, native build, proof or qualification execution.',
        'current_pointer': reference(stage / 'delivery/current.json'), 'research_manifest': h['current_research_manifest'],
        'promotion_seconds': promotion['wrapper_seconds'], 'freshness_seconds': freshness['wrapper_seconds'],
        'source_and_page_inspection': 'Previously complete source/semantic review and actual all-three-page observations remain applicable through exact unchanged source, PDF and PNG bytes. New Research changes are only accepted delivery/channel, current producer admission and preserved predecessor metadata. The note remains an unproved draft.',
        'retained_page_inspection': reference(BASE / 'pilot-stage013-manager-output-check-round2.json'),
        'board_disposition': reference(BASE / 'pilot-oct17-manager-assessment.json'),
        'inspection_correction': 'Read-only check ded1be initially expected review instead of actual layout_review; exact schema delta560a89 corrected this local comparison and cf2aca passed70refs/18913142bytes. No product change or repeated scientific validation.',
        'remaining_scope': 'Only original012/013 pilot criteria are supported here. Full33requirements/34units/nine-paper migration remains active; original014 and later units are not complete.',
    }
    output = BASE / 'pilot-stage013-manager-inspection-oct17.json'
    with output.open('x') as stream:
        json.dump(inspection, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'inspection': reference(output), 'refs': len(refs), 'bytes': total}), flush=True)


if __name__ == '__main__':
    main()
