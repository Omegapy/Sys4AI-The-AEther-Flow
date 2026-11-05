"""Conditional exact saved-evidence inspection; never reruns a formal/native reader.

Invoke only after the actual result and owner driver terminal have been read.
The command argument is the exact inspected result SHA256. Native completion
and the final aggregate writer remain separate later observations.
"""
from team import *
from pathlib import Path

assert len(sys.argv) == 3 and all(len(x) == 64 for x in sys.argv[1:])
s = state()
assert s['revision'] == 1318 and s['orchestration']['writer'] == '/root/migration_manager_g5'
w = ROOT / 'Verification/aether-lean-typst-migration' / TASK / 'work/G5-PROJECTOR-IMPL'
dpath = w / 'round8-final'
rr = ref(dpath / 'result.json')
assert rr['sha256'] == sys.argv[1]
seen = {}


def walk(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            key = (value['path'], value['sha256'])
            if key not in seen:
                if Path(value['path']).is_absolute():
                    assert value == {'path': '/usr/bin/sandbox-exec', 'sha256': 'abc5bb136d6b5cce8fa85d789f78e3326c51ca60cae637b2064adfb67a1dcd9a'}, value
                    assert hashlib.sha256(Path(value['path']).read_bytes()).hexdigest() == value['sha256'], value
                else:
                    assert ref(value['path']) == value, value
                seen[key] = value
        else:
            for item in value.values():
                walk(item)
    elif isinstance(value, list):
        for item in value:
            walk(item)


def load(reference):
    walk(reference)
    value = json.loads((ROOT / reference['path']).read_bytes())
    walk(value)
    return value


d = load(rr)
assert d['round'] == 8 and d['task_revision'] == 1318
assert d['acceptance'] == 'G5-ACCEPTANCE-PROJECTOR-R8'
assert d['binding']['actor'] == '/root/migration_manager_g5/projector_impl'
assert [x['criterion'] for x in d['criteria']] == s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
assert all(x['status'] == 'supported' for x in d['criteria'])
assert (d['native_positive_runs_repeated'], d['new_native_operations'], d['current_campaign_native_operations']) == (0, 8, 12)
assert not d['forbidden_pure_entry_attempts'] and d['all_native_processes_terminal']
assert d['remaining_native_processes'] == [] and d['writes_stop_after_packet']
assert ref(dpath / 'finish-current.py')['sha256'] == sys.argv[2]
assert d['positive_stage']['sha256'] == '262eb63baade0046ab5a5a0751e114c45379dda3d46ab934899cf1f60b5e613c'
assert d['independent_scientific_review']['sha256'] == '718ca10abcc46cc5dfc7d16381bef530c9873f92022bbf9c1d23543b9e9ebe22'
assert d['independent_nonvacuity_review']['sha256'] == '17471571587a404ae7e386dd986cc5bea6263c19ceaa54f5afc3a4c8c755d9c4'
positive = load(d['positive_stage'])
publication = load(d['positive_publication'])
formal = load(d['positive_formal'])
final = load(d['final_positive_reopen'])
assert publication['record'] == d['positive_formal'] == final['result']['record']
assert publication['status'] == final['result']['status'] == 'current'
assert publication['native_runs_repeated'] == final['native_runs_repeated'] == 0
assert final['result']['axioms'] == ['Classical.choice', 'Quot.sound', 'propext']
assert formal['admission']['binding'] == d['binding']
assert formal['admission']['baseline'] == d['owner']['baseline']
assert formal['admission']['admission']['sha256'] == d['owner']['admission']['sha256']
assert formal['exports'] == positive['exports'] and formal['target'] == positive['target']
assert formal['scientific_review'] == [d['independent_scientific_review']]
assert formal['nonvacuity_review'] == [d['independent_nonvacuity_review']]
for key in ['independent_scientific_review', 'independent_nonvacuity_review']:
    leaf = load(d[key])
    assert leaf['owner']['binding']['actor'] == '/root/migration_manager_g5/projector_rb'
    assert leaf['decision'] == 'approved' and leaf['recovery_claim'] is False
    assert leaf['target'] == positive['target'] and leaf['exports'] == positive['exports']
    assert leaf['source_model'] == positive['source_model']

expected_errors = ['formal_unapproved_axiom', 'formal_dependency_semantics_changed']
expected_hashes = ['12df86bd0d255fb6d1b691da9b166c3fba06ea11fb13778eef0b625ffb0b3a0a',
                   '0dbd82c95433d012989402f091ee4b457d0f33c129a596f6c663ab4d6f558366']
negative_values = []
temporary_paths = []
for nr, error, source_hash, failed_gate in zip(d['negatives'], expected_errors, expected_hashes,
                                             ['axiom_audit', 'target_match']):
    negative = load(nr)
    negative_values.append(negative)
    assert negative['status'] == 'intended_negative_passed' and not negative['accepted']
    assert negative['source']['sha256'] == source_hash
    assert negative['all_native_processes_terminal']
    assert set(negative['runs']) == {'compile', 'export', 'trusted_lookup', 'replay'}
    mutation = load(negative['mutation'])
    temporary_paths.append(mutation['temporary_path'])
    assert mutation['snapshot'] == negative['source']
    assert mutation['mutated_temporary_sha256'] == source_hash
    assert mutation['observed_positive_before_sha256'] == positive['source']['sha256']
    assert mutation['canonical_positive'] == positive['source']
    semantic = load(negative['semantic'])
    rejection = load(negative['rejection'])
    attempt = load(rejection['rejected_attempt'])
    assert rejection['status'] == 'rejected' and not rejection['accepted']
    assert rejection['expected_error'] == rejection['observed_error'] == error
    assert rejection['reviews_are_positive_history_only']
    assert attempt[failed_gate]['state'] == 'failed'
    assert len(attempt['runs']) == 4
    assert {(x['path'], x['sha256']) for x in attempt['runs']} == {
        (x['path'], x['sha256']) for x in negative['runs'].values()}
    assert attempt['scientific_review'] == formal['scientific_review']
    assert attempt['nonvacuity_review'] == formal['nonvacuity_review']
    assert attempt['exports'] == negative['exports']
    assert semantic['candidate_export'] == negative['runs']['export']
    assert semantic['trusted_export'] == negative['runs']['trusted_lookup']
    if error == expected_errors[0]:
        assert semantic['comparison_error'] is None and semantic['changed_target_types'] == []
        assert 'sorryAx' in semantic['axioms'] and not semantic['axiom_policy_passed']
    else:
        assert semantic['comparison_error'] == error and semantic['axiom_policy_passed']
        assert semantic['changed_target_types'] == ['AEtherFlow.GRBenchmark.restProjector_idempotent']
    restoration = load(negative['restoration'])
    assert restoration['status'] == 'exact_restoration_verified' and restoration['byte_comparison']
    assert restoration['temporary_path'] == mutation['temporary_path']
    assert restoration['observed_before_sha256'] == source_hash
    assert restoration['immutable_variant'] == negative['source']
    assert restoration['restored_source']['sha256'] == positive['source']['sha256']
    for reference in negative['typed'].values():
        load(reference)
    for reference in negative['exports']:
        load(reference)

assert len(d['negatives']) == 2 and temporary_paths[0] == temporary_paths[1]
restoration = load(d['restoration_and_preservation'])
initial = load(restoration['initial'])
assert restoration['status'] == 'same_temporary_restored_between_and_after'
assert initial['temporary']['path'] == temporary_paths[0] == restoration['final_temporary']['path']
assert restoration['first_restoration'] == negative_values[0]['restoration']
assert restoration['second_restoration'] == negative_values[1]['restoration']
assert restoration['canonical_source'] == positive['source'] == d['installed_source']
assert d['final_temporary'] == restoration['final_temporary']
assert (ROOT / d['final_temporary']['path']).read_bytes() == (ROOT / positive['source']['path']).read_bytes()
assert not restoration['mismatches']
preserved = load(restoration['preservation'])
assert len(preserved['references']) == restoration['protected_reference_count']
assert len(preserved['prior_own_files']) == restoration['prior_own_file_count']

resources = load(d['resources'])
assert resources['profile']['sha256'] == '8984d585eaf3725d9da7b77a6faabba61f2ba5c363a3a4af81985e130ff96a01'
profile = load(resources['profile'])
assert profile['limits']['staging_output_bytes'] == 2000000000
assert profile['purpose'] == 'initial_qualification'
lineage = load(d['lineage'])
assert resources['status'] == 'actual_twelve_current_operations_fit_unchanged_limits'
assert resources['operation_count'] == len(lineage['actual_operations']) == 12
assert resources['operations']['positive'] == load(positive['resources'])['operations']
assert resources['operations']['incomplete-local'] == negative_values[0]['resources']
assert resources['operations']['changed-target'] == negative_values[1]['resources']
assert set(resources['operations']) == {'positive', 'incomplete-local', 'changed-target'}
for case, operations in resources['operations'].items():
    assert set(operations) == {'compile', 'export', 'trusted_lookup', 'replay'}
    for name, measurement in operations.items():
        execution = load(measurement['execution'])
        observed = load(measurement['observation'])
        assert execution['observation'] == measurement['observation']
        assert execution['profile'] == resources['profile'] and execution['qualification'] == resources['qualification']
        assert observed['status'] == 'passed' and observed['exit_code'] == 0 and observed['stop_reason'] is None
        assert observed['terminal_reaped'] and observed['descendants_terminal']
        assert not observed['descendant_inventory_unknown'] and observed['remaining_processes'] == observed['errors'] == []
        assert measurement['native_seconds'] == observed['elapsed_seconds']
        for key in ['peak_sampled_rss_bytes', 'peak_sampled_processes', 'peak_sampled_staging_bytes',
                    'terminal_reaped', 'descendants_terminal', 'remaining_processes', 'descendant_inventory_unknown']:
            assert measurement[key] == observed[key]
        assert measurement['diagnostics_bytes'] == {k: len(observed[k].encode()) for k in ['stdout', 'stderr']}
        rows = [x for x in lineage['actual_operations'] if x['case'] == case and x['operation'] == name]
        assert len(rows) == 1 and rows[0]['execution'] == measurement['execution']
        assert rows[0]['observation'] == measurement['observation'] and rows[0]['actual_originating_owner'] == execution['owner']
    for item in resources['headroom'][case].values():
        assert item['observed'] < item['bound']
        assert item['unused'] == item['bound'] - item['observed']
        assert item['unused_fraction'] == item['unused'] / item['bound']
assert len(lineage['pure_calls']) == 4
for index, reference in enumerate(lineage['pure_calls']):
    call = load(reference)
    invocation = load(call['invocation'])
    assert not call['forbidden_entry_attempts'] and call['native_and_process_entries_denied']
    if index in [0, 3]:
        assert call['error'] is None
        assert invocation['function'] == 'formal_check.' + ('publish_check' if index == 0 else 'validate_record')
    else:
        assert call['error']['type'] == 'RecordError' and call['error']['message'] == expected_errors[index - 1]
        assert invocation['function'] == 'formal_check.publish_check'
assert lineage['new_negative_results'] == d['negatives']
assert lineage['positive_review_refs'] == [d['independent_scientific_review'], d['independent_nonvacuity_review']]
assert lineage['native_operations_repeated_for_positive'] == 0
for reference in d['checkpoints']:
    checkpoint = load(reference)
    assert len(checkpoint['children']) == 3
    for child in checkpoint['children']:
        envelope = load(child)
        assert envelope['exit_code'] == 0 and not envelope['stderr']
        output = json.loads(envelope['stdout'])
        assert output['remaining'] == 0 and not output.get('items') and not output.get('requests')

out = {'status': 'passed_core_evidence_pending_separate_final_owner_terminal',
       'result': rr, 'driver': ref(dpath / 'finish-current.py'), 'criteria': d['criteria'],
       'positive_formal': d['positive_formal'], 'final_positive': d['final_positive_reopen'],
       'negative_results': d['negatives'], 'restoration': d['restoration_and_preservation'],
       'resources': d['resources'], 'lineage': d['lineage'],
       'scope': 'Saved exact current R8 evidence checked; real native and formal calls remain attributable to the original implementer. Manager launches no native or semantic validator. Positive review scope remains distinct from both rejected variants. Actual final driver terminal, aggregate, final writer and native completion are separately required.',
       'resource_limits': 'Twelve actual current operations: retained four positive plus eight new negative operations. Unchanged finite limits and measured workload headroom only; no future growth or aggregate kernel-quota claim.',
       'reference_check': {'distinct_refs': len(seen), 'bytes': sum((ROOT / r['path']).stat().st_size for r in seen.values()), 'mismatches': []},
       'checked_refs': list(seen.values()), 'manager_native_or_semantic_reruns': 0,
       'remaining': 'Actual final aggregate/writer/native reconciliation and canonical original009 verification; all later original full scope remains.'}
p = BASE / 'projector-final-four-module-r8-core-inspection.json'
with p.open('x') as stream:
    json.dump(out, stream, indent=2)
    stream.write('\n')
print(json.dumps({'inspection': ref(p), 'refs': len(seen)}), flush=True)
