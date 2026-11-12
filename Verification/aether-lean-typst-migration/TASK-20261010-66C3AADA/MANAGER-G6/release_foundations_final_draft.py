"""Bind the exact stopped public outcome to the existing author's draft release."""

from datetime import datetime, timezone
import json
import subprocess
import sys

import records_v2 as records
from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER, LIMITS, NATIVE, ORIGIN, THREAD, exact, load
from source_records import reference
from task_operations import MANAGER, ROOT, TASK, encoded, keep, ref, state


def release_draft(revision, terminal_ref, session):
    task, head = state(), ref(TASK)
    assert task['revision'] == revision and task['status'] == 'open'
    assignment = task['orchestration']['assignments'][ORIGIN]
    assert assignment['state'] == 'active' and assignment['native_id'] == NATIVE
    contract = load(assignment['context'][-1])
    assert assignment['fit'] == contract['fit'] and contract['work_phase'] == 'exact_originating_Decomposition_public_then_dependent_draft'
    public_path, _, draft_path = contract['release_paths']
    public_ref = ref(public_path)
    public = load(public_ref)
    assert public['task'] == head and public['status'] == 'released_exact_originating_Decomposition_public_operation'
    assert public['python_limits'] == LIMITS and public['pending_dependent_draft_path'] == draft_path
    draft = load(public['manuscript_inputs'])
    directory = ROOT / public['new_work_directory']
    assert ROOT / terminal_ref['path'] == directory / 'public-writer-terminal.json'
    terminal = load(terminal_ref)
    assert terminal['task'] == head and terminal['release'] == public_ref
    assert terminal['reaped'] and not terminal['process_group_remaining'] and terminal['diagnostics_within_bound']
    assert terminal['diagnostic_bytes'] <= LIMITS['diagnostic_bytes']
    launch = load(terminal['launch'])
    operation_ref = ref(directory / 'operation.json')
    operation = load(operation_ref)
    assert operation['task'] == launch['task'] == head and operation['release'] == launch['release'] == public_ref
    assert operation['entry_point'] == 'formal_check.publish_check' and operation['limits'] == launch['limits'] == LIMITS
    assert operation['ordered_theorem_names'] == public['ordered_theorem_names']
    assert operation['writer_pid'] == terminal['pid'] == terminal['pgid'] == launch['pid'] == launch['pgid']
    assert terminal['supervisor_pid'] == launch['supervisor_pid']
    ready = load(ref(MANAGER / FOLDER / f'foundations-decomposition-public-and-draft-ready-r{revision-1}.json'))['actual_native_ready']
    actual = None
    for row, digest in log_rows(THREAD):
        p = row.get('payload', {}); i = p.get('item', {})
        if p.get('type') == 'item_completed' and i.get('process_id') == session:
            assert p['turn_id'] == ready['turn_id'] and i['type'] == 'CommandExecution'
            actual = {'session': session, 'id': i['id'], 'exit': i['exit_code'], 'sha256': digest}
    assert actual
    pids = {terminal['pid'], terminal['supervisor_pid']}
    proc = subprocess.run(['/bin/ps', '-axo', 'pid=,pgid=,stat='], capture_output=True, text=True, check=True, timeout=10)
    assert not proc.stderr and not any(int(row.split()[0]) in pids or int(row.split()[1]) in pids
                                      for row in proc.stdout.splitlines() if row.split())
    for item in [*public['source_preimages'], draft['entrypoint_preimage']]:
        reference(item, contract['reads'])

    outcome = {'operation': operation_ref, 'terminal': terminal_ref, 'actual_command_terminal': actual,
               'all_public_processes_stopped': True, 'target': public['target'],
               'exact_theorem_exports': public['theorem_exports'], 'public_calls': 1}
    if terminal['actual_return_receipt']:
        receipt = load(terminal['actual_return_receipt'])
        assert receipt['task'] == head and receipt['release'] == public_ref and receipt['operation'] == operation_ref
        assert receipt['actual_public_call_count'] == 1 and receipt['writer_pid'] == terminal['pid']
        assert 0 < receipt['seconds_to_return'] < LIMITS['total_seconds'] and 0 < receipt['peak_rss_bytes'] <= LIMITS['memory_bytes']
        proof = receipt['actual_return']
        leaf = records.leaf(proof, 'formal_check')
        assert leaf == load(operation['input']) and leaf['target'] == public['target']
        assert leaf['exports'] == public['theorem_exports'] and leaf['input_closure'] == public['input_closure']
        assert leaf['scientific_review'] == [public['scientific_review']] and leaf['nonvacuity_review'] == [public['nonvacuity_review']]
        outcome.update(status='publicly_checked_four_exact_theorems', formal_record=proof,
                       actual_return_receipt=terminal['actual_return_receipt'], bounded_refusal=None,
                       seconds=receipt['seconds_to_return'], peak_rss_bytes=receipt['peak_rss_bytes'])
    else:
        assert terminal['exit'] != 0 and not terminal['result'] and actual['exit'] != 0
        failure = load(terminal['failure']) if terminal['failure'] else None
        if failure:
            assert failure['task'] == head and failure['release'] == public_ref and failure['operation'] == operation_ref
            assert failure['phase'] == 'actual_installed_public_call' and failure['public_call_started']
            assert failure['actual_public_return_before_failure'] is None and not failure['actual_return_receipt']
        detail = failure['detail'] if failure else ''
        assert terminal['deadline_expired'] or detail in {'wall limit of 300 seconds', '8 GiB RSS limit'}
        retained = ROOT / public['work_scope'] / ('native-' + public['theorem_public_tag']) / 'formal-check.json'
        partial = ref(retained) if retained.is_file() else None
        if failure:
            assert failure['retained_attempt'] == partial
        arguments = [
            'Expand the ordered projection and cancel the temporal coefficient against its opposite using total real division.',
            'The image is orthogonal under the positive normalization premises. An orthogonal vector is its own projected preimage.',
            'With vanishing ordered contraction, the correction is zero and projection fixes the vector under total real division.',
            'Apply the ordered contraction to the equal decompositions. The nonzero normalized temporal factor makes the coefficients equal, after which the spatial terms agree.',
        ]
        outcome.update(status='four_individually_unresolved_public_acceptance_obligations', formal_record=None,
                       actual_return_receipt=None, bounded_refusal=terminal['failure'] or terminal_ref,
                       bounded_reason=detail or 'The installed public operation reached its selected 300-second wall limit.',
                       retained_unaccepted_record=partial, seconds=terminal['elapsed_seconds'],
                       individual_obligations=[{'declaration': name, 'exact_typed_export': exported, 'retained_argument': argument,
                                                'open_gate': 'A current completed installed formal public acceptance with the exact reviewed Lean dependency closure.'}
                                               for name, exported, argument in zip(public['ordered_theorem_names'], public['theorem_exports'], arguments, strict=True)])
    assert ref(TASK) == head
    now = datetime.now(timezone.utc).isoformat()
    inspected = keep(f'{FOLDER}/foundations-decomposition-public-outcome-r{revision}.json', encoded({
        **outcome, 'at': now, 'task': head, 'release': public_ref, 'source_preimages': public['source_preimages'],
        'observed_processes_absent': sorted(pids), 'typst_preimage': draft['entrypoint_preimage'],
    }))
    release = keep(str((ROOT / draft_path).relative_to(MANAGER)), encoded({
        **{key: value for key, value in draft.items() if key != 'observed_task'},
        'status': 'released_exact_outcome_bound_foundations_draft', 'at': now, 'task': head, 'revision': revision,
        'binding': public['binding'], 'contract': public['contract'], 'public_release': public_ref,
        'baseline': public['baseline'], 'policy': public['policy'], 'acceptance': public['acceptance'],
        'decomposition_disposition': outcome,
        'mapped_scientific_review': public['scientific_review'], 'mapped_nonvacuity_review': public['nonvacuity_review'],
        'read_grants': contract['reads'], 'writes': contract['writes'], 'work_scope': contract['work'],
        'new_work_directory': f'{contract["work"]}/foundations-final-draft-r{revision}',
        'operations': 'Preserve the preimage, update the exact Typst entrypoint and sidecar, run the installed native draft build once, and return the stopped current handoff.',
    }))
    print(json.dumps({'release': release, 'public_outcome': inspected, 'status': outcome['status']}), flush=True)


if __name__ == '__main__':
    release_draft(int(sys.argv[1]), exact(*sys.argv[2:4]), sys.argv[4])
