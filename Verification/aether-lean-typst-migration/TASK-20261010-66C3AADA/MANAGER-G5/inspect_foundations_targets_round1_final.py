"""Bounded final identity/terminal reconciliation; no scientific/native replay."""
from operate import *
import datetime
import time

W = BASE.parent / 'work/G5-FOUNDATIONS-TARGETS/round1'
FINAL = W / 'final-handoff-v1'
started = time.monotonic()
references = {}


def add(reference):
    assert isinstance(reference['path'], str)
    key = (reference['path'], reference['sha256'])
    if key not in references:
        references[key] = {k: reference[k] for k in ('path', 'sha256')}


def walk(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
            add(value)
        for item in value.values():
            walk(item)
    elif isinstance(value, list):
        for item in value:
            walk(item)


def read(reference):
    add(reference)
    path = ROOT / reference['path']
    assert ref(path) == {k: reference[k] for k in ('path', 'sha256')}
    return json.loads(path.read_bytes())


def known(path, digest):
    reference = {'path': str(path.relative_to(ROOT)), 'sha256': digest}
    return reference, read(reference)


s = state()
assert s['revision'] == 1416 and s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5 and s['orchestration']['stage'] == 'active'
a = s['orchestration']['assignments']['G5-FOUNDATIONS-TARGETS']
assert a['state'] == 'active' and a['native_id'] == '/root/migration_manager_g5/foundations_targets'
task_ref = ref(TASKDIR / 'task.json')
result_ref, result = known(FINAL / 'result.json', 'f09d491aef6fd7d140c1ea3b813c90913033ad19c5e5224b7634d3473abc3e5e')
terminal_ref, terminal = known(FINAL / 'terminal-v2.json', 'f3a00fc0b068396b2664a484677b466748aba54b59934cb9b39c801f8b5df93c')
assert terminal['result'] == result_ref and terminal['actual_writer_tool']['exit_code'] == 0
assert terminal['checked_final_direct_references'] == len(terminal['checked_references']) == 18
assert terminal['known_live_owned_helpers'] == [] and terminal['mismatches'] == []
assert result['current_task'] == terminal['current_task'] == task_ref
assert result['known_live_other_owned_helpers'] == []
assert result['canonical_or_shared_source_writes'] == 0
baseline = s['orchestration']['subtasks']['FOUNDATIONS-TARGETS']['baseline']
assert [row['criterion'] for row in result['criteria']] == baseline['criteria']
assert all(row['status'] == 'satisfied_at_contracted_preparation_scope_with_explicit_limits'
           for row in result['criteria'])
walk(result)
walk(terminal)
for reference in a['context']:
    add(reference)

preservation = read(result['preservation'])
input_rows = [row for shard in preservation['shards'] for row in read(shard)['references']]
assert len(input_rows) == preservation['checked_refs'] == 222
assert sum(row['bytes'] for row in input_rows) == preservation['checked_bytes'] == 7382076
assert preservation['mismatches'] == []
for row in input_rows:
    add(row)
    assert (ROOT / row['path']).stat().st_size == row['bytes']

inventory = read(result['file_inventory'])
worker_rows = [row for shard in inventory['shards'] for row in read(shard)['files']]
assert len(worker_rows) == inventory['files'] == 245
assert sum(row['bytes'] for row in worker_rows) == inventory['bytes']
for row in worker_rows:
    add(row)
    assert (ROOT / row['path']).stat().st_size == row['bytes']

assembly = read(result['eligible_assembly'])
walk(assembly)
closure_check = read(result['actual_assembly_check'])
assert closure_check['assembly'] == result['eligible_assembly']
assert closure_check['native_calls'] == 0 and not closure_check['prospective_canonical_path_overlap']
assert closure_check['existing_depth_count_parsed_json_limits_retained'] == {
    'depth': 32, 'references': 10000, 'parsed_json_bytes': 8388608,
}
closure = [row for shard in closure_check['complete_closure_shards']
           for row in read(shard)['references']]
assert len(closure) == closure_check['closure_count'] == 303
for reference in closure:
    add(reference)

applicability = read(result['registry_applicability'])
assert applicability['current_eligible_assembly'] == result['eligible_assembly']
assert applicability['eligible_components'] == 2 and applicability['current_refused_components'] == 2
assert applicability['later_stages'] == 7
assert applicability['no_automatic_cap_change_or_all_component_pass_gate']
walk(applicability)
registry = read(result['registry'])
for key in ('donor_shards', 'claim_shards', 'qualification_shards'):
    for reference in registry[key]:
        add(reference)
prior_components = read(registry['component_stages'])['components']
prior_by_id = {row['component']: row for row in prior_components}
assembly_by_id = {row['component']: row for row in assembly['components']}
for row in applicability['components']:
    for key in ('accepted_specification', 'required_accepted_predecessors', 'selected_donors', 'individual_claims'):
        assert row[key] == prior_by_id[row['component']][key]
    if 'assembly_component' in row:
        assert row['assembly_component'] == assembly_by_id[row['component']]

terminals = read(result['terminal_evidence'])
assert terminals['new_native_calls_in_this_round'] == len(terminals['native_operations']) == 12
assert terminals['native_successes'] == 11 and terminals['native_refusals'] == 1
assert terminals['strict_reader_calls'] == 5 and terminals['strict_successes'] == 4
assert terminals['strict_refusals'] == 1 and terminals['known_live_owned_sessions'] == []
assert terminals['current_exact_pid_observation']['all_absent']
for row in terminals['outer_helpers']:
    add(row['record'])
    assert row['actual_outer_exit_code'] == (1 if 'strict-reader-v1-signature/failure.json' in row['record']['path'] else 0)
for row in terminals['native_operations']:
    execution = read(row['execution'])
    observation = read(row['observation'])
    assert execution['observation'] == row['observation']
    assert execution['phase'] == row['phase']
    for key in ('exit_code', 'stop_reason', 'terminal_reaped', 'descendants_terminal',
                'descendant_inventory_unknown', 'remaining_processes', 'elapsed_seconds',
                'peak_sampled_rss_bytes', 'peak_sampled_staging_bytes', 'peak_sampled_processes'):
        assert observation[key] == row[key]
    assert row['terminal_reaped'] and row['descendants_terminal']
    assert not row['descendant_inventory_unknown'] and not row['remaining_processes']
    if row['exit_code']:
        assert row['component'] == 'arena' and row['phase'] == 'export'
        assert row['exit_code'] == -9 and row['stop_reason'] == 'memory_limit'
    else:
        assert observation['status'] == 'passed' and not observation['errors']
    walk(execution)
    walk(observation)
    if row['output']:
        output = {k: row['output'][k] for k in ('path', 'sha256')}
        assert execution['output'] == output
        assert (ROOT / output['path']).stat().st_size == row['output']['current_bytes']
        add(output)

checkpoint = read(result['final_checkpoint'])
assert checkpoint['exit_code'] == 0 and checkpoint['task'] == task_ref
assert checkpoint['messages'] == checkpoint['pending_requests'] == 0
for reference in checkpoint['checkpoint_files']:
    value = read(reference)
    if reference['path'].endswith('-execution.json'):
        assert value['exit_code'] == 0 and value['child_joined']
        payload = json.loads(value['stdout'])
    else:
        payload = value
    assert payload.get('remaining', 0) == 0
    assert payload.get('items', []) == [] and payload.get('requests', []) == []

lineage = read(result['witness_reader_lineage'])
assert not lineage['decomposition_v1_run_performed'] and lineage['decomposition_v1_failure'] is None
walk(lineage)
for reference in [result['read_coverage'], result['learning_proposal']]:
    walk(read(reference))

for path in preservation['all15_proposed_homes_still_absent']:
    assert not (ROOT / path).exists()
assert len(preservation['all15_proposed_homes_still_absent']) == 15

checked = []
for (path, expected_hash), reference in sorted(references.items()):
    p = ROOT / path
    assert p.is_file() and not p.is_symlink(), path
    h = hashlib.sha256()
    length = 0
    with p.open('rb') as stream:
        while block := stream.read(1 << 20):
            h.update(block)
            length += len(block)
    assert h.hexdigest() == expected_hash, path
    checked.append(dict(reference, bytes=length))
assert ref(TASKDIR / 'task.json') == task_ref

native_receipt = {
    'tool': 'collaboration.list_agents',
    'result': {'agents': [{'agent_name': '/root/migration_manager_g5/foundations_targets',
                          'agent_status': 'completed'}]},
}
observation_path = BASE / 'foundations-target-r1-native-completion-observation.json'
with observation_path.open('x') as stream:
    json.dump({'native_receipt': native_receipt, 'source': 'Actual manager narrow list_agents after the native final.',
               'final_writer': {'chunk': '550df5', 'exit_code': 0, 'pid': 85398},
               'receipt_writer': {'chunk': '270d4a', 'exit_code': 0, 'pid': 85463},
               'terminal': terminal_ref, 'result': result_ref,
               'no_owned_live_handles_reported': True}, stream, indent=2)
    stream.write('\n')

dispositions = [
    'Signature v1 proof-support imports restored in v2 with unchanged nonimport source bytes; earlier v1 remains preserved.',
    'Decomposition imports bind actual accepted RestSpace compilation and its independent shared-model import; no candidate/template object substitution.',
    'Finite donor query frontiers supply names only; fresh complete exports and strict readers establish current usable rows for Logic/Decomposition.',
    'Definition statement targets and theorem-only proof targets remain separate; actual manager decisions are still pending.',
    'Later same-implementer stages require genuinely independent target-owned accepted-predecessor support records and closed canonical write subsets.',
    'Arena native memory refusal and Signature strict line refusal remain individual evidence/applicability obligations, not mathematical obstructions or automatic cap-change authority.',
    'Witness reader v2 was prepared before the sole Decomposition invocation; Logic v1 is not retrospectively relabeled or replayed.',
    'Final terminal v2 corrects only the direct-reference count from 19 to 18; original receipt and successful writer evidence remain preserved.',
]
inspection = {
    'status': 'passed_exact_target_preparation_pending_manager_adoption',
    'task_revision': 1416, 'task': task_ref, 'assignment_id': 'G5-FOUNDATIONS-TARGETS',
    'assignment_baseline': a['baseline'], 'assignment_context': a['context'],
    'result': result_ref, 'terminal': terminal_ref, 'assembly': result['eligible_assembly'],
    'closure_check': result['actual_assembly_check'], 'eligible_components': ['logic', 'decomposition'],
    'current_inputs_preserved': True, 'environment_and_closure_checks_passed': True,
    'all_owned_handles_closed': True, 'native_completed': True, 'final_writer_exit_code': 0,
    'native_observation': ref(observation_path), 'criteria': result['criteria'],
    'counts': result['counts'], 'references_checked': len(checked),
    'reference_bytes': sum(row['bytes'] for row in checked), 'checked': checked,
    'manager_dispositions': dispositions,
    'retained_manager_inspections': [
        ref(BASE / 'foundations-target-r1-first-layer-source-comparison-v1.json'),
        ref(BASE / 'foundations-target-r1-registry-v1-copy-inspection.json'),
        ref(BASE / 'foundations-target-r1-first-layer-v2-preparation-inspection.json'),
        ref(BASE / 'foundations-target-r1-first-layer-compile-inspection.json'),
    ],
    'manual_read_coverage': [
        'Full exact template and witness sources, five donor sources, builders/drivers and exact narrow source deltas were read during execution.',
        'Full result, guide, terminal v1/v2, strict results/refusal, all terminal rows, read-coverage and learning proposal read at final handoff.',
        'Registry applicability outer/new fields fully read; copied accepted specification/claims/donor/predecessor fields and assembly components exactly compared to already inspected immutable records.',
    ],
    'learning_disposition': 'Retain the bounded proposal for normal deduplication/owner routing; no shared/global memory publication or injection into current frozen scientific inputs.',
    'not_claimed': ['No manager target approval yet.', 'No integrated theorem/scientific/nonvacuity acceptance.',
                    'No completion of original 015 or later full-plan scope.',
                    'No new whole-runtime traversal, strict-reader replay or native operation by this inspection.'],
    'seconds': time.monotonic() - started, 'source': ref(pathlib.Path(__file__)),
    'created_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
}
destination = BASE / 'foundations-target-r1-final-manager-inspection.json'
with destination.open('x') as stream:
    json.dump(inspection, stream, indent=2)
    stream.write('\n')
print(json.dumps({'inspection': ref(destination), 'native_observation': ref(observation_path),
                  'references': len(checked), 'bytes': inspection['reference_bytes'],
                  'seconds': inspection['seconds']}), flush=True)
