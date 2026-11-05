"""Inspect actual same-owner ACKs and exact read provenance; no science calls."""
from team import *

task_ref = ref(TASKDIR / 'task.json')
s = state()
assert s['revision'] == 1546 and s['status'] == 'open'
assert task_ref['sha256'] == '81ab42f62994b6a3d3299a236270719cd3016864df4951f0da51ae2663a84a80'
packet_ref = ref(BASE / 'inputs-G5-CORPUS-reader-round5.json')
assert packet_ref['sha256'] == '32dfdabdb279194778b48fea3f4185ea2c77fc68a79a03346c2efa724606be7c'
packet = json.loads((ROOT / packet_ref['path']).read_bytes())
expected = {
    'A': ('2b637b13ed2a7f899d3f248a1596cc56c48b6a074ef931e05f811660430604b9', '1e737e'),
    'B': ('57a794a6212ea12d40b000de2cdf2e7b47f86a76d0abe0d2cb6896475555fa47', '5b4a5d'),
}


def two(value):
    return {k: value[k] for k in ('path', 'sha256')}


def source(value):
    return two(value.get('source', value))


for slot, (digest, writer) in expected.items():
    aid = 'G5-CORPUS-' + slot
    assignment = s['orchestration']['assignments'][aid]
    assert assignment['state'] == 'active' and assignment['round'] == 5
    contract_ref = ref(BASE / ('contract-' + aid + '-reader-round5.json'))
    contract = json.loads((ROOT / contract_ref['path']).read_bytes())
    path = TASKDIR / ('artifacts/orchestration/work/' + aid + '/round5/read-acknowledgement.json')
    ack_ref = ref(path)
    assert ack_ref['sha256'] == digest
    ack = json.loads(path.read_bytes())
    assert ack['assignment_id'] == aid and ack['native_id'] == assignment['native_id']
    assert ack['execution_id'] == s['orchestration']['execution_id'] and ack['generation'] == 5 and ack['round'] == 5
    assert ack['role'] == assignment['role'] == contract['role']
    assert two(ack['contract']) == contract_ref and two(ack['common_packet']) == packet_ref
    assert two(ack['baseline']) == contract['baseline']
    assert ack['input_issues'] == []
    prior_path = TASKDIR / ('artifacts/orchestration/work/' + aid + '/round4/read-acknowledgement.json')
    prior_ref = ref(prior_path)
    prior = json.loads(prior_path.read_bytes())
    if slot == 'A':
        fresh = ack['fresh_full_text_reads']
        retained_guidance = ack['retained_exact_guidance_reads'] + ack['retained_exact_context_reads']
        retained_source = ack['retained_exact_scientific_source_reads']
        integrity = ack['all_selected_input_integrity']
        context = [two(r) for r in ack['current_context']]
        prior_rows = prior['fresh_full_text_reads'] + prior['retained_exact_guidance_reads'] + prior['retained_exact_scientific_source_reads']
        assert ack['live_owned_shells'] == []
        assert ack['bounded_current_task_observation']['revision'] == 1546
        assert ack['bounded_current_task_observation']['observed_sha256'] == task_ref['sha256']
        assert ack['scope_understood']['criteria'] == contract['criteria']
        assert ack['common_public_observation_attribution']['producer']['actor'] == '/root/migration_manager_g5'
        assert ack['common_public_observation_attribution']['source_task_revision'] == 1543
        assert len(integrity) == ack['integrity_outcome']['distinct_paths'] == 135
        manager_reads = ['c549c1 complete shape/identity', '6812c9 fresh/retained/context/scope; limited middle display',
                         '1b0dfa complete retained scientific provenance',
                         '61d59a recovered complete read-order/current-task/common coverage and all96 deferred paths with their identical status/duty']
        deferred = {'records': len(ack['deferred_before_use_records']), 'scope': 'Content/applicability before dependent use; not135 semantic reads.'}
    else:
        fresh = ack['fresh_full_reads']
        retained_guidance = ack['exact_retained_guidance_reads']
        retained_source = ack['exact_retained_source_reads']
        integrity = ack['current_exact_input_integrity']
        context = ack['current_own_binding']['assignment']['context']
        prior_rows = prior['fresh_full_reads'] + prior['exact_retained_guidance_reads'] + prior['exact_retained_source_reads']
        assert ack['process_state'] == {'live_helpers': [], 'validators_invoked': 0, 'native_jobs': 0,
                                        'public_admission_calls': 0, 'collaboration_checkpoints': 0}
        assert ack['current_own_binding']['task_revision'] == 1546
        assert two(ack['current_own_binding']['task']) == task_ref
        assert ack['common_G5_observation']['observed_task_revision'] == 1543
        assert ack['common_G5_observation']['actual_terminal']['chunk_id'] == '955d81'
        plan_read = ack['current_plan_context_read']
        current_plan = json.loads((ROOT / plan_read['source']['path']).read_bytes())
        prior_plan = json.loads((ROOT / plan_read['requirements']['source']['path']).read_bytes())
        assert set(current_plan) == {'plan_id', 'revision', 'scope', 'unit', 'requirements'}
        assert current_plan['unit'] == packet['original_unit']
        assert current_plan['requirements'] == prior_plan['requirements']
        assert {k: current_plan[k] for k in plan_read['fresh_fields']} == plan_read['fresh_fields']
        assert len(integrity) == ack['integrity_scope']['distinct_refs'] == 175
        manager_reads = ['62f965 complete shape/identity', 'da816d complete actual scope/common/current own binding/deferred duties/exposure limits',
                         'a9edf1 all21 fresh plus5 retained guidance and12 retained source entries']
        deferred = {'duty_groups': len(ack['deferred_before_use']), 'scope': 'Full current affected semantics/relations/legacy and exact common reuse applicability still due; not175 semantic reads.'}
    assert context == assignment['context']
    read_paths = {source(r)['path'] for r in fresh + retained_guidance + retained_source}
    if slot == 'B':
        read_paths.add(plan_read['source']['path'])
    assert set(contract['required_reads']) <= read_paths
    assert {r['path'] for r in context} <= read_paths
    prior_sources = [source(r) for r in prior_rows]
    for row in retained_guidance + retained_source:
        assert two(row['prior_acknowledgement']) == prior_ref
        selected_source = source(row)
        if selected_source not in prior_sources:
            # The current role catalog is the exact same bytes at its new path.
            assert slot == 'B' and selected_source == assignment['role']['catalog']
            predecessor = source(row['prior_read_provenance'])
            assert predecessor in prior_sources and predecessor['sha256'] == selected_source['sha256']
            assert (ROOT / predecessor['path']).read_bytes() == (ROOT / selected_source['path']).read_bytes()
    index = {r['path']: two(r) for r in integrity}
    assert len(index) == len(integrity)
    assert all(index.get(r['path']) == r for r in packet['selected_inputs'])
    refs = {}

    def collect(value):
        if isinstance(value, dict):
            if {'path', 'sha256'} <= value.keys() and isinstance(value['path'], str) and isinstance(value['sha256'], str):
                rr = two(value)
                if rr['path'] != task_ref['path']:
                    assert rr['path'] not in refs or refs[rr['path']] == rr
                    refs[rr['path']] = rr
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)

    collect(ack)
    refs[ack_ref['path']] = ack_ref
    total = 0
    for rr in refs.values():
        assert ref(rr['path']) == rr, rr
        total += (ROOT / rr['path']).stat().st_size
    outcome = {'status': 'passed_required_read_gate_only', 'task_revision': 1546, 'observed_task_sha256': task_ref['sha256'],
        'assignment_id': aid, 'native_id': assignment['native_id'], 'acknowledgement': ack_ref,
        'contract': contract_ref, 'baseline': assignment['baseline'], 'prior_read_provenance': prior_ref,
        'actual_writer_observation': {'source': 'same native message reporting its actual terminal', 'chunk_id': writer,
                                      'exit_code': 0, 'live_owned_shells': []},
        'fresh_full_reads': len(fresh), 'retained_exact_guidance_and_context_reads': len(retained_guidance),
        'retained_scientific_source_reads': len(retained_source), 'deferred_before_use': deferred,
        'required_paths_covered': len(contract['required_reads']), 'context_paths_covered': len(context),
        'selected_input_integrity_coverage': len(packet['selected_inputs']), 'reference_count': len(refs),
        'reference_bytes': total, 'mismatches': [], 'references': list(refs.values()), 'manager_reads': manager_reads,
        'limits': 'Accountable reading and exact identity only. No new science/validator/native or current producer admission credit. Exact retained readings preserve original full or limited comprehensive/source scope; reported omissions are not relabelled seen. G5 common observation remains attributed to G5 and requires current covered-dependency applicability before reuse. All independent current assessment and draft duties remain. No new current candidate/private Foundation body or page opened.'}
    output = BASE / ('corpus-' + slot + '-reader-round5-read-inspection.json')
    with output.open('x') as stream:
        json.dump(outcome, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'inspection': ref(output), 'refs': len(refs), 'bytes': total}), flush=True)
assert ref(TASKDIR / 'task.json') == task_ref
