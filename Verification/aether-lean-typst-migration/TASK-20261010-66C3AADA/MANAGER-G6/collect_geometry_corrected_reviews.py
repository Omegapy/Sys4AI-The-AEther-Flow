"""Reconcile both stopped Geometry version 2 reviews and register exact verdicts."""

import json
import sys

from collect_geometry_reviews import put, references
from geometry_corrected_reviews import BOUND, PREPARED
from geometry_initial_stop import latest_roster
from prepare_geometry import PLAN, SID, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, keep, read, ref, state, task_state


COMPLETE = BOUND + 6
STOP = f'geometry-corrected-review-stop-inspection-r{BOUND}.json'


def check_pages(slot, view, packet):
    record = load(packet['producer_qualified_record'])
    document, = record['documents']
    previews = document['page_previews']
    assert record['state'] == 'pending_review' and document['page_count'] == len(previews) == packet['expected_pages']
    numbers = list(range(1, len(previews) + 1))
    if slot == 'RA':
        assert view['candidate'] == packet['mapped_candidate']
        assert view['pdf'] == packet['producer_pdf'] and view['delivery'] == packet['producer_qualified_record']
        assert view['pages'] == previews and view['pages_inspected'] == numbers
        assert [item['page'] for item in view['page_findings']] == numbers
        assert [item['preview'] for item in view['page_findings']] == previews
        read(view['owner_reopen'])
    else:
        assert view['mapped_candidate'] == packet['mapped_candidate']
        assert view['candidate_pdf'] == packet['producer_pdf'] and view['candidate_record'] == packet['producer_qualified_record']
        assert view['page_count'] == len(numbers) and view['label_count'] == packet['expected_labels']
        assert [item['page'] for item in view['pages']] == numbers
        assert [item['image'] for item in view['pages']] == previews
        read(view['native_delivery_reopen'])
    for preview in previews:
        read(preview)
    return len(previews)


def inspect(task, expected):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope

    assert task['revision'] == BOUND
    task_ref, plan = ref(TASK), ref(PLAN)
    manager_ref = ref(MANAGER / f'geometry-corrected-review-manager-admission-r{BOUND}.json')
    admission = load(manager_ref)
    prepared = load(ref(PREPARED))
    board_ref = ref(MANAGER / f'geometry-pre-review-r{BOUND}-board.json')
    board = load(board_ref)
    assert board['task'] == task_ref and board['plan'] == plan
    read(board['snapshot'])
    assert admission['task'] == task_ref and admission['plan'] == plan
    roster = latest_roster()
    assert roster['observed_at'] > admission['actual_roster']['observed_at']
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    o = task['orchestration']
    baseline = o['subtasks'][SID]
    processes = native_processes()
    rows = {}
    for slot, action in prepared['actions'].items():
        aid = action['assignment']
        assignment = o['assignments'][aid]
        assert assignment['state'] == 'active' and assignment['native_id'] == action['native']
        assert set(statuses[action['native']]) == {'completed'}
        packet = load(action['packet'])
        handoff = ref(packet['handoff'])
        assert handoff['sha256'] == expected[slot]
        result = load(handoff)
        assert result['task'] == task_ref and result['plan'] == plan
        assert result['baseline'] == packet['baseline'] and result['round'] == baseline['round']
        binding = result['binding']
        assert binding == admission['slots'][slot]['binding']
        retained = result['retained_task']
        assert retained['sha256'] == task_ref['sha256']
        scope = ROOT / assignment['fit']['writes'][0]
        assert retained_scope(binding, retained) == scope
        cid = result['mapped_candidate_id']
        assert cid == packet['mapped_candidate_id']
        assert result['mapped_candidate'] == packet['mapped_candidate'] == artifact(task, o['candidates'][cid]['artifact_id'])
        assert result['previous_review'] == packet['previous_review']
        read(result['previous_review'])
        first, visual, terminal_ref = (result[field] for field in ('first_assessment', 'all_page_observation', 'terminal'))
        for item in (first, visual, terminal_ref):
            assert (ROOT / item['path']).is_relative_to(scope)
            read(item)
        if first['path'].endswith('.json'):
            preserved = load(first)
            for field in ('task', 'binding', 'mapped_candidate', 'outcome', 'criteria_findings'):
                assert preserved[field] == result[field]
        else:
            assert result['previous_first_assessment'] == packet['previous_first_assessment']
            rendered = load(result['first_assessment_delivery'])
            assert rendered['status'] == 'built_and_owner_reopened' and rendered['source'] == first
            assert rendered['page_count'] == 1 and rendered['pdf'] == result['first_assessment_pdf']
            record = load(rendered['record'])
            assert record['state'] == 'pending_review' and record['documents'][0]['page_count'] == 1
            read(result['first_assessment_pdf'])
            visual_record = load(result['first_assessment_visual'])
            assert visual_record['native_record'] == rendered['record'] and visual_record['pdf'] == rendered['pdf']
        findings = result['criteria_findings']
        assert [item['criterion'] for item in findings] == baseline['baseline']['criteria']
        assert result['outcome'] in ('passed', 'rejected')
        assert all(item.get('outcome', item.get('status')) == 'passed' for item in findings) == (result['outcome'] == 'passed')
        pages = check_pages(slot, load(visual), packet)
        before_assessment = 'before_candidate_revision' if slot == 'RA' else 'before_assessment'
        for phase in ('before_start', 'before_shared_interface', before_assessment, 'before_final_handoff'):
            receipt = load(result['board_checkpoints'][phase])
            assert receipt['version'] == 1 and receipt['remaining'] == 0 and receipt['checkpoint']
        terminal = load(terminal_ref)
        assert terminal['task'] == task_ref and terminal['binding'] == binding and not terminal['current_matching']
        if slot == 'RB':
            assert terminal['all_native_runs_reaped'] and not terminal['originating_current_matching']
            assert not terminal['producer_revision_current_matching']
        identifiers = {(row['pid'], tuple(row['start'])) for row in terminal['native_identities']}
        run_refs = list(references(terminal['native_runs']))
        for item in run_refs:
            run = load(item)
            assert run['status'] == 'passed' and run['exit_code'] == 0
            assert run['terminal_reaped'] and run['descendants_terminal'] and not run['remaining_processes']
            identifiers.update((row['pid'], tuple(row['start'])) for row in run['observed_processes'])
        assert not [pid for pid, start in identifiers if pid in processes and tuple(processes[pid]['start']) == start]
        rows[aid] = {'handoff': handoff, 'first_assessment': first, 'all_page_observation': visual, 'page_count': pages,
                     'terminal': terminal_ref, 'run_receipts': run_refs, 'retained_admission': retained,
                     'candidate_id': cid, 'outcome': result['outcome'], 'matching_pids': []}
    assert ref(TASK) == task_ref and ref(PLAN) == plan
    return {'status': 'both_exact_current_mapped_reviewer_turns_stopped', 'task': task_ref, 'plan': plan,
            'current_reviewer_admission': manager_ref, 'before_formal_review_board': board_ref, 'reviewers': rows,
            'actual_native_roster': roster}


def collect(expected):
    task = state()
    assert BOUND <= task['revision'] <= COMPLETE
    path = MANAGER / STOP
    if not path.exists():
        keep(STOP, encoded(inspect(task, expected)))
    stopped = ref(path)
    verified = load(stopped)
    assert verified['plan'] == ref(PLAN)
    print(json.dumps({'verified_stops': stopped}), flush=True)
    for aid, row in verified['reviewers'].items():
        assert row['handoff']['sha256'] == expected[aid[-2:]]
        if task['orchestration']['assignments'][aid]['state'] != 'completed':
            data = {'assignment_id': aid, 'receipt': verified['actual_native_roster']['receipt'],
                    'changes': [row['handoff'], row['terminal'], stopped]}
            task = put(task, 'assignment.observe', data, f'Reconciled the stopped Geometry {aid[-2:]} version 2 review.',
                       f'Actual native roster, admitted input and terminal process inspection SHA-256 {stopped["sha256"]}.',
                       'Record the exact version-specific mapped verdicts before any senior dispatch.')
        assert task['orchestration']['assignments'][aid]['state'] == 'completed'
    completed = {}
    for aid, row in verified['reviewers'].items():
        leaf = f'{aid}-R1-V2-REVIEW-LEAF'
        if leaf not in task['orchestration']['artifacts']:
            data = {'artifact_id': leaf, 'assignment_id': aid, 'source_path': row['handoff']['path']}
            task = put(task, 'artifact.register', data, f'Registered the independent Geometry {aid[-2:]} version 2 review.',
                       f'Exact stopped handoff SHA-256 {row["handoff"]["sha256"]}.', 'Bind the exact verdict to its current mapped candidate.')
        baseline = task['orchestration']['subtasks'][SID]
        selected = artifact(task, leaf)
        assert selected['sha256'] == row['handoff']['sha256']
        review_id = f'G6-REVIEW-GEOMETRY-{aid[-2:]}-R1-V2'
        data = {'review_id': review_id, 'assignment_id': aid, 'candidate_id': row['candidate_id'], 'baseline': baseline['digest'],
                'round': baseline['round'], 'outcome': row['outcome'], 'findings': leaf}
        if review_id not in task['orchestration']['reviews']:
            task = put(task, 'review.record', data, f'Recorded the independent Geometry {aid[-2:]} version 2 {row["outcome"]} verdict.',
                       f'Exact current review SHA-256 {selected["sha256"]}.', 'Check the entire current mapped review gate before selecting the next existing owner.')
        assert task['orchestration']['reviews'][review_id] == data
        completed[review_id] = {'registered_review': selected, **row}
    assert task['revision'] == COMPLETE
    passes = all(row['outcome'] == 'passed' for row in completed.values())
    if passes:
        @task_state.orch.versioned
        def gate(value):
            o = value['orchestration']
            with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
                candidates = task_state.orch.candidate_set(o, SID, value, ROOT, TASK_DIR)
                return task_state.orch.review_set(o, SID, candidates, ROOT, TASK_DIR)
        assert gate(task) == list(completed)
    outcome = keep(f'geometry-corrected-mapped-reviews-r{COMPLETE}.json', encoded({'status': 'all_current_mapped_passes' if passes else 'current_mapped_verdicts_include_rejection',
                   'task': ref(TASK), 'plan': ref(PLAN), 'baseline': baseline['digest'], 'round': baseline['round'],
                   'reviews': completed, 'stopped_inspection': stopped}))
    print(json.dumps({'mapped_verdicts': outcome, 'both_passed': passes}), flush=True)


if __name__ == '__main__':
    collect(json.load(sys.stdin))
