"""Reconcile the exact stopped independent G05T scientific and nonvacuity review."""

import json
import sys

from collect_geometry_reviews import put
from geometry_admission import inspect_identity
from geometry_G05T_review_release import BOUND, PREPARED, RB
from geometry_G05T_public_release import FIXED, REVIEW
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


INSPECTION = f'geometry-G05T-independent-review-manager-inspection-r{BOUND}.json'


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import formal_check as formal
    from run_confined import native_processes

    assert task['revision'] == BOUND
    current, plan = ref(TASK), ref(PLAN)
    prepared = load(ref(PREPARED))
    packet = load(prepared['packet'])
    handoff = ref(packet['handoff'])
    assert handoff['sha256'] == '6b4002746b3565e9ecc32f6315e60dde9be118243d7ae498ce775154784b955a'
    h = load(handoff)
    assert h['status'] == 'completed' and h['outcome'] == 'approved' and h['task'] == current and h['plan'] == plan
    assert h['packet'] == prepared['packet'] and h['retained_task']['sha256'] == current['sha256']
    for key in ('candidate', 'target', 'source_model', 'exports', 'ordered_declarations', 'previous_mapped_review', 'admissibility'):
        assert h[key] == packet[key]
    assert h['target_approval'] == packet['approval']
    native = inspect_identity({k: h[k] for k in ('native_id', 'thread_id', 'turn_id', 'model', 'effort')})
    release = load(h['release'])
    admission = load(release['admission'])
    assert native == admission['native_identity'] and h['binding'] == admission['binding']
    roster = latest_roster()
    statuses = {r['agent_name']: r['agent_status'] for r in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    assert set(statuses[native['native_id']]) == {'completed'}
    stopped = last_stop(native['native_id'], native)
    verified = {}
    for kind, criterion in (('scientific_review', 'scientific_scope'), ('nonvacuity_review', 'nonvacuity_scope')):
        selected = h[kind]
        value = formal._leaf(selected, kind)
        owner, scope = formal._owned(selected, value)
        assert owner['assignment_id'] == RB and owner['function'] == 'reviewer' and scope == ROOT / packet['work']
        assert value['owner']['binding'] == h['binding'] and value['owner']['admission'] == h['retained_task']
        assert value['decision'] == 'approved' and value['scope'] == packet[criterion] and not value['recovery_claim']
        assert value['exports'] == h['exports'] and value['target'] == h['target'] and value['source_model'] == h['source_model']
        assert value['evidence']
        formal._exact(value)
        verified[kind] = selected
    for item in (h['exact_statement_audit'], h['native_lineage_audit'], h['first_assessment'], h['assessment_pdf']):
        read(item)
    delivery = load(h['assessment_delivery'])
    assert delivery['status'] == 'built_and_owner_reopened'
    assert delivery['source'] == h['first_assessment'] and delivery['pdf'] == h['assessment_pdf'] and delivery['page_count'] == 2
    native_record = load(delivery['record'])
    assert native_record['owner'] == h['binding'] and native_record['state'] == 'pending_review'
    previews = native_record['documents'][0]['page_previews']
    assert len(previews) == 2
    for reference in previews:
        read(reference)
    read(h['assessment_visual'])
    for phase in h['board_checkpoints'].values():
        assert load(phase)['remaining'] == 0
    terminal = load(h['terminal'])
    assert terminal['task'] == current and terminal['binding'] == h['binding']
    assert terminal['all_assigned_native_runs_reaped'] and not terminal['current_matching'] and not terminal['retained_proof_current_matching']
    assert len(terminal['native_runs']) == len(terminal['native_identities']) == 3 and terminal['new_native_proof_runs'] == 0
    processes = native_processes()
    for reference in terminal['native_runs']:
        run = load(reference)
        assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal']
        assert not run['remaining_processes']
        assert not [p for p in run['observed_processes'] if p['pid'] in processes and tuple(processes[p['pid']]['start']) == tuple(p['start'])]
    assert ref(TASK) == current and ref(PLAN) == plan
    return {'status': 'exact_independent_scientific_and_nonvacuity_reviews_verified', 'task': current, 'plan': plan,
            'handoff': handoff, 'actual_roster': roster, 'native_stop': stopped, 'terminal': h['terminal'],
            'candidate': h['candidate'], 'target': h['target'], 'review_leaves': verified}


def collect():
    task = state()
    assert BOUND <= task['revision'] <= FIXED
    path = MANAGER / INSPECTION
    if not path.exists():
        keep(INSPECTION, encoded(inspect(task)))
    evidence = ref(path)
    checked = load(evidence)
    assert checked['plan'] == ref(PLAN)
    print(json.dumps({'review_inspection': evidence}), flush=True)
    if task['orchestration']['assignments'][RB]['state'] != 'completed':
        task = put(task, 'assignment.observe', {'assignment_id': RB, 'receipt': checked['actual_roster']['receipt'],
                    'changes': [checked['handoff'], checked['terminal'], evidence]},
                    'Reconciled the exact stopped independent G05T scientific and nonvacuity reviewer.',
                    f'Actual same-native stop, terminal runs and direct review validation SHA-256 {evidence["sha256"]}.',
                    'Register both exact independent review leaves as the next public proof inputs.')
    if REVIEW not in task['orchestration']['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': REVIEW, 'assignment_id': RB, 'source_path': checked['handoff']['path']},
                    'Registered the exact independent scientific and nonvacuity approvals for all seven G05T exports.',
                    f'Exact stopped review handoff SHA-256 {checked["handoff"]["sha256"]}.',
                    'Rebind the same originating producer for the one bounded installed local public check.')
    assert task['revision'] == FIXED
    registered = artifact(task, REVIEW)
    assert registered['sha256'] == checked['handoff']['sha256']
    report = keep(f'geometry-G05T-independent-reviews-registered-r{FIXED}.json', encoded({
        'task': ref(TASK), 'plan': ref(PLAN), 'review': registered, 'inspection': evidence,
        'review_leaves': checked['review_leaves']}))
    print(json.dumps({'registered': report}), flush=True)


if __name__ == '__main__':
    collect()
