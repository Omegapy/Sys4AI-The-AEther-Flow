"""Reconcile and record both exact Geometry manuscript successors."""

import json
import sys

from collect_geometry_reviews import put
from geometry_admission import inspect_identity
from geometry_initial_stop import latest_roster
from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, keep, read, ref, state, task_state


ADMITTED = 1858
COMPLETE = 1864
STOP = f'geometry-correction-stop-inspection-r{ADMITTED}.json'
CANDIDATE_SET = f'geometry-current-candidate-set-r{COMPLETE}.json'
EXPECTED = {
    'A': ('round1/manuscript-correction-r1858', '75f2c1e61b797b62f32edd5428f3d2d0fc7d05a8e9abcbaaca3a6d627c5ead50'),
    'B': ('correction-r1858', '49954664a3584a351eb92013774450a4e161e9035977fb9a20e228a3ebff27dd'),
}
FINDINGS = {
    'A': 'Addresses the mapped original pages 3 and 6 layout issues and supplies the weak-static derivative conditions at G31 and G42. Retains the exact prior formal scope.',
    'B': 'Addresses the mapped G43 spatial-separation and Ricci-flat sufficiency wording. Retains other Ricci regimes, the de Sitter duty and the exact prior formal scope.',
}


def terminal_runs(slot, terminal, binding, previous, task):
    assert terminal['task'] == task
    if slot == 'A':
        assert terminal['binding'] == binding and terminal['status'] == 'stopped'
        assert terminal['new_run_count'] == len(terminal['runs']) == 6
        assert terminal['statuses'] == {'passed': 6}
        assert terminal['prior_terminal_observation'] == previous
        prior = load(previous)
        identities = {(pid, tuple(start)) for row in prior['runs'] for pid, start in row['observed_pid_and_start']}
        rows = [row['record'] for row in terminal['runs']]
    else:
        assert terminal['assignment'] == binding and terminal['status'] == 'recorded_native_pid_start_identities_terminal'
        assert len(terminal['actual_runs']) == len(terminal['known']) == 3 and terminal['new_lean_runs'] == 0
        assert not terminal['current_matching'] and not terminal['prior_current_matching']
        assert terminal['prior_terminal'] == previous
        prior = load(previous)
        assert terminal['prior_identities_checked'] == len(prior['known']) == 46
        identities = {(row['pid'], tuple(row['start'])) for row in prior['known']}
        rows = [row['run'] for row in terminal['actual_runs']]
    for reference in rows:
        run = load(reference)
        assert run['status'] == 'passed' and run['exit_code'] == 0
        assert run['terminal_reaped'] and run['descendants_terminal'] and not run['remaining_processes']
        identities.update((row['pid'], tuple(row['start'])) for row in run['observed_processes'])
    return identities, rows


def inspect(current, plan):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope

    task = ref(TASK)
    assert current['revision'] == ADMITTED and task['sha256'] == '21c95b5a05894634bb889dabdd400af1a5ac0d9ebbf7e8cb035a95b7a2393605'
    o = current['orchestration']
    baseline = o['subtasks'][SID]
    original = load(ref(MANAGER / 'geometry-current-candidate-set-r1844.json'))
    original_stop = load(ref(MANAGER / 'geometry-solver-stop-inspection-r1833.json'))
    ready_ref = ref(MANAGER / 'geometry-manuscript-correction-current-native-r1858.json')
    ready = load(ready_ref)
    assert ready['task'] == task and ready['plan'] == plan
    roster = latest_roster()
    assert roster['observed_at'] > ready['native_roster']['observed_at']
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    processes = native_processes()
    solvers = {}
    for slot, (suffix, checksum) in EXPECTED.items():
        aid = f'G6-GEOMETRY-{slot}'
        assignment = o['assignments'][aid]
        native = assignment['native_id']
        assert assignment['state'] == 'active' and set(statuses[native]) == {'completed'}
        scope = ROOT / assignment['fit']['writes'][0]
        handoff = ref(scope / suffix / f'GEOMETRY-{slot}-R1-V2-HANDOFF.json')
        assert handoff['sha256'] == checksum
        value = load(handoff)
        assert value['task'] == task and value['plan'] == plan and value['baseline']['sha256'] == baseline['digest']
        if slot == 'A':
            binding, retained = value['binding'], value['retained_task']
            native_claim = value['native_receipt']
            native_identity = {'thread_id': native_claim['thread_id'], 'turn_id': native_claim['turn_id'],
                               'native_id': native_claim['native_path'], 'model': native_claim['model'], 'effort': native_claim['reasoning_effort']}
            previous, mapped = value['prior_candidate'], value['mapped_review']
            terminal_ref, board = value['terminal_process_observation'], value['checkpoint_receipts']
            formal_ref = value['unchanged_formal_verification']
            formal = load(formal_ref)
            assert formal['status'] == 'retained_exact' and formal['checked_refs_count'] == 221
            delivery = value['native_draft']
            record, pdf = delivery['qualified_candidate_record'], delivery['pdf']
            counts = value['counts']
            pages, labels = delivery['page_count'], delivery['label_count']
            count_keys = ('claims', 'homes', 'owner_duties', 'reuse_edges', 'source_occurrence_claims', 'source_views')
        else:
            binding, retained = value['assignment'], value['retained_current_admission']
            native_identity = {'thread_id': value['native_thread_id'], 'turn_id': value['native_turn_id'],
                               'native_id': binding['actor'], **value['effective_settings']}
            previous, mapped = value['previous_candidate'], value['previous_mapped_review']
            terminal_ref, board = value['terminal'], value['collaboration_checkpoints']
            formal_ref = value['unchanged_prior_lean_provenance']
            formal = load(formal_ref)
            assert formal['status'] == 'prior_sources_and_proof_records_verified_exact' and formal['new_lean_runs'] == 0
            record, pdf = value['pdf_candidate_record'], value['qualified_pdf']
            counts = value['counts']
            pages, labels = value['page_count'], value['label_count']
            count_keys = ('selected_claims', 'owned_claims', 'owned_duties', 'dependency_reuse', 'packet_source_occurrence_claims', 'source_views')
        assert tuple(counts[k] for k in count_keys) == (70, 43, 43, 25, 67, 34)
        assert (pages, labels) == {'A': (8, 77), 'B': (7, 76)}[slot]
        old_candidate = f'G6-CANDIDATE-GEOMETRY-{slot}-R1'
        assert previous == artifact(current, o['candidates'][old_candidate]['artifact_id']) == original['exact_candidates'][old_candidate]
        old_review = f'G6-REVIEW-GEOMETRY-R{slot}-R1'
        assert mapped == artifact(current, o['reviews'][old_review]['findings'])
        assert o['reviews'][old_review]['outcome'] == 'rejected'
        assert retained['sha256'] == task['sha256'] and retained_scope(binding, retained) == scope
        origin = original['originating_admissions'][aid]['admission']
        assert retained_scope(binding, origin) == scope
        inspected_native = inspect_identity(native_identity)
        assert inspected_native['native_id'] == native
        assert (inspected_native['thread_id'], inspected_native['turn_id']) == (ready['origins'][slot]['thread'], ready['origins'][slot]['current_turn'])
        for phase in ('before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'):
            assert load(board[phase])['remaining'] == 0
        delivery_record = load(record)
        document, = delivery_record['documents']
        assert delivery_record['state'] == 'pending_review' and document['page_count'] == pages
        assert document['id'] == 'aether-flow-geometry' and delivery_record['owner_admission']['sha256'] == task['sha256']
        read(pdf)
        read(value['source_delta'])
        read(value.get('correspondence') or value['claim_correspondence'])
        identities, runs = terminal_runs(slot, load(terminal_ref), binding, original_stop['solvers'][aid]['terminal'], task)
        matching = [pid for pid, start in identities if pid in processes and tuple(processes[pid]['start']) == start]
        assert not matching
        solvers[aid] = {'handoff': handoff, 'retained_admission': retained, 'original_admission': origin,
                        'terminal': terminal_ref, 'native': inspected_native, 'native_runs': runs, 'matching_pids': matching,
                        'prior_candidate': old_candidate, 'mapped_review': old_review, 'qualified_record': record,
                        'pdf': pdf, 'pages': pages, 'labels': labels, 'preserved_formal_verification': formal_ref,
                        'before_final_handoff': board['before_final_handoff']}
    assert ref(TASK) == task and ref(PLAN) == plan
    return {'status': 'both_exact_corrected_solver_native_turns_stopped', 'admitted_task': task, 'plan': plan,
            'actual_native_roster': roster, 'current_ready': ready_ref, 'solvers': solvers}


def collect():
    current = state()
    assert ADMITTED <= current['revision'] <= COMPLETE
    assert (current['status'], current['orchestration']['stage']) == ('open', 'active')
    plan = ref(PLAN)
    stop_path = MANAGER / STOP
    if stop_path.exists():
        receipt = ref(stop_path)
    else:
        receipt = keep(STOP, encoded(inspect(current, plan)))
    inspected = load(receipt)
    assert inspected['plan'] == plan
    print(json.dumps({'reconciled_stop': receipt}), flush=True)
    solvers = inspected['solvers']
    for aid, result in solvers.items():
        if current['orchestration']['assignments'][aid]['state'] != 'completed':
            data = {'assignment_id': aid, 'receipt': inspected['actual_native_roster']['receipt'],
                    'changes': [result['handoff'], result['terminal'], receipt]}
            current = put(current, 'assignment.observe', data, f'Reconciled the exact stopped Geometry {aid[-1]} correction turn.',
                          f'Actual native roster, identity and terminal run evidence SHA-256 {receipt["sha256"]}.',
                          'Keep both corrected drafts sealed until the exact complete successor set is canonical.')
        assert current['orchestration']['assignments'][aid]['state'] == 'completed'
    new_candidates = {}
    for aid, result in solvers.items():
        leaf = f'{aid}-R1-V2-CANDIDATE-LEAF'
        if leaf not in current['orchestration']['artifacts']:
            data = {'artifact_id': leaf, 'assignment_id': aid, 'source_path': result['handoff']['path']}
            current = put(current, 'artifact.register', data, f'Registered the exact Geometry {aid[-1]} manuscript successor.',
                          f'Corrected sealed handoff SHA-256 {result["handoff"]["sha256"]}.',
                          'Record the exact version successor under its originating solver slot.')
        selected = artifact(current, leaf)
        assert selected['sha256'] == result['handoff']['sha256']
        cid = result['prior_candidate'] + '-V2'
        baseline = current['orchestration']['subtasks'][SID]
        data = {'candidate_id': cid, 'assignment_id': aid, 'artifact_id': leaf, 'baseline': baseline['digest'],
                'round': baseline['round'], 'supersedes': result['prior_candidate'], 'findings': FINDINGS[aid[-1]], 'revalidation': None}
        if cid not in current['orchestration']['candidates']:
            current = put(current, 'candidate.record', data, f'Recorded Geometry {aid[-1]} version 2 and its exact predecessor.',
                          f'Exact originating handoff SHA-256 {selected["sha256"]}.', 'Require a fresh mapped verdict for each exact current candidate.')
        assert current['orchestration']['candidates'][cid] == data
        new_candidates[cid] = selected
    assert current['revision'] == COMPLETE
    def complete(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return task_state.orch.candidate_set(value['orchestration'], SID, value, ROOT, TASK_DIR)
    assert task_state.orch.versioned(complete)(current) == list(new_candidates)
    outcome = keep(CANDIDATE_SET, encoded({'status': 'complete_canonical_corrected_geometry_candidate_set',
                   'task': ref(TASK), 'plan': plan, 'round': baseline['round'], 'baseline': baseline['digest'],
                   'exact_candidates': new_candidates, 'solvers': solvers, 'independent_stop_inspection': receipt}))
    print(json.dumps({'current_candidate_set': outcome}), flush=True)


if __name__ == '__main__':
    collect()
