"""Authenticate the current independent owner and release the disjoint import renewal."""

from datetime import datetime, timezone
import argparse
import json
import subprocess

from formal_check import _trusted_references
from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER, exact, load
from release_ordered_projector_review_and_decomposition import manager_board
from source_records import admitted_scope, reference, retained_scope, task_record
from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref, state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('preparation_revision', type=int)
    parser.add_argument('admission_path')
    parser.add_argument('admission_sha256')
    parser.add_argument('terminal_path')
    parser.add_argument('terminal_sha256')
    parser.add_argument('session')
    args = parser.parse_args()
    revision = args.preparation_revision + 4
    prep = load(ref(MANAGER / FOLDER / f'foundations-decomposition-independent-import-prepared-r{args.preparation_revision}.json'))
    contract, packet = map(load, (prep['contract'], prep['packet']))
    task, task_ref = state(), ref(TASK)
    assert task['revision'] == revision and task['status'] == 'open'
    owner = task['orchestration']['assignments'][contract['assignment_id']]
    assert owner['state'] == 'active' and owner['native_id'] == contract['expected_native_id']
    assert owner['fit'] == contract['fit'] and owner['context'] == prep['context'] and owner['role_reads']
    assert task['orchestration']['subtasks'][contract['subtask_id']]['round'] == contract['round'] == 5

    work = ROOT / contract['work']
    admission = exact(args.admission_path, args.admission_sha256)
    terminal = exact(args.terminal_path, args.terminal_sha256)
    assert all((ROOT / item['path']).is_relative_to(work) for item in (admission, terminal))
    report, stop = map(load, (admission, terminal))
    assert report['task'] == task_ref and report['revision'] == revision
    assert report['contract'] == prep['contract'] and report['ordered_context'] == prep['context']
    assert report['role_reads'] == owner['role_reads'] and report['native_thread'] == contract['expected_thread_id']
    assert report['substantive_operations_started'] == report['candidate_body_reads'] == 0
    binding = report['binding']
    assert binding == {'task_path': task_ref['path'], 'assignment': owner['assignment_id'],
                       'actor': owner['native_id'], 'execution': task['orchestration']['execution_id'], 'generation': 6}
    retained = report['exact_retained_admission']
    assert read(retained) == read(task_ref)
    assert admitted_scope(binding) == retained_scope(binding, retained) == work
    assert task_record(binding, retained) == task

    reads = contract['read_grants']
    operative_keys = ('originating_RestSpace_compile', 'shared_RestProjectorModel_compile',
                      'existing_witness_compile', 'existing_witness_export', 'existing_witness_replay')
    operative = _trusted_references([packet[key] for key in operative_keys], reads)
    assert report['known_operative_reference_count'] == prep['known_operative_ref_count'] == len(operative) == 199
    protected = contract['protected_prior_trusted_refs']
    assert protected == packet['protected_exact_prior_refs_in_this_work_root']
    assert report['protected_prior_ref_count'] == prep['prior_protected_ref_count'] == len(protected) == 140
    for item in protected:
        reference(item, reads)
    assert report['native_limits'] == packet['native_limits']
    assert (packet['native_limits']['observed_rss_bytes'], packet['native_limits']['total_seconds']) == (8589934592, 300)
    assert report['current_import_modules_in_order'] == ['AEtherFlow.GRBenchmark.RestSpace', 'AEtherFlow.GRBenchmark.RestProjectorModel']
    assert stop['exit'] == 0 and stop['reaped'] and not stop['process_group_remaining']
    assert stop['pid'] == stop['pgid'] == report['writer_pid']
    observed = subprocess.run(['/bin/ps', '-p', str(stop['pid']), '-o', 'pid=,ppid=,stat=,comm='],
                              capture_output=True, text=True, timeout=10)
    assert observed.returncode == 1 and not observed.stdout and not observed.stderr
    ready = load(ref(MANAGER / FOLDER / f'ordered-projector-public-and-decomposition-decomposition-ready-r{revision-2}.json'))
    actual = None
    for row, digest in log_rows(contract['expected_thread_id']):
        payload = row.get('payload', {})
        item = payload.get('item', {})
        if payload.get('type') == 'item_completed' and item.get('process_id') == args.session:
            assert item['type'] == 'CommandExecution' and item['exit_code'] == 0
            assert payload['turn_id'] == ready['actual_native_ready']['turn_id']
            actual = {'id': item['id'], 'session': item['process_id'], 'exit': 0, 'sha256': digest}
    assert actual
    for name in ('before_start', 'before_shared_interface'):
        views = report['collaboration'][name]
        assert set(views) == {'unread', 'eligible'}
        for item in views.values():
            receipt = load(item)
            assert receipt['exit'] == 0 and not receipt['stderr']
            output = json.loads(receipt['stdout'])
            assert output['total'] == output['remaining'] == 0 and not output['items']
    health = load(report['collaboration_health'])
    assert health['exit'] == 0 and json.loads(health['stdout'])['enabled']
    board = manager_board(binding, contract['policy'], contract['subtask_id'], None)
    reference(packet['original_comparison'], reads)
    assert ref(TASK) == task_ref

    directory = (ROOT / contract['release_directory']).relative_to(MANAGER)
    phase = f'decomposition-independent-import-r{revision}'
    checked = keep(str(directory / f'{phase}-manager-admission.json'), encoded({
        'status': 'passed_exact_current_independent_Decomposition_import_admission',
        'at': datetime.now(timezone.utc).isoformat(), 'task': task_ref, 'revision': revision,
        'actual_admission': admission, 'admission_terminal': terminal, 'actual_native_terminal': actual,
        'retained_current_admission': retained, 'manager_collaboration': board,
        'operative_reference_count': len(operative), 'protected_prior_ref_count': len(protected),
        'substantive_operations_started': 0, 'material_threads': [],
    }))
    release = keep(str(directory / f'{phase}.json'), encoded({
        **packet, 'status': 'released_exact_independent_Decomposition_import_renewal',
        'at': datetime.now(timezone.utc).isoformat(), 'task': task_ref, 'revision': revision,
        'binding': binding, 'contract': prep['contract'], 'packet': prep['packet'],
        'baseline': contract['baseline'], 'policy': contract['policy'], 'actual_admission': admission,
        'actual_admission_terminal': terminal, 'retained_admission': retained, 'manager_admission': checked,
        'read_grants': reads, 'writes': contract['writes'], 'work_scope': contract['work'],
        'new_work_directory': f'{contract["work"]}/{phase}',
        'native_tag_prefix': f'foundations-g6-r{revision}-decomposition-import-',
        'stopping_condition': 'Retain the exact current compile, carrier export and comparison, preserve the unchanged witness, and return after owned processes have stopped.',
    }))
    print(json.dumps({'release': release, 'manager_admission': checked}), flush=True)


if __name__ == '__main__':
    main()
