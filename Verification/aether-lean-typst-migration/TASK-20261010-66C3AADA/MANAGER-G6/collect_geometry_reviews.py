"""Inspect exact mapped reviews and register their stopped outcomes."""

import json
import sys

from geometry_initial_stop import latest_roster
from prepare_geometry import PLAN, SID, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, event, keep, read, ref, state


EXPECTED = {
    'RA': '568c357f87d3fb8b1cd593278090e245bad7e4caef27dad4aebab2512855f736',
    'RB': 'a003b1c4ec737954a493216c978b277cbe9212eb9358763b14c34a01daba34cc',
}
FIXED_REVISION = 1850


def references(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            yield value
        else:
            for item in value.values():
                yield from references(item)
    elif isinstance(value, list):
        for item in value:
            yield from references(item)


def inspect(current, plan_ref):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import source_records
    from run_confined import native_processes

    o = current['orchestration']
    baseline = o['subtasks'][SID]
    manager = load(ref(MANAGER / f'geometry-review-manager-admission-r{FIXED_REVISION}.json'))
    assert manager['revision'] == FIXED_REVISION and manager['plan'] == plan_ref
    task_ref = manager['task']
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses[ACTOR] == 'running'
    current_processes = native_processes()
    rows = {}
    for slot, expected in EXPECTED.items():
        aid = 'G6-GEOMETRY-' + slot
        assignment = o['assignments'][aid]
        assert set(statuses[assignment['native_id']]) == {'completed'}
        scope = ROOT / assignment['fit']['writes'][0]
        handoff = ref(scope / 'round1' / f'GEOMETRY-{slot}-R1-REVIEW-HANDOFF.json')
        assert handoff['sha256'] == expected
        result = load(handoff)
        assert result['task'] == task_ref and result['plan'] == plan_ref and result['baseline']['sha256'] == baseline['digest']
        assert result['round'] == baseline['round']
        assert result['binding'] == manager['slots'][slot]['binding']
        cid = f'G6-CANDIDATE-GEOMETRY-{slot[-1]}-R1'
        assert result['mapped_candidate_id'] == cid and result['mapped_candidate'] == artifact(current, o['candidates'][cid]['artifact_id'])
        assert result['outcome'] == 'rejected' and len(result['criteria_findings']) == 3
        assert {row['criterion'] for row in result['criteria_findings']} == set(baseline['baseline']['criteria'])
        for board in references(result['board_checkpoints']):
            assert load(board)['remaining'] == 0
        terminal = load(result['terminal'])
        assert terminal['task'] == task_ref and terminal['binding'] == result['binding']
        if slot == 'RA':
            first = load(result['first_assessment'])
            assert first['outcome'] == result['outcome'] and first['criteria_findings'] == result['criteria_findings']
            assert terminal['assigned_new_native_runs'] == 0 and not terminal['matching_scoped_native_processes']
            admission = ref(scope / 'round1/checkpoints/review-admission-r1850.json')
            assert admission['sha256'] == '875f34aa12d090e4b7e5a3e5afa1e822a763fcf00804259c2e42cc1957c1d085'
            own = load(admission)['retained_admission']
        else:
            read(result['first_assessment'])
            assert terminal['all_review_delivery_runs_reaped'] and not terminal['review_current_matches'] and not terminal['candidate_current_matches']
            assert not [r['pid'] for r in terminal['review_identities'] if r['pid'] in current_processes and current_processes[r['pid']]['start'] == r['start']]
            for run in references(terminal['review_delivery_runs']):
                read(run)
            own = result['retained_task']
        assert own['sha256'] == task_ref['sha256'] and source_records.retained_scope(result['binding'], own) == scope
        rows[aid] = {'handoff': handoff, 'first_assessment': result['first_assessment'], 'terminal': result['terminal'],
                     'retained_admission': own, 'candidate_id': cid, 'outcome': result['outcome'], 'matching_review_pids': []}
    return {'status': 'both_independent_mapped_reviews_stopped', 'task': task_ref, 'plan': plan_ref,
            'actual_native_roster': roster, 'reviewers': rows}


def put(current, kind, data, summary, evidence, next_step):
    revision, attempt = current['revision'], 1
    while (MANAGER / f'r{revision}-{kind}-attempt{attempt}.request.json').exists():
        attempt += 1
    return event(revision, kind, data, summary, evidence, next_step, attempt=attempt)


def collect():
    current = state()
    assert current['status'] == 'open' and current['orchestration']['stage'] == 'active'
    assert FIXED_REVISION <= current['revision'] <= FIXED_REVISION + 6
    plan_ref = ref(PLAN)
    stopped = MANAGER / f'geometry-mapped-review-stop-inspection-r{FIXED_REVISION}.json'
    if stopped.exists():
        receipt = ref(stopped)
        inspected = load(receipt)
        assert inspected['plan'] == plan_ref
    else:
        assert current['revision'] == FIXED_REVISION
        inspected = inspect(current, plan_ref)
        receipt = keep(stopped.name, encoded(inspected))
    print(json.dumps(receipt), flush=True)
    rows = inspected['reviewers']
    baseline = current['orchestration']['subtasks'][SID]
    for aid, row in rows.items():
        if current['orchestration']['assignments'][aid]['state'] != 'completed':
            current = put(current, 'assignment.observe', {'assignment_id': aid, 'receipt': inspected['actual_native_roster']['receipt'],
                          'changes': [row['handoff'], row['terminal'], receipt]}, f'Reconciled the exact completed Geometry {aid[-2:]} review.',
                          f'Actual native roster and process stop SHA-256 {receipt["sha256"]}.', 'Record both exact mapped verdicts before any dependent work.')
        assert current['orchestration']['assignments'][aid]['state'] == 'completed'
    for aid, row in rows.items():
        aid_art, handoff = f'{aid}-R1-REVIEW-LEAF', row['handoff']
        if aid_art not in current['orchestration']['artifacts']:
            current = put(current, 'artifact.register', {'artifact_id': aid_art, 'assignment_id': aid, 'source_path': handoff['path']},
                          f'Registered the exact independent Geometry {aid[-2:]} review handoff.', f'Handoff SHA-256 {handoff["sha256"]}.',
                          'Bind the exact independent verdict to its current candidate.')
        assert artifact(current, aid_art)['sha256'] == handoff['sha256']
        rid = f'G6-REVIEW-GEOMETRY-{aid[-2:]}-R1'
        data = {'review_id': rid, 'assignment_id': aid, 'candidate_id': row['candidate_id'], 'baseline': baseline['digest'],
                'round': baseline['round'], 'outcome': row['outcome'], 'findings': aid_art}
        if rid not in current['orchestration']['reviews']:
            current = put(current, 'review.record', data, f'Recorded the independent Geometry {aid[-2:]} verdict and source corrections.',
                          f'Exact version-bound review handoff SHA-256 {handoff["sha256"]}.',
                          'Return the precise manuscript-only correction to its originating solver before another mapped review.')
        assert current['orchestration']['reviews'][rid] == data
        row.update(registered_review=artifact(current, aid_art), review_id=rid)
    assert current['revision'] == FIXED_REVISION + 6
    outcome = keep(f'geometry-mapped-reviews-r{current["revision"]}.json', encoded({
        'status': 'both_current_independent_reviews_recorded', 'task': ref(TASK), 'plan': plan_ref,
        'baseline': baseline['digest'], 'round': 1, 'reviewers': rows, 'stop_inspection': receipt,
        'next': 'Exact independent originating manuscript corrections before the next mapped passes.',
    }))
    print(json.dumps(outcome), flush=True)


if __name__ == '__main__':
    collect()
