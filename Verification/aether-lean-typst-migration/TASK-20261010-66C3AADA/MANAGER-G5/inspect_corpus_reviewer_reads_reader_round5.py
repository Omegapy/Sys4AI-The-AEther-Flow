"""Inspect returned mapped ACK schemas without opening current candidate bodies."""
from operate import *


def two(v):
    return {k: v[k] for k in ('path', 'sha256')}


def refs(v):
    if isinstance(v, dict):
        if {'path', 'sha256'} <= v.keys():
            yield two(v)
        for x in v.values():
            yield from refs(x)
    elif isinstance(v, list):
        for x in v:
            yield from refs(x)


def read(r):
    assert ref(r['path']) == two(r), r
    return json.loads((ROOT / r['path']).read_bytes())


def seal(path, value):
    with path.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    return ref(path)


task_ref = ref(TASKDIR / 'task.json')
s = state()
assert s['revision'] == 1556 and task_ref['sha256'] == '8b798618cb1d2d0208d6f76d8e6b441cf2f60ba943eb607ab244149f3f935073'
assert s['status'] == 'open' and s['orchestration']['writer'] == '/root/migration_manager_g5'
packet_ref = ref(BASE / 'inputs-G5-CORPUS-reader-round5.json')
assert packet_ref['sha256'] == '32dfdabdb279194778b48fea3f4185ea2c77fc68a79a03346c2efa724606be7c'
packet = read(packet_ref)
dispositions = {(r['prior']['path'], r['prior']['sha256']): r for r in packet['prior_input_dispositions']}
expected = {'RA': '45ce6beed4fac5c084ee559ff436590e5baad22b766cb015379ced1f012f954c',
            'RB': '88f17461a6dc7323c297958c7d5a52f8bf5d59db9d55a151b3bf72dc5809e8c3'}
for slot, digest in expected.items():
    aid = 'G5-CORPUS-' + slot
    a = s['orchestration']['assignments'][aid]
    assert a['state'] == 'active' and a['round'] == 5
    assert '/round5/read-acknowledgement.json' not in a['role_reads']['evidence']
    contract_ref = ref(BASE / ('contract-' + aid + '-reader-round5.json'))
    contract = read(contract_ref)
    work = TASKDIR / 'artifacts/orchestration/work' / aid
    ack_ref = ref(work / 'round5/read-acknowledgement.json')
    assert ack_ref['sha256'] == digest
    ack = read(ack_ref)
    assert ack.get('assignment_id', ack.get('assignment')) == aid
    assert ack['task_id'] == TASK and ack['execution_id'] == s['orchestration']['execution_id']
    assert ack['generation'] == 5 and ack['round'] == 5
    assert two(ack['contract']) == contract_ref and ack['role'] == a['role'] == contract['role']
    assert ack['baseline'] == contract['baseline']
    settings_ref = ref(BASE / ('corpus-' + slot + '-reader-round5-native-settings.json'))
    settings = read(settings_ref)
    assert settings['same_native_id'] == a['native_id']
    assert settings['actual_native_model'] == 'gpt-6-astra' and settings['actual_native_effort'] == 'xhigh' and settings['overrides'] is False
    assert ack['native_id'] in (a['native_id'], settings['parent_chain'][-1]['thread_id'])
    candidate_id = 'G5-CANDIDATE-CORPUS-' + slot[-1] + '-R5'
    assert ack['assigned_candidate_id'] == contract['assigned_candidate_id'] == candidate_id
    candidate_ref = ref(TASKDIR / ('artifacts/orchestration/G5-CORPUS-' + slot[-1] + '-R5-CANDIDATE.json'))
    assert two(ack['assigned_candidate']) == candidate_ref
    prior_ref = ref(work / 'round4/read-acknowledgement.json')
    prior = read(prior_ref)
    prior_refs = list(refs(prior))
    extra = [contract_ref, settings_ref, packet_ref, prior_ref]
    if slot == 'RA':
        fresh = ack['fresh_complete_content_reads']
        retained = ack['retained_exact_complete_prior_instruction_reads'] + ack['retained_policy_and_frozen_memory_reads']
        history = ack['retained_own_history']
        composed = ack['field_composed_reading']
        rows = fresh + retained + history + ack['complete_embedded_instruction_reads']
        paths = {r['path'] for r in rows} | {v['source']['path'] for v in composed.values()}
        assert ack['read_boundary_issues'] == ack['integrity_mismatches'] == []
        assert ack['original_scope']['criteria'] == contract['criteria']
        assert ack['admission_state']['live_process_session'] is None and ack['admission_state']['native_jobs'] == 0
        assert ack['admission_state']['first_assessment_authored'] is False
        for row in ack['complete_embedded_instruction_reads']:
            assert (ROOT / row['path']).read_text().rstrip() in contract['instructions']
        for part in composed.values():
            value = read(part['source'])
            assert {r['pointer'][1:] for r in part['fields']} == set(value)
            for row in part['fields']:
                encoded = json.dumps(value[row['pointer'][1:]], sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
                assert hashlib.sha256(encoded).hexdigest() == row['value_sha256_canonical_json']
        old_common = read(composed['common']['retained_original_unit']['source'])
        current_unit, old_unit = packet['original_unit'], old_common['original_unit']
        retained_unit = composed['common']['retained_original_unit']
        assert all(current_unit[k] == old_unit[k] for k in retained_unit['unchanged_keys'])
        assert all(current_unit['evidence'][i] == old_unit['evidence'][i] for i in retained_unit['unchanged_evidence_indices'])
        old_plan = read(composed['plan']['retained_source'])
        plan = read(composed['plan']['source'])
        assert plan['requirements'] == old_plan['requirements'] and plan['plan_id'] == old_plan['plan_id']
        assert plan['unit'] == current_unit
        identity = read(ack['read_identity_evidence'])
        integrity = identity['opaque_integrity_checks']
        assert len(integrity) == ack['opaque_integrity_count'] == 242 and identity['mismatches'] == []
        assert all(r['matches'] and r['sha256'] == r['expected_sha256'] for r in integrity)
        terminal_ref = ref(work / 'round5/read-acknowledgement-terminal.json')
        terminal = read(terminal_ref)
        assert terminal['actual_return']['exit_code'] == 0 and terminal['actual_return']['chunk_id'] == '544954'
        assert terminal['actual_process_absence_return']['exit_code'] == 1 and terminal['actual_process_absence_return']['output'] == ''
        extra += [two(ack['read_identity_evidence']), terminal_ref]
        writer = {'basis': terminal_ref, 'chunk_id': '544954', 'exit_code': 0, 'pid': 91458, 'remaining_handles': []}
        declared_historical = []
        deferred = ack['unread_before_use_limits']
    else:
        fresh = ack['fresh_complete_instruction_context_reads']
        retained = ack['retained_complete_instruction_reads_revalidated']
        history = ack['retained_historical_context']
        rows = fresh + retained + history + ack['field_composed_complete_reads']
        paths = {r['path'] for r in rows}
        assert ack['genuine_input_or_read_boundary_issue'] is None
        assert all(ack[k] is False for k in ('assessment_started', 'first_assessment_authored', 'collaboration_helper_invoked', 'native_build_started'))
        composed = ack['field_composed_complete_reads']
        covered = [k for group in composed[0]['composition'] for k in group['complete_fields']]
        assert set(covered) == set(packet) and len(covered) == len(packet)
        plan = read(composed[1])
        assert plan['unit'] == packet['original_unit']
        assert set(composed[1]['composition'][1]['complete_fields']) | {'unit'} == set(plan)
        assert set(composed[2]['composition'][0]['complete_fields']) | {'instructions'} == set(contract)
        for row in composed[2]['composition']:
            if 'source' in row:
                start, end = row['instructions_segment']
                assert contract['instructions'][start:end] == (ROOT / row['source']['path']).read_text().rstrip()
        integrity = ack['opaque_integrity_checks']
        assert len(integrity) == ack['integrity_summary']['references'] == 246
        assert ack['integrity_summary']['unexplained_mismatches'] == []
        declared_historical = [r for r in integrity if r['sha256'] != r['actual_sha256']]
        assert len(declared_historical) == 6
        for row in declared_historical:
            assert row['supplied_disposition'] == dispositions[(row['path'], row['sha256'])]
            assert row['actual_sha256'] == row['supplied_disposition']['current']['sha256']
        writer = {'basis': 'Actual same-native message reporting writer terminal 8e93cc exit0; no raw parent session invented.',
                  'chunk_id': '8e93cc', 'exit_code': 0, 'pid': 91325, 'remaining_handles': []}
        deferred = ack['before_use_limits']
    assert set(contract['required_reads']) <= paths
    assert {r['path'] for r in a['context']} <= paths
    for row in retained:
        assert two(row) in prior_refs, row['path']
    all_refs = {(r['path'], r['sha256']): r for r in list(refs(ack)) + extra + [ack_ref] + [two(r) for r in integrity]}
    checked, historical, total = [], [], 0
    for key, rr in all_refs.items():
        actual = ref(rr['path'])
        if actual != rr:
            assert slot == 'RB' and key in dispositions and actual == two(dispositions[key]['current']), rr
            historical.append({'historical': rr, 'current': actual, 'disposition': dispositions[key]})
        else:
            checked.append(rr)
            total += (ROOT / rr['path']).stat().st_size
    selected = {r['path']: two(r) for r in integrity if r.get('actual_sha256', r['sha256']) == r['sha256']}
    assert all(selected.get(r['path']) == r for r in packet['selected_inputs'])
    ps = subprocess.run(['ps', '-p', str(writer['pid']), '-o', 'pid=,stat=,args='], capture_output=True, text=True)
    assert ps.returncode == 1 and ps.stdout == ''
    outcome = {'status': 'passed_required_read_gate_only', 'task_observation': task_ref, 'task_revision': 1556,
        'assignment_id': aid, 'native_id': a['native_id'], 'acknowledgement': ack_ref,
        'contract': contract_ref, 'baseline': ack['baseline'], 'prior_acknowledgement': prior_ref,
        'assigned_candidate': candidate_ref, 'writer_observation': writer,
        'current_writer_pid_absence': {'argv': ps.args, 'returncode': ps.returncode, 'stdout': ps.stdout, 'stderr': ps.stderr},
        'fresh_complete_records': len(fresh), 'retained_instruction_records': len(retained),
        'retained_own_history_records': len(history), 'required_paths': len(contract['required_reads']),
        'current_context_paths': len(a['context']), 'selected_inputs': len(packet['selected_inputs']),
        'exact_reference_count': len(checked), 'exact_reference_bytes': total, 'references': checked,
        'historical_live_path_dispositions': historical, 'unexplained_mismatches': [],
        'deferred_before_use': deferred,
        'manager_reads': ['8c4cd9 actual ACK schemas', 'd029a1 bounded group read with outer truncation; RA groups recovered separately in full',
                          'complete compact RA remaining-group read', '3d898b complete RB remaining scope/provenance and six historical successors',
                          '0d3823 current own bindings/settings/prior ACK shapes', '2ec27e exact field-hash encoding'],
        'scope': 'Only accountable required reading and exact opaque identities. Fresh/retained/field-composed/limited historical reading remain distinct. No current candidate body, source, diagnostic or page opened by G5; no science, native, current admission or first assessment credit. Original three criteria/nine papers/all33requirements/34units remain. G5 common observation requires current dependency applicability before attributable reuse. All historical exposure incidents/unknowns retained; no pristine-context assertion.'}
    assert ref(TASKDIR / 'task.json') == task_ref
    result_ref = seal(BASE / ('corpus-' + slot + '-reader-round5-read-inspection.json'), outcome)
    print(json.dumps({'inspection': result_ref, 'exact_refs': len(checked), 'bytes': total, 'historical_successors': len(historical)}), flush=True)
assert ref(TASKDIR / 'task.json') == task_ref
