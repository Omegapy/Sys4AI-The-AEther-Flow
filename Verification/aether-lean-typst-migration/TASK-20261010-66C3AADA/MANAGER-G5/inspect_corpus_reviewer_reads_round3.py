"""Inspect actual read acknowledgements and current identity; no semantic rerun."""
from team import *

s = state()
assert s['revision'] == 1180
packet = json.loads((BASE / 'inputs-G5-CORPUS-round3.json').read_bytes())

def refs(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
            yield {'path': value['path'], 'sha256': value['sha256']}
        for item in value.values():
            yield from refs(item)
    elif isinstance(value, list):
        for item in value:
            yield from refs(item)

for slot, expected_ack, writer in [
    ('RA', '683dd31f39a75317f4cc14c7d3aa6aa6d6662864bae4de327fbc67bcecd15856', 'cfa645'),
    ('RB', '8af2493d12ddb85394489a6951c338084bf6c39db4703b18cc2fc29c1b24d026', '216f54'),
]:
    aid = 'G5-CORPUS-' + slot
    assignment = s['orchestration']['assignments'][aid]
    contract_path = BASE / ('contract-' + aid + '-round3.json')
    contract = json.loads(contract_path.read_bytes())
    ack_path = TASKDIR / 'artifacts/orchestration/work' / aid / 'round3/read-acknowledgement.json'
    ack_ref = ref(ack_path)
    assert ack_ref['sha256'] == expected_ack
    ack = json.loads(ack_path.read_bytes())
    assert ack['native_id'] == assignment['native_id']
    assert ack['round'] == 3 and ack['baseline'] == contract['baseline']
    assert {k: ack['contract'][k] for k in ('path', 'sha256')} == ref(contract_path)
    assert assignment['state'] == 'active' and assignment['round'] == 3
    if slot == 'RA':
        assert ack['role']['name'] == contract['role']['name']
        for kind in ('agents', 'role'):
            assert ack['role'][kind]['path'] == contract['role'][kind + '_path']
            assert ack['role'][kind]['sha256'] == contract['role'][kind + '_sha256']
        read_groups = [ack['fresh_complete_content_reads'], ack['complete_embedded_instruction_reads'],
                       ack['retained_exact_complete_prior_instruction_reads'], ack['retained_own_review_content']]
        assert not ack['integrity_mismatches']
        assert ack['canonical_own_assignment_observation']['observed_revision'] == 1180
        assert ack['canonical_own_assignment_observation']['observed_task_sha256'] == ref(TASKDIR / 'task.json')['sha256']
    else:
        assert ack['role'] == contract['role']
        read_groups = [ack['fresh_complete_instruction_context_reads'],
                       ack['retained_complete_instruction_reads_revalidated'],
                       ack['retained_complete_historical_context'], ack['mixed_historical_data_read']]
        assert ack['assessment_started'] is False and ack['collaboration_invoked'] is False
        assert ack['native_build_started'] is False
    read_refs = {(x['path'], x['sha256']) for x in refs(read_groups)}
    required = {p for p in contract['required_reads']}
    assert required <= {p for p, _ in read_refs}
    context = [contract['baseline'], *contract['inputs'], *contract['additional_context'], ref(contract_path)]
    assert {(x['path'], x['sha256']) for x in context} <= read_refs
    exact = list(refs({k: v for k, v in ack.items() if k != 'opaque_integrity_checks'}))
    exact += context + list(refs(contract['role'])) + packet['selected_inputs']
    historical = []
    for item in ack['opaque_integrity_checks']:
        observed = ref(item['path'])
        assert observed['sha256'] == item['actual_sha256']
        assert (ROOT / item['path']).stat().st_size == item['bytes']
        expected = item.get('expected_sha256', item.get('sha256'))
        if expected != observed['sha256']:
            assert slot == 'RB' and item['result'] == 'historical_live_path_successor_observed'
            assert observed in packet['selected_inputs']
            historical.append(item)
        else:
            if slot == 'RB':
                assert item['result'] == 'match'
        exact.append(observed)
    assert len(historical) == (6 if slot == 'RB' else 0)
    if slot == 'RA':
        exact += [ref(BASE / 'corpus-RA-round3-historical-summary-disposition.json'),
                  ref(ack_path.parent / 'historical-summary-exposure-tool-addendum.json')]
    unique = {(x['path'], x['sha256']): x for x in exact}
    checked = []
    for rr in unique.values():
        assert ref(rr['path']) == rr, rr
        checked.append({**rr, 'bytes': (ROOT / rr['path']).stat().st_size})
    value = {
        'status': 'passed_required_read_identity_and_coverage', 'task_revision': 1180,
        'assignment': aid, 'native_id': assignment['native_id'], 'acknowledgement': ack_ref,
        'actual_writer': {'chunk_id': writer, 'exit_code': 0,
                          'attribution': 'Actual owner message after its own tool return; no manager session consumption.'},
        'contract': ref(contract_path), 'required_paths_covered': len(required),
        'context_refs_covered': len(context), 'common_selected_refs_current': len(packet['selected_inputs']),
        'exact_current_reference_count': len(checked), 'exact_current_reference_bytes': sum(x['bytes'] for x in checked),
        'mismatches': [], 'references': checked,
        'historical_live_path_successor_observations': historical,
        'historical_boundary': 'The six RB historical expected hashes are retained as old observations only. Their current bytes exactly match the frozen current common selected refs; no obsolete hash is accepted as current.',
        'manager_content_reads': ['b103da', 'dfacee', 'a0cc44'] if slot == 'RA' else ['016d63', '911ca4'],
        'reading_scope': 'Read acknowledgement, actual fresh/retained/mixed coverage, ordered writing reads and explicit before-use limits inspected. Identity checks do not establish semantic applicability or replace the released full mapped review.',
        'incident': ref(BASE / 'corpus-RA-round3-historical-summary-disposition.json') if slot == 'RA' else None,
        'incident_read_return': {'chunk_id': 'e2e189', 'exit_code': 0, 'attribution': 'Actual RA report of complete disposition read.'} if slot == 'RA' else None,
        'next': 'Commit actual reads serially, then request genuine fresh admission/start/shared/pending checkpoints at stable state before NEW substantive releases.',
        'canonical_mutations': 0, 'native_operations': 0,
    }
    path = BASE / ('corpus-' + slot + '-round3-read-inspection.json')
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'slot': slot, 'inspection': ref(path), 'reference_count': len(checked),
                      'bytes': value['exact_current_reference_bytes'],
                      'historical_observations': len(historical)}), flush=True)
assert state()['revision'] == 1180
