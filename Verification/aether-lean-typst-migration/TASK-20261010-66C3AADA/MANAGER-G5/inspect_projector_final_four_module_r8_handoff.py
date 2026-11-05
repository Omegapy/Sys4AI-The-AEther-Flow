"""Final stopped-handoff inspection, reusing the just-completed exact core check."""
from team import *

assert len(sys.argv) == 3 and all(len(x) == 64 for x in sys.argv[1:])
s = state()
assert s['revision'] == 1318 and s['orchestration']['writer'] == '/root/migration_manager_g5'
w = ROOT / 'Verification/aether-lean-typst-migration' / TASK / 'work/G5-PROJECTOR-IMPL/round8-final'
tr = ref(w / 'terminal-handoff.json')
assert tr['sha256'] == sys.argv[1]
t = json.loads((ROOT / tr['path']).read_bytes())
cr = ref(BASE / 'projector-final-four-module-r8-core-inspection.json')
assert cr['sha256'] == sys.argv[2]
core = json.loads((ROOT / cr['path']).read_bytes())
assert t['result'] == core['result'] and t['criteria'] == core['criteria']
r = json.loads((ROOT / t['result']['path']).read_bytes())
assert t['criteria'] == r['criteria']
terminal_ref = ref(BASE / 'projector-final-four-module-r8-terminal-observation.json')
terminal = json.loads((ROOT / terminal_ref['path']).read_bytes())
assert terminal['handoff'] == tr and terminal['all_owned_handles_stopped']
assert isinstance(terminal['owner_observed_final_writer_exit']['chunk_id'], str) and terminal['owner_observed_final_writer_exit']['chunk_id']
assert terminal['owner_observed_final_writer_exit']['exit_code'] == 0
rows = terminal['actual_receipt']['result']['agents']
row = next(x for x in rows if x['agent_name'] == t['native_id'])
assert isinstance(row['agent_status'], dict) and 'completed' in row['agent_status']
assert t['native_operations']['all_terminal'] and t['native_operations']['remaining'] == []
assert not t['stop']['owned_helpers_running'] and t['stop']['active_handles'] == []
assert t['stop']['remaining_native_processes'] == [] and t['stop']['writes_stop_after_final_receipt_packaging']
assert not any(t['stop'][k] for k in ['protected_or_canonical_changes', 'scientific_leaves_authored', 'nested_agents', 'external_distribution'])
assert t['unexpected_failures'] == []
assert t['positive_formal'] == r['positive_formal'] and t['final_positive_reopen'] == r['final_positive_reopen']
assert t['scientific_review'] == r['independent_scientific_review']
assert t['nonvacuity_review'] == r['independent_nonvacuity_review']
assert t['negative_results'] == r['negatives'] and t['resource_sufficiency'] == r['resources']
assert t['restoration'] == r['restoration_and_preservation']
assert [x['reference'] for x in t['collaboration']] == r['checkpoints']
for summary in t['collaboration']:
    cp = json.loads((ROOT / summary['reference']['path']).read_bytes())
    assert [x['reference'] for x in summary['children']] == cp['children']
    for child in summary['children']:
        envelope = json.loads((ROOT / child['reference']['path']).read_bytes())
        value = json.loads(envelope['stdout'])
        assert child['exit_code'] == envelope['exit_code'] == 0 and child['stderr'] == envelope['stderr'] == ''
        assert child['remaining'] == value['remaining'] == 0
        assert child['returned'] == len(value.get('items', value.get('requests', []))) == 0
assert t['owner'] == r['owner'] and t['task_revision'] == 1318
assert (ROOT / t['owner']['admission']['path']).read_bytes() == (TASKDIR / 'task.json').read_bytes()
admission_ref = ref(BASE / 'projector-IMPL-final-four-module-round8-admission-inspection.json')
admission = json.loads((ROOT / admission_ref['path']).read_bytes())
for name, returns_ref, expected in [
    ('final_producer', t['actual_producer_terminals'], {'session_id': t['actual_session_id'], 'chunk_id': t['actual_terminal_chunk'], 'exit_code': t['actual_exit_code']}),
    ('final_admission_checkpoints', admission['actual_outer_returns'], admission['actual_outer_terminal'])]:
    container = json.loads((ROOT / returns_ref['path']).read_bytes())
    assert set(container) == {'kind', 'session_id', 'returns'}
    returns = container['returns']
    assert container['session_id'] == returns[0]['session_id'] == expected['session_id']
    assert returns[-1]['chunk_id'] == expected['chunk_id']
    assert returns[-1]['exit_code'] == expected['exit_code'] == 0 and not returns[-1].get('session_id')
    emitted = [json.loads(line) for x in returns for line in x['output'].splitlines() if line.strip()]
    children = [x for x in emitted if 'command' in x]
    assert len(children) == 6
    for child in children:
        envelope = json.loads((ROOT / child['reference']['path']).read_bytes())
        assert all(child[k] == envelope[k] for k in envelope)
        assert envelope['exit_code'] == 0 and envelope['stderr'] == ''
        value = json.loads(envelope['stdout'])
        assert value['remaining'] == 0 and not value.get('items') and not value.get('requests')
    if name == 'final_producer':
        assert emitted[-1] == {'status': 'passed', 'result': t['result']}
        assert len(returns) == terminal['producer_return_count']
lineage = json.loads((ROOT / r['lineage']['path']).read_bytes())
assert [x['reference'] for x in t['pure_acceptance_calls']] == lineage['pure_calls']
for summary in t['pure_acceptance_calls']:
    call = json.loads((ROOT / summary['reference']['path']).read_bytes())
    assert summary['actual_error'] == call['error'] and summary['invocation'] == call['invocation']
    for key in ['elapsed_seconds', 'native_and_process_entries_denied', 'forbidden_entry_attempts']:
        assert summary[key] == call[key]
    assert summary['native_and_process_entries_denied'] and not summary['forbidden_entry_attempts']
assert t['actual_errors'] == ['formal_unapproved_axiom', 'formal_dependency_semantics_changed']
assert not t['accepted_negative_records']
assert (ROOT / t['preservation']['final_temporary']['path']).read_bytes() == (ROOT / t['preservation']['canonical_source']['path']).read_bytes()
sequence = json.loads((ROOT / t['temporal_summary']['path']).read_bytes())
assert sequence['temporary_path'] == t['preservation']['final_temporary']['path']
assert [x['step'] for x in sequence['ordered_evidence']] == [
    'introduce_incomplete_helper', 'actual_intended_incomplete_rejection',
    'restore_same_file_before_next_mutation', 'change_only_idempotence_conclusion',
    'actual_intended_changed_conclusion_rejection', 'restore_same_file_after_second_variant',
    'measure_current_twelve_operation_sufficiency', 'reopen_current_positive_acceptance']
resources = json.loads((ROOT / t['resource_sufficiency']['path']).read_bytes())
comparison = json.loads((ROOT / t['historical_resource_comparison']['path']).read_bytes())
history = json.loads((ROOT / comparison['historical']['path']).read_bytes())
assert comparison['current'] == t['resource_sufficiency'] and comparison['new_native_or_semantic_validation_calls'] == 0
assert [x['case'] for x in comparison['comparisons']] == ['positive', 'incomplete-local', 'changed-target']
for case in comparison['comparisons']:
    for label, report in [('historical_R7', history), ('current_R8', resources)]:
        assert case[label]['profile'] == report['profile']
        for key, source in [('output', 'selected_output_bytes'), ('native_seconds', 'native_seconds'), ('sampled_rss_bytes', 'sampled_rss_bytes')]:
            assert case[label][key] == report['headroom'][case['case']][source]
assert t['resource_maxima'] == {k: max(x[k]['observed'] for x in resources['headroom'].values()) for k in resources['headroom']['positive']}
assert t['minimum_output_headroom_bytes'] == min(x['selected_output_bytes']['unused'] for x in resources['headroom'].values())
assert t['current_profile_purpose'] == resources['purpose'] == 'initial_qualification'
assert t['selected_native_output_bytes'] == 2000000000 and not t['pilot_calibrated_profile_claimed']
assert {k:t['full_scope'][k] for k in ['requirements', 'units', 'papers']} == {'requirements':33, 'units':34, 'papers':9}
assert not t['whole_plan_complete']


def keep(name, value):
    p = BASE / name
    with p.open('x') as out:
        json.dump(value, out, indent=2)
        out.write('\n')
    return ref(p)


policy = artifact_ref('G5-POLICY-PROJECTOR')
argv = [PYTHON, '-B', '.agents/skills/collaborate/scripts/collaborate.py', '--project-root', str(ROOT),
        '--task-path', str((TASKDIR / 'task.json').relative_to(ROOT)), '--assignment', 'MANAGER-G5',
        '--actor', '/root/migration_manager_g5', '--execution', 'EXEC-LEAN-TYPST-20261010',
        '--generation', '5', '--policy-path', policy['path'], '--policy-sha256', policy['sha256'],
        'digest', '--items', '20']
all_items = []
page_refs = []
page_returns = []
offset = 0
while True:
    actual = subprocess.run(argv + ['--offset', str(offset)], capture_output=True, text=True)
    page_returns.append(keep('projector-final-four-module-r8-manager-digest-return-' + str(offset) + '.json', {
        'command': argv + ['--offset', str(offset)], 'exit_code': actual.returncode,
        'stdout': actual.stdout, 'stderr': actual.stderr}))
    assert actual.returncode == 0 and not actual.stderr
    page = json.loads(actual.stdout)
    page_refs.append(keep('projector-final-four-module-r8-manager-digest-page-' + str(offset) + '.json', page))
    all_items += page['items']
    if page['remaining'] == 0:
        break
    assert page['returned'] > 0
    offset += page['returned']
assert len(all_items) == page['total']
digest = dict(page, items=all_items, returned=len(all_items), offset=0, remaining=0, pages=page_refs)
prior = json.loads((BASE / 'projector-round8-impl-final-manager-start-interface-checkpoint.json').read_bytes())
assert [(x['message'], x['source']) for x in digest['items']] == [(x['message'], x['source']) for x in prior['items']]
assert len(digest['items']) == 1 and digest['items'][0]['message']['message_id'] == 'MANAGER-G5.projector_r4_timing_disposition'
digest_return = keep('projector-final-four-module-r8-manager-digest-returns.json', {'pages': page_returns, 'actual_all_exit_zero': True})
dr = keep('projector-final-four-module-r8-manager-digest.json', digest)
pending_payload = keep('projector-final-four-module-r8-manager-pending-payload.json', {'recipient': 'MANAGER-G5'})
pending_argv = argv[:-3] + ['pending', '--payload-file', pending_payload['path']]
pending_actual = subprocess.run(pending_argv, capture_output=True, text=True)
pending_return = keep('projector-final-four-module-r8-manager-pending-return.json', {
    'command': pending_argv, 'exit_code': pending_actual.returncode,
    'stdout': pending_actual.stdout, 'stderr': pending_actual.stderr})
assert pending_actual.returncode == 0 and not pending_actual.stderr
pending = json.loads(pending_actual.stdout)
assert pending['remaining'] == 0 and not pending['requests']
reused = {(x['path'], x['sha256']): x for x in core['checked_refs']}
fresh = {}


def walk(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            key = (value['path'], value['sha256'])
            if key not in fresh and key not in reused:
                assert ref(value['path']) == value, value
                fresh[key] = value
        else:
            for item in value.values():
                walk(item)
    elif isinstance(value, list):
        for item in value:
            walk(item)


for value in [tr, t, terminal_ref, terminal, cr, sequence, comparison, admission_ref, admission, dr, digest, digest_return, page_returns, page_refs, pending_return, pending]:
    walk(value)
out = {'status': 'passed', 'task_revision': 1318, 'task_snapshot': t['owner']['admission'],
       'handoff': tr, 'result': t['result'], 'terminal': terminal_ref, 'core_inspection': cr,
       'core_actual_terminal': ref(BASE / 'projector-final-four-module-r8-core-inspection-terminal.json'),
       'final_RB_inspection': ref(BASE / 'projector-final-RB-four-module-round8-manager-inspection.json'),
       'senior_inspection': ref(BASE / 'projector-senior-four-module-r8-final-inspection.json'),
       'senior_assessment': ref(BASE / 'projector-senior-four-module-r8-final-manager-assessment.json'),
       'current_board_digest': dr, 'digest_actual_return': digest_return, 'pending_actual_return': pending_return, 'criteria': t['criteria'],
       'semantic_scope': 'Full sealed driver, actual result/positive record/both error tracebacks/temporal restorations/final positive and complete twelve-operation resource report were read. Exact current two identities and genuine separate scientific/nonvacuity review retain original scientific limits. Exact core reference coverage and counts are retained in the linked current inspection without a semantic/native rerun.',
       'terminal_scope': 'Actual final aggregate, temporal/memory/provenance records, full original producer returns and checkpoint child outputs are inspected before this conditional helper executes. Separately observed final writer exit and actual original native completion are attributed in the exact linked manager terminal observation.',
       'discussion_disposition': 'Same exact historical R4 timing item/version/source/targets as accepted R8 senior; deviation remains attributable with no new initial-independence claim. Final verification assessment uses the supported current verification after its actual event.',
       'reference_check': {'fresh_additional_refs': len(fresh), 'fresh_bytes': sum((ROOT / x['path']).stat().st_size for x in fresh.values()), 'reused_exact_core_refs': len(reused), 'core_inspection_sha256': cr['sha256'], 'mismatches': []},
       'checked_additional_refs': list(fresh.values()), 'manager_native_or_semantic_reruns': 0,
       'limitations': r['limits'], 'remaining_scope': t['full_scope']['remaining'],
       'memory_completion': 'No distinct new durable lesson from this successful exact current renewal. Original operational failures/corrections and pending proposals remain preserved; no shared memory publication or frozen-input mutation. Full Task completion checkpoint remains separate.'}
for key in ['core_actual_terminal', 'final_RB_inspection', 'senior_inspection', 'senior_assessment']:
    assert ref(out[key]['path']) == out[key]
assert state()['revision'] == 1318
p = keep('projector-final-four-module-r8-manager-inspection.json', out)
print(json.dumps({'inspection': p, 'terminal': terminal_ref, 'digest': dr,
                  'additional_refs': len(fresh), 'reused_core_refs': len(reused)}), flush=True)
