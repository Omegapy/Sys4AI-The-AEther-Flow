"""Inspect exact stopped evidence; no native, formal or scientific reader rerun."""
from operate import *
import time

def main():
    start = time.monotonic(); s = state(); task_before = ref(TASKDIR / 'task.json')
    assert s['revision'] == 1310 and s['orchestration']['writer'] == '/root/migration_manager_g5'
    w = ROOT / 'Verification/aether-lean-typst-migration' / TASK / 'work/G5-PROJECTOR-IMPL/round8-positive'
    refs = {}
    def walk(v):
        if isinstance(v, dict):
            if set(v) == {'path', 'sha256'}: refs[(v['path'], v['sha256'])] = v
            else:
                for x in v.values(): walk(x)
        elif isinstance(v, list):
            for x in v: walk(x)
    def read(r):
        assert ref(r['path']) == r, r
        walk(r); v = json.loads((ROOT / r['path']).read_bytes()); walk(v); return v
    terminal_ref = ref(w / 'terminal-handoff.json')
    assert terminal_ref['sha256'] == sys.argv[1], 'Exact actually observed terminal hash required'
    terminal = read(terminal_ref); positive_ref = terminal['positive_handoff']; d = read(positive_ref)
    assert positive_ref['sha256'] == sys.argv[2], 'Exact actually observed positive hash required'
    assert d['task_revision'] == terminal['task_revision'] == 1310 and d['round'] == terminal['round'] == 8
    assert d['acceptance'] == 'G5-ACCEPTANCE-PROJECTOR-R8'
    assert d['owner']['baseline'] == s['orchestration']['subtasks']['PROJECTOR']['digest']
    assert (ROOT / d['owner']['admission']['path']).read_bytes() == (TASKDIR / 'task.json').read_bytes()
    assert [x['criterion'] for x in d['criteria']] == s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
    assert terminal['original_three_criteria'] == d['criteria'] and terminal['remaining'] == d['remaining']
    assert terminal['stop']['all_four_native_operations_terminal'] and not terminal['stop']['unknown_native_ownership'] and not terminal['stop']['remaining_native_processes'] and not terminal['stop']['active_handles']
    assert terminal['stop']['writes_stop_after_this_final_packaging'] and not d['formal_acceptance_claimed']
    assert not d['independent_reviews_authored'] and terminal['stop']['new_negative_operations'] == terminal['stop']['qualification_reruns'] == terminal['stop']['source_or_temporary_mutations'] == terminal['stop']['protected_canonical_or_knowledge_mutations'] == 0
    nr = ref(BASE / 'projector-IMPL-positive-four-module-r8-terminal-observation.json'); observation = read(nr)
    assert observation['receipt']['tool'] == 'collaboration.list_agents'
    rows = [x for x in observation['receipt']['result']['agents'] if x['agent_name'] == terminal['native_id']]
    assert len(rows) == 1 and set(rows[0]['agent_status']) == {'completed'}
    assert observation['actual_final_writer']['exit_code'] == 0
    assert observation['actual_final_writer']['chunk_id'] in rows[0]['agent_status']['completed']
    returns_record = read(terminal['actual_producer_terminals']); assert returns_record['session_id'] == 96217
    returns = returns_record['returns']
    assert len(returns) >= 2 and returns[0]['session_id'] == 96217 and returns[0]['chunk_id'] == '5201c0'
    assert all(x.get('session_id') == 96217 and 'exit_code' not in x for x in returns[:-1])
    assert returns[-1]['exit_code'] == 0 and 'session_id' not in returns[-1]
    assert returns[-1]['chunk_id'] == observation['actual_producer_terminal']['chunk_id']
    lines = [json.loads(line) for r in returns for line in r['output'].splitlines() if line.strip()]
    assert lines[-1]['phase'] == 'terminal-positive-handoff' and lines[-1]['handoff'] == positive_ref
    assert terminal['producer_seconds'] == d['producer_elapsed_seconds']
    checkpoint_count = 0
    for cp in d['checkpoints']:
        c = read(cp); assert len(c['children']) == 3
        for child in c['children']:
            e = read(child); assert e['exit_code'] == 0 and e['stderr'] == ''
            v = json.loads(e['stdout']); assert not v['remaining']
            if 'items' in v: assert v['items'] == [] and v['total'] == v['returned'] == 0
            else: assert v['requests'] == [] and not v['wake'] and not v['persistence_is_delivery']
            checkpoint_count += 1
    assert checkpoint_count == 12
    pre = read(d['preflight']); assert pre['status'] == 'passed' and pre['trusted_reference_count'] == len(pre['trusted_references']) == 244
    comp = read(d['comparison']); lower = read(d['lower_checks'])
    assert comp['status'] == 'passed' and comp['declarations'] == 6667 and comp['trusted_declarations'] == 6658
    assert len(comp['owned_declarations']) == 12 and len(comp['new_authenticated_local_declarations']) == 10
    assert comp['all_canonical_keys_queried'] and comp['complete_dependency_environment_comparison'] and comp['full_types_and_universes_equal']
    assert comp['axioms'] == ['Classical.choice', 'Quot.sound', 'propext'] and comp['unsafe'] == comp['partial'] == []
    assert lower['status'] == 'passed_lower_evidence_only' and not lower['formal_acceptance'] and not lower['scientific_approval']
    assert lower['comparison'] == d['comparison'] and lower['source_model'] == d['source_model']
    for i, statement in enumerate(d['statements']):
        v = read(statement); assert v['result']['status'] == 'current' and v['result']['proof'] == 'unverified' and v['result']['statement'] == d['locators'][i]
    target = read(d['target']); environment = read(d['environment'])
    for i, r in enumerate(d['exports']):
        v = read(r); dependency = read(v['declaration_dependencies'])
        assert v['run'] == dependency['export_run'] == d['runs']['export'] and dependency['trusted_export'] == d['runs']['trusted_lookup']
        assert v['target'] == d['target'] and v['source'] == d['source'] and v['environment_closure'] == d['environment']
        assert v['elaborated_type'] == target['declarations'][i]['elaborated_type'] and v['declaration'] == target['declarations'][i]['declaration']
        assert v['universe_parameters'] == ['v'] and d['locators'][i]['export'] == r
    for r in d['typed'].values(): read(r)
    resources = read(d['resources']); assert set(resources['operations']) == set(d['runs']) == {'compile', 'export', 'trusted_lookup', 'replay'}
    assert resources['profile'] == environment['profile'] and resources['qualification'] == environment['qualification']
    executions = {}
    for name, r in d['runs'].items():
        e = read(r); executions[name] = e; ob = read(e['observation']); m = resources['operations'][name]
        assert e['owner']['binding'] == d['binding'] and e['owner']['baseline'] == d['owner']['baseline']
        assert e['owner']['admission']['sha256'] == task_before['sha256'] and e['profile'] == resources['profile'] and e['qualification'] == resources['qualification']
        assert ob['status'] == 'passed' and ob['exit_code'] == 0 and ob['terminal_reaped'] and ob['descendants_terminal']
        assert not ob['descendant_inventory_unknown'] and ob['remaining_processes'] == ob['errors'] == [] and ob['stop_reason'] is None
        assert m['execution'] == r and m['observation'] == e['observation'] and m['native_seconds'] == ob['elapsed_seconds']
        for k in ['peak_sampled_rss_bytes', 'peak_sampled_processes', 'peak_sampled_staging_bytes', 'terminal_reaped', 'descendants_terminal', 'remaining_processes', 'descendant_inventory_unknown']: assert m[k] == ob[k]
        assert m['diagnostics_bytes'] == {k:len(ob[k].encode()) for k in ['stdout','stderr']}
        assert m['native_seconds'] < resources['limits']['total_seconds'] and m['peak_sampled_rss_bytes'] <= resources['limits']['observed_rss_bytes']
        assert m['peak_sampled_processes'] <= resources['limits']['observed_processes'] and m['peak_sampled_staging_bytes'] <= resources['limits']['staging_output_bytes']
        assert m['staging_entries'] <= resources['limits']['staging_entries'] and max(m['diagnostics_bytes'].values()) <= resources['limits']['diagnostic_bytes']
        assert m['copied_object_bytes'] <= resources['parser_limits']['copied_object_bytes']
        if e['object_view']: read(e['object_view'])
        if e['output']: assert (ROOT/e['output']['path']).stat().st_size == m['raw_bytes'] and m['max_line_bytes'] <= resources['parser_limits']['raw_line_bytes']
        if e['request']['query']:
            q = read(e['request']['query']); assert q == e['request']['selected'] and len(q) == m['query_count']
    assert executions['export']['compile'] == executions['replay']['compile'] == d['runs']['compile']
    assert executions['export']['objects'] == executions['replay']['objects'] == executions['compile']['objects']
    assert executions['compile']['sources'] == executions['export']['sources'] == executions['replay']['sources'] == [d['source']]
    assert len(executions['trusted_lookup']['request']['selected']) == 6667
    assert resources['limits']['staging_output_bytes'] == 2000000000 and resources['purpose'] == 'initial_qualification' and resources['pilot_calibrated'] is False
    assert resources['raw_export_headroom_bytes'] == 2000000000 - max(v.get('raw_bytes',0) for v in resources['operations'].values())
    preservation = read(d['preservation']); baseline = read(preservation['baseline'])
    assert d['preservation'] == terminal['preservation'] and preservation['status'] == 'unchanged' and preservation['mismatches'] == []
    assert len(baseline['prior_own_files']) == preservation['prior_own_file_count']
    assert len(baseline['protected']) == preservation['protected_reference_count']
    assert len(baseline['prior_own_files']) >= 243
    assert all(r in baseline['protected'] for r in s['orchestration']['assignments']['G5-PROJECTOR-IMPL']['context'])
    assert baseline['canonical_preimage']['sha256'] == d['source']['sha256'] == d['accepted_source']['sha256']
    read(d['before_use_reading']); read(terminal['memory_completion']); read(observation['actual_final_writer_record'])
    read(ref(BASE/'projector-IMPL-positive-four-module-round8-admission-inspection.json'))
    # The acknowledgement remains exact as an immutable record. Its old Task1309
    # provenance was already checked against the preserved raw Task preimage.
    historical_read_preimage = ref(BASE/'projector-IMPL-positive-round8-read-task1309-preimage.json'); walk(historical_read_preimage)
    total = 0
    for r in refs.values():
        p = ROOT/r['path']; h = hashlib.sha256()
        with p.open('rb') as f:
            for chunk in iter(lambda:f.read(1024*1024), b''): h.update(chunk)
        assert h.hexdigest() == r['sha256'], r
        total += p.stat().st_size
    assert ref(TASKDIR/'task.json') == task_before
    result = {'status':'passed_first_stage_handoff_only','task_revision':1310,'task':task_before,'terminal_handoff':terminal_ref,'positive_handoff':positive_ref,'actual_native_terminal':nr,'source':d['source'],'current_exports':d['exports'],'typed':d['typed'],'accepted_synthesis':d['synthesis'],'criteria':d['criteria'],'resources':d['resources'],'preservation':d['preservation'],'native_operations':4,'public_statements':'Both actual current/proof-unverified; no proof acceptance claim.','reference_count':len(refs),'bytes_rehashed':total,'checked_refs':list(refs.values()),'mismatches':0,'manager_native_or_semantic_reruns':0,'read_scope':'Complete current producer read2dac19; positive/resources4e4f25, terminal/finalwriter/memory2ae55a, native execution fields391c01 excluding explicitly counted6667selected list, lower/typed a5f5f8 and comparison b371a5 read. Both statement result fields and12checkpoint outputs compared against actual records; whole selected/query arrays compared in memory, not a claim of manual full-name/raw Expr reading. Actual terminal schema aligned before first execution with prior source/diff preserved. No producer/validator replay.','remaining':d['remaining'],'elapsed_seconds':time.monotonic()-start}
    out=BASE/'projector-positive-four-module-r8-manager-inspection.json'
    with out.open('x') as f: json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps({'inspection':ref(out),'references':len(refs),'bytes':total}),flush=True)

if __name__ == '__main__': main()
