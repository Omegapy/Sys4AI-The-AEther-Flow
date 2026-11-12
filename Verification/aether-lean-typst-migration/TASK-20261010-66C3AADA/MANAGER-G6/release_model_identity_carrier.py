"""Verify actual admitted and stopped ModelIdentity preparation and release the carrier."""

from datetime import datetime, timezone
import json
import subprocess

from inspect_foundations_public_proof import log_rows
from source_records import admitted_scope, retained_scope, task_record
from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref, state


def load(reference):
    return json.loads(read(reference))


def main():
    folder = MANAGER / 'native-proof-memory-r1697'
    prep = load(ref(folder / 'foundations-model-identity-carrier-prepared-r1753.json'))
    contract_ref = prep['contract']
    assert contract_ref['sha256'] == 'a2c178464aa2868d2abda45358a38d6d0e4f853c8e3297d5978990da6e2192e2'
    contract = load(contract_ref)
    packet = load(contract['packet'])
    task_ref = ref(TASK)
    assert task_ref['sha256'] == '5de9c8cd2a75fd4608e242e4a7dd09ae9c213a5bf9b3d390f830b04e33c65b9d'
    task = state()
    assignment = task['orchestration']['assignments'][contract['assignment_id']]
    assert task['revision'] == 1755 and assignment['state'] == 'active' and assignment['context'] == prep['context']
    assert assignment['fit'] == contract['fit'] and assignment['role_reads'] and assignment['native_id'] == prep['native']

    here = ROOT / contract['new_attempt_workspace'] / 'admission'
    admission_ref = ref(here / 'admission-ready.json')
    stopped_ref = ref(here / 'admission-stopped.json')
    assert admission_ref['sha256'] == 'd170d41b9f3b11ef732f5fb2c6e576706f89ecad9ae66096d6b574ec5b20fb33'
    assert stopped_ref['sha256'] == 'a8ac56025dcdb4ce3b166932ae6c7814ea955e84bd7b87352230be3a24e7aeab'
    admission, stopped = load(admission_ref), load(stopped_ref)
    assert stopped['admission'] == admission_ref and admission['status'] == 'exact_current_and_retained_carrier_admission'
    assert (admission['task'], admission['revision'], admission['contract'], admission['context']) == (task_ref, 1755, contract_ref, prep['context'])
    assert admission['candidate_body_reads'] == admission['compiler_calls'] == admission['proof_calls'] == stopped['compiler_jobs_started'] == 0
    assert admission['dependency_projection'] == packet['expected_row_projection']
    assert admission['independent_logic_selection'] == contract['selected_Logic']
    assert admission['retained_task']['sha256'] == task_ref['sha256'] and read(admission['retained_task']) == read(task_ref)
    assert admission['actual_native']['thread_id'] == contract['expected_thread_id']
    assert (admission['actual_native']['model'], admission['actual_native']['effort']) == ('gpt-6.1-sol', 'max')
    assert len(admission['boundary_checks']) == 8 and len(admission['import_runs']) == 4 and len(admission['previous_preserved_refs']) == 37
    for item in [admission['native_profile'], admission['boundary'], admission['import_qualification'],
                 *admission['boundary_checks'].values(), *admission['import_runs'].values(), *admission['previous_preserved_refs']]:
        read(item)
    limits = admission['numeric_native_limits']
    assert limits == {'diagnostic_bytes': 65536, 'observed_processes': 16, 'observed_rss_bytes': 8589934592,
                      'staging_entries': 4096, 'staging_output_bytes': 2000000000, 'total_seconds': 300}
    binding = admission['binding']
    assert binding['assignment'] == contract['assignment_id'] and binding['actor'] == prep['native']
    current_scope = admitted_scope(binding)
    assert str(current_scope) == admission['current_scope'] == admission['retained_scope']
    assert retained_scope(binding, admission['retained_task']) == current_scope == ROOT / contract['work']
    assert task_record(binding, admission['retained_task']) == task
    assert stopped['actual_admission_tool'] == {'session': 60603, 'chunk': '523fb0', 'exit_code': 0, 'pid': admission['pid']}
    actual = {}
    call_ids = {'exec-dea9c7fb-7b0a-4aaa-94dd-a0efef90897e', 'exec-68df493d-6edf-4795-a233-28fab455745d'}
    for row, sha in log_rows(contract['expected_thread_id']):
        payload = row.get('payload', {})
        item = payload.get('item', {})
        if payload.get('type') == 'item_completed' and item.get('id') in call_ids:
            assert item['type'] == 'CommandExecution' and item['exit_code'] == 0
            actual[item['id']] = {'sha256': sha, 'session': item['process_id'], 'exit': item['exit_code']}
    assert set(actual) == call_ids and actual['exec-dea9c7fb-7b0a-4aaa-94dd-a0efef90897e']['session'] == '60603'
    assert stopped['ps'] == {'exit_code': 1, 'rows': []}
    pids = set()
    for key, row in admission['collaboration'].items():
        result = load(row['output'])
        command = load(row['command'])
        assert command['exit_code'] == 0 and command['waited'] and command['output'] == row['output']
        pids.add(command['pid'])
        if key == 'health':
            assert result['enabled'] and result['owner_profile'] == 'current'
        else:
            assert result['remaining'] == result['total'] == row['total'] == 0 and result['checkpoint'] == row['checkpoint']
    assert pids == set(stopped['reaped_collaboration_pids'])
    pids.add(admission['pid'])
    ps = subprocess.run(['/bin/ps', '-p', ','.join(map(str, sorted(pids))), '-o', 'pid=,ppid=,stat=,comm='],
                        capture_output=True, text=True)
    assert ps.returncode == 1 and not ps.stdout.strip() and not ps.stderr
    board_ref = ref(folder / 'foundations-model-identity-carrier-manager-board-r1755.json')
    assert board_ref['sha256'] == 'ca15fe2036e9e2420a87b3a46c76a7a91140f5949e4c45560505ca412650d41d'
    manager_board = load(board_ref)
    assert manager_board['task'] == task_ref and not manager_board['material_threads']
    ready_ref = ref(folder / 'foundations-model-identity-carrier-ready-r1754.json')
    assert load(ready_ref)['direct_native_observation']['turn_id'] == admission['actual_native']['turn_id']
    release_dir = (ROOT / contract['release_directory']).relative_to(MANAGER)
    manager_admission = keep(str(release_dir / 'model-identity-carrier-manager-admission-r1755.json'), encoded({
        'status': 'passed_exact_current_independent_carrier_admission', 'at': datetime.now(timezone.utc).isoformat(),
        'task': task_ref, 'contract': contract_ref, 'native_ready': ready_ref, 'actual_admission': admission_ref,
        'actual_admission_terminal': stopped_ref, 'direct_native_evidence': actual,
        'observed_stopped_pids': sorted(pids), 'retained_task': admission['retained_task'],
        'manager_board': board_ref, 'qualified_limits': limits,
        'manager_reader_correction': 'The first read used returncode rather than the actual exit_code in the command receipt and stopped before writing or releasing. The exact corrected inspection uses exit_code and waited.',
    }))
    native_prefix = f"{contract['work']}/native-model-identity-carrier-r1755-"
    standard_admission = f"{contract['work']}/formal-admission-{task_ref['sha256']}.json"
    assert not any(current_scope.glob('native-model-identity-carrier-r1755-*'))
    if (ROOT / standard_admission).exists():
        assert ref(standard_admission)['sha256'] == task_ref['sha256']
    logic = load(contract['selected_Logic'])
    release = {
        'status': 'released_exact_independent_ModelIdentity_dependent_carrier', 'at': datetime.now(timezone.utc).isoformat(),
        'task': task_ref, 'revision': 1755, 'binding': binding, 'baseline': contract['baseline'], 'policy': contract['policy'],
        'contract': contract_ref, 'packet': contract['packet'], 'new_attempt_workspace': contract['new_attempt_workspace'],
        'standard_native_output_prefix': native_prefix, 'standard_native_immutable_admission': standard_admission,
        'producer_path_clarification': 'Discretionary preparation and comparison files use the exact nested workspace. The installed native producer creates its immutable fixed per-tag folders and same-hash admission under the existing exact assignment root. Only fresh tags for this release are selected.',
        'current_logic_selection': contract['selected_Logic'], 'operative_logic_compile': logic['operative_import_compilation'],
        'operative_logic_closure': logic['exact_independent_reference_closure'], 'actual_admission': admission_ref,
        'retained_admission': admission['retained_task'], 'manager_admission': manager_admission,
        'native_profile': admission['native_profile'], 'native_boundary': admission['boundary'],
        'native_import_qualification': admission['import_qualification'], 'native_limits': limits,
        'python_limits': contract['python_limits'], 'read_grants': contract['reads'], 'writes': contract['writes'],
        'registered_prior_typed_witness': contract['verified_typed_witness_handoff'], 'prior_witness': packet['preserved_witness'],
        'expected_row_projection': packet['expected_row_projection'], 'correspondence_structure': packet['exact_correspondence_specification'],
        'exact_scope': packet['exact_scope'], 'selected_statement_names': packet['same_proof_targets'],
        'operations': packet['requested_carrier_work'], 'expected_comparison': packet['expected_comparison'],
        'witness_reuse_gate': packet['witness_reuse_gate'], 'stopping_condition': contract['fit']['stop'],
    }
    assert ref(TASK) == task_ref
    release_ref = keep(str(release_dir / 'model-identity-dependent-carrier-r1755.json'), encoded(release))
    print(json.dumps({'release': release_ref, 'manager_admission': manager_admission, 'pids_absent': sorted(pids)}), flush=True)


if __name__ == '__main__':
    main()
