"""Inspect exact accountable required-read metadata; no scientific validation."""
from team import *

s = state()
assert s['revision'] == 1335 and s['status'] == 'open'
packet_ref = ref(BASE / 'inputs-G5-CORPUS-round4.json')
packet = json.loads((ROOT / packet_ref['path']).read_bytes())
expected = {
    'A': ('01b204b2a40cbea5b712cde29150d5f796e83213c67a9f56bda3592e6b86e132', 'db8ca1'),
    'B': ('255a1330be997f7e0b24a9ceb0cdc9a3e2bb0b711f1aed4bca3ee6b70469313b', '3d96f5')}

def two(r):
    return {k: r[k] for k in ('path', 'sha256')}

for slot, (digest, writer) in expected.items():
    aid = 'G5-CORPUS-' + slot
    assignment = s['orchestration']['assignments'][aid]
    assert assignment['state'] == 'active' and assignment['round'] == 4
    contract_ref = ref(BASE / ('contract-' + aid + '-round4.json'))
    contract = json.loads((ROOT / contract_ref['path']).read_bytes())
    path = TASKDIR / ('artifacts/orchestration/work/' + aid + '/round4/read-acknowledgement.json')
    ack_ref = ref(path)
    assert ack_ref['sha256'] == digest
    ack = json.loads(path.read_bytes())
    assert ack['assignment_id'] == aid and ack['native_id'] == assignment['native_id']
    assert ack['execution_id'] == s['orchestration']['execution_id'] and ack['generation'] == 5 and ack['round'] == 4
    assert ack['role'] == assignment['role'] == contract['role']
    assert two(ack['contract']) == contract_ref and two(ack['common_packet']) == packet_ref
    assert two(ack['baseline']) == contract['baseline']
    assert ack['input_issues'] == []
    if slot == 'A':
        fresh = ack['fresh_full_text_reads']
        retained_guidance = ack['retained_exact_guidance_reads']
        retained_source = ack['retained_exact_scientific_source_reads']
        integrity = ack['all_selected_input_integrity']
        context = [two(r) for r in ack['current_context']]
        read_paths = {r['path'] for r in [*fresh, *retained_guidance, *retained_source]}
        assert ack['live_owned_shells'] == []
        assert ack['bounded_current_task_observation']['revision'] == 1335
        assert ack['bounded_current_task_observation']['observed_sha256'] == ref(TASKDIR / 'task.json')['sha256']
        assert ack['scope_understood']['criteria'] == contract['criteria']
        assert ack['common_public_observation_attribution']['producer'] == 'MANAGER-G5 /root/migration_manager_g5'
        manager_reads = ['949d3a complete current metadata/scope/limits/outcomes',
                         '2f86e9 all fresh and retained read entries',
                         'cf53d1 all deferred paths with their exactly equal status/duty']
        deferred = len(ack['deferred_before_use_records'])
    else:
        fresh = ack['fresh_full_reads']
        retained_guidance = ack['exact_retained_guidance_reads']
        retained_source = ack['exact_retained_source_reads']
        integrity = ack['current_exact_input_integrity']
        context = ack['current_owner_fields_observed']['context']
        read_paths = {r['path'] for r in fresh} | {r['source']['path'] for r in [*retained_guidance, *retained_source]}
        assert ack['process_state']['owned_live_handles'] == []
        assert ack['process_state']['native_operations'] == ack['process_state']['validator_invocations'] == 0
        assert ack['current_owner_fields_observed']['revision'] == 1335
        assert two(ack['current_owner_fields_observed']['source']) == ref(TASKDIR / 'task.json')
        assert ack['scope_preserved']['original_criteria'] == 3
        assert ack['common_public_observation_read']['actual_terminal_chunk'] == '432df7'
        manager_reads = ['a77b52 complete current metadata/scope/limits/outcomes and historical attribution',
                         'd7e07c all fresh and retained read entries']
        deferred = len(ack['deferred_before_use'])
    assert context == assignment['context']
    assert set(contract['required_reads']) <= read_paths
    assert {r['path'] for r in context} <= read_paths
    index = {r['path']: two(r) for r in integrity}
    assert all(index.get(r['path']) == r for r in packet['selected_inputs'])
    refs = {}

    def collect(value):
        if isinstance(value, dict):
            if {'path', 'sha256'} <= value.keys() and isinstance(value['path'], str) and isinstance(value['sha256'], str):
                r = two(value)
                # This exact live Task was checked above at the observed revision;
                # do not turn the point-in-time observation into a future lease.
                if r['path'] != str((TASKDIR / 'task.json').relative_to(ROOT)):
                    assert r['path'] not in refs or refs[r['path']] == r
                    refs[r['path']] = r
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)
    collect(ack)
    refs[ack_ref['path']] = ack_ref
    total = 0
    for r in refs.values():
        assert ref(r['path']) == r, r
        total += (ROOT / r['path']).stat().st_size
    result = {
        'status': 'passed_required_read_gate_only', 'task_revision': s['revision'],
        'observed_task_sha256': ref(TASKDIR / 'task.json')['sha256'],
        'assignment_id': aid, 'native_id': assignment['native_id'],
        'acknowledgement': ack_ref, 'contract': contract_ref, 'baseline': assignment['baseline'],
        'actual_writer_observation': {'source': 'same native message reporting its observed return',
            'chunk_id': writer, 'exit_code': 0, 'live_owned_shells': []},
        'fresh_full_reads': len(fresh), 'retained_exact_guidance_reads': len(retained_guidance),
        'retained_exact_source_reads': len(retained_source), 'deferred_before_use': deferred,
        'required_and_context_paths_covered': True, 'selected_input_integrity_coverage': len(packet['selected_inputs']),
        'reference_count': len(refs), 'reference_bytes': total, 'mismatches': [],
        'references': list(refs.values()), 'manager_reads': manager_reads,
        'limits': 'Accountable reading and exact identity only, not new scientific applicability or a worker public-validator invocation. G5 common observation retains its actual coverage and required current dependency check before reuse. Deferred semantic/data/profile/native work remains due after release. All three distinct historical incidents and ordinary preserved read/checker failures remain attributable; nested B R3 exposure text is historical, not a new R4 exposure claim. Current own Task1335 observation grants no future lease. No current candidate body or page read.'}
    output = BASE / ('corpus-' + slot + '-round4-read-inspection.json')
    with output.open('x') as stream:
        json.dump(result, stream, indent=2); stream.write('\n')
    print(json.dumps({'inspection': ref(output), 'refs': len(refs), 'bytes': total}), flush=True)
assert state()['revision'] == s['revision']
