"""Inspect actual read acknowledgements and current identity; no semantic rerun."""
from team import *

s = state()
assert s['revision'] == 1354
packet = json.loads((BASE / 'inputs-G5-CORPUS-round4.json').read_bytes())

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
    ('RA', 'ae7ca271d626dc10be4a38995447399ea34fc7dbf1e9db8ae12d03b3a2aa6906', 'c5d90f'),
    ('RB', 'bf895556e85c9913e980ce90f89f68186437ec9a0f5e41e42ddb60ebe11107ba', '62f219'),
]:
    aid = 'G5-CORPUS-' + slot
    assignment = s['orchestration']['assignments'][aid]
    contract_path = BASE / ('contract-' + aid + '-round4.json')
    contract = json.loads(contract_path.read_bytes())
    ack_path = TASKDIR / 'artifacts/orchestration/work' / aid / 'round4/read-acknowledgement.json'
    ack_ref = ref(ack_path)
    assert ack_ref['sha256'] == expected_ack
    ack = json.loads(ack_path.read_bytes())
    assert ack['native_id'] == assignment['native_id']
    assert ack['round'] == 4 and ack['baseline'] == contract['baseline']
    assert {k: ack['contract'][k] for k in ('path', 'sha256')} == ref(contract_path)
    assert assignment['state'] == 'active' and assignment['round'] == 4
    assert ack['role'] == contract['role']
    if slot == 'RA':
        read_groups = [ack['fresh_complete_content_reads'], ack['complete_embedded_instruction_reads'],
                       ack['retained_exact_complete_prior_instruction_reads'], ack['retained_own_review_content'],
                       ack['preserved_own_history']]
        assert not ack['integrity_mismatches']
    else:
        read_groups = [ack['fresh_complete_instruction_context_reads'],
                       ack['retained_complete_instruction_reads_revalidated'], ack['retained_historical_context']]
        assert ack['assessment_started'] is False and ack['collaboration_helper_invoked'] is False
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
        assert observed['sha256'] == (item['sha256'] if slot == 'RA' else item['actual_sha256'])
        if slot == 'RA':
            assert item['matches'] is True and item['expected_sha256'] == item['sha256']
        assert (ROOT / item['path']).stat().st_size == item['bytes']
        expected = item.get('expected_sha256', item.get('sha256'))
        if expected != observed['sha256']:
            assert slot == 'RB' and item['result'] == 'explicit_historical_live_path_successor'
            assert observed in packet['selected_inputs']
            historical.append(item)
        else:
            if slot == 'RB':
                assert item['result'] == 'match'
        exact.append(observed)
    assert len(historical) == (8 if slot == 'RB' else 0)
    unique = {(x['path'], x['sha256']): x for x in exact}
    checked = []
    for rr in unique.values():
        assert ref(rr['path']) == rr, rr
        checked.append({**rr, 'bytes': (ROOT / rr['path']).stat().st_size})
    value = {
        'status': 'passed_required_read_identity_and_coverage', 'task_revision': 1354,
        'assignment': aid, 'native_id': assignment['native_id'], 'acknowledgement': ack_ref,
        'actual_writer': {'chunk_id': writer, 'exit_code': 0,
                          'attribution': 'Actual owner message after its own tool return; no manager session consumption.'},
        'contract': ref(contract_path), 'required_paths_covered': len(required),
        'context_refs_covered': len(context), 'common_selected_refs_current': len(packet['selected_inputs']),
        'exact_current_reference_count': len(checked), 'exact_current_reference_bytes': sum(x['bytes'] for x in checked),
        'mismatches': [], 'references': checked,
        'historical_live_path_successor_observations': historical,
        'historical_boundary': 'The eight RB historical expected hashes are retained as old observations only. Their current bytes exactly match the frozen current common selected refs; no obsolete hash is accepted as current.',
        'manager_content_reads': ['df130b', '281532', 'd1183e'] if slot == 'RA' else ['df130b', 'd1183e', '913e77'],
        'reading_scope': 'Read acknowledgement, actual fresh/retained/mixed coverage, ordered writing reads and explicit before-use limits inspected. Identity checks do not establish semantic applicability or replace the released full mapped review.',
        'incident': ref(BASE / 'corpus-RA-round3-historical-summary-disposition.json') if slot == 'RA' else None,
        'incident_read_return': {'chunk_id': 'b1f095', 'attribution': 'Actual RA acknowledgement reports complete current read of exact retained R3 incident/disposition.'} if slot == 'RA' else None,
        'display_recovery': 'Manager initial combined acknowledgement/source listing exceeded outer display limit; the omitted retained instruction rows were fully recovered in d1183e. Repetitive integrity rows were checked programmatically, not claimed as manually read.',
        'next': 'Commit actual reads serially, then request genuine fresh admission/start/shared/pending checkpoints at stable state before NEW substantive releases.',
        'canonical_mutations': 0, 'native_operations': 0,
    }
    path = BASE / ('corpus-' + slot + '-round4-read-inspection.json')
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'slot': slot, 'inspection': ref(path), 'reference_count': len(checked),
                      'bytes': value['exact_current_reference_bytes'],
                      'historical_observations': len(historical)}), flush=True)
assert state()['revision'] == 1354
