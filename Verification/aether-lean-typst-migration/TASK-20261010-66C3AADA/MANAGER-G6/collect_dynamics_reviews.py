"""Record both stopped mapped Dynamics reviews before any synthesis."""

import json
import sys

from collect_dynamics_candidates import process_identities
from collect_geometry_reviews import put, references
from dynamics_mapped_rechecks import BOUND as RECHECK_FIXED
from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_dynamics import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref, state


FIXED = 1921
INSPECTION = f'dynamics-mapped-review-stop-inspection-r{FIXED}.json'


def inspect(task, *, recheck=False, scope=SID, fixed=None, paper_protocol=False, assignment_edition=None,
            slots=('RA', 'RB'), terminal_check=None, terminal_receipt=None):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from records_v2 import composition, span
    from run_confined import native_processes
    from source_records import reference, retained_scope

    if fixed is None:
        fixed = RECHECK_FIXED if recheck else FIXED
    assert task['revision'] == fixed
    head, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    baseline = o['subtasks'][scope]
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    for slot in slots:
        current = o['assignments'][aid(slot, scope, assignment_edition)]
        assert current['state'] == 'active' and set(statuses[current['native_id']]) == {'completed'}
    now = native_processes()
    reviewers = {}
    for slot in slots:
        details = load(contract(slot, scope, assignment_edition))
        work = ROOT / details['work']
        phase = scope.lower() + ('-mapped-recheck-release' if recheck else '-review-scientific-release')
        release_ref = ref(ROOT / details['release_directory'] / f'{phase}-r{fixed}.json')
        release = load(release_ref)
        assert release['task'] == head and release['plan'] == plan and release['scope'] == details['work']
        handoff_ref = ref(release['handoff'])
        handoff = load(handoff_ref)
        assert handoff['task'] == head and handoff['plan'] == plan
        assert handoff['release'] == release_ref and handoff['binding'] == release['binding']
        if recheck:
            packet = load(release['packet'])
            own = handoff['retained_admission']
            assert handoff['packet'] == release['packet'] and handoff['previous_first_assessment'] == packet['first_assessment']
            read(packet['first_assessment'])
            mapped = packet
            ready = release['native_identity']
        else:
            own = load(release['reviewer_checkpoint'])['retained_admission']
            mapped = release
            ready = load(release['actual_verified_ready'])['observed']
        assert own['sha256'] == head['sha256'] and retained_scope(release['binding'], own) == work
        if paper_protocol:
            assert handoff['retained_admission'] == own
        candidate_id = mapped['mapped_candidate_id']
        assert mapped['mapped_candidate'] == artifact(task, o['candidates'][candidate_id]['artifact_id'])
        assert handoff['mapped_candidate_id'] == candidate_id and handoff['mapped_candidate'] == mapped['mapped_candidate']
        outcome = handoff['outcome']
        findings = handoff['criteria_findings']
        criteria = baseline['baseline']['criteria']
        external_comparison_spans = []
        assert outcome in ('passed', 'rejected') and len(findings) == len(criteria)
        assert {row['criterion'] for row in findings} == set(criteria)
        if paper_protocol:
            assert all(row['outcome'] in ('passed', 'rejected') and row['finding'] for row in findings)
            assert (outcome == 'passed') == all(row['outcome'] == 'passed' for row in findings)
            assert set(handoff['board_checkpoints']) == set(details['review_protocol']['checkpoint_fields'])
            if recheck:
                selected = handoff['shared_source_checks']
                if set(selected) == {'path', 'sha256'}:
                    selected = load(selected)
                assert set(selected) == {'mapped_candidate', 'checks'}
                assert selected['mapped_candidate'] == mapped['mapped_candidate']
                checks = selected['checks']
                expected = {row['id']: row for row in mapped['shared_source_obligations']}
                assert len(checks) == len(expected) and {row['id'] for row in checks} == expected.keys()
                candidate = load(mapped['mapped_candidate'])
                sources = [row['source'] for row in candidate['selected_sources'].values()]
                reads = o['assignments'][aid(slot, scope, assignment_edition)]['fit']['reads']
                if scope == 'COMPREHENSIVE-MANUSCRIPT':
                    current = composition(candidate['current_draft']['composition'], reads)
                    assert current['entrypoint'] in sources
                    sources.extend([*current['includes'], *current['bibliography'], *current['templates']])
                for check in checks:
                    for item in references(check):
                        reference(item)
                    for source_span in check['native_source_spans']:
                        if source_span['source'] not in sources:
                            assert scope == 'COMPREHENSIVE-MANUSCRIPT'
                            assert source_span == expected[check['id']]['shared_owner_span']
                            external_comparison_spans.append({'requirement': check['id'], 'span': source_span})
                        span(source_span, reads)
                if outcome == 'passed':
                    assert all(row['outcome'] in ('pass', 'passed') for row in checks)
        assert len(handoff['board_checkpoints']) == 4
        for leaf in handoff['board_checkpoints'].values():
            digest = load(leaf) if set(leaf) == {'path', 'sha256'} else leaf
            assert digest['version'] == 1 and digest['remaining'] == 0
        first = handoff['first_assessment']
        assert reference(first).is_relative_to(work)
        assessment = load(first)
        assert assessment['outcome'] == outcome and assessment['criteria_findings'] == handoff['criteria_findings']
        assert assessment['mapped_candidate'] == handoff['mapped_candidate'] and assessment['task'] == head
        terminal_ref = handoff['terminal']
        if set(terminal_ref) == {'path', 'sha256'}:
            terminal = load(terminal_ref)
        else:
            assert terminal_receipt is not None
            terminal = terminal_ref
            terminal_ref = terminal_receipt(slot, handoff_ref, terminal, now)
        assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == release['binding']
        terminal_observation = None
        if paper_protocol:
            assert terminal['new_native_runs'] in (0, [])
            if terminal['current_matching']:
                assert terminal_check is not None
                terminal_observation = terminal_check(slot, handoff_ref, terminal_ref, terminal, ready, now)
                assert terminal_observation
        elif recheck:
            assert not terminal['remaining_processes']
            assert not any(value for key, value in terminal.items() if key in {
                'new_lean_runs', 'new_delivery_runs', 'assigned_new_lean_runs', 'assigned_new_delivery_runs', 'assigned_new_native_runs'})
        elif slot == 'RA':
            assert not terminal['remaining_processes']
            assert terminal['new_lean_runs'] == terminal['new_delivery_runs'] == 0 and not terminal['native_runs']
        else:
            assert not terminal['remaining_processes']
            assert terminal['assigned_new_native_runs'] == terminal['assigned_new_lean_runs'] == terminal['assigned_new_delivery_runs'] == 0
            assert not terminal['matching_scoped_native_processes'] and not terminal['originating_process_start_matches']
        known = set(process_identities(terminal))
        assert not [(pid, start) for pid, start in known if pid in now and tuple(now[pid]['start']) == start]
        stopped = last_stop(details['native_id'], ready)
        for leaf in references(handoff):
            reference(leaf)
        reviewers[slot] = {'handoff': handoff_ref, 'terminal': terminal_ref, 'first_assessment': first,
                           'candidate_id': candidate_id, 'outcome': outcome, 'native_stop': stopped, 'retained_admission': own}
        if external_comparison_spans:
            reviewers[slot]['external_comparison_spans'] = external_comparison_spans
        if terminal_observation:
            reviewers[slot]['independent_terminal_observation'] = terminal_observation
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'status': f'both_exact_{scope.title()}_mapped_reviews_reconciled', 'task': head, 'plan': plan,
            'actual_roster': roster, 'reviewers': reviewers}


def collect(*, recheck=False, scope=SID, inspection_name=None, inspect_reviews=None, version=2, assignment_edition=None):
    task = state()
    assert task['status'] == 'open' and task['orchestration']['stage'] == 'active'
    label = scope.title()
    name = inspection_name or (f'dynamics-mapped-recheck-stop-inspection-r{RECHECK_FIXED}.json' if recheck else INSPECTION)
    path = MANAGER / name
    if not path.exists():
        checked = inspect_reviews(task) if inspect_reviews else inspect(task, recheck=recheck)
        preserve(name, checked)
    inspection = ref(path)
    checked = load(inspection)
    assert checked['plan'] == ref(PLAN)
    baseline = task['orchestration']['subtasks'][scope]
    for slot, row in checked['reviewers'].items():
        assignment = aid(slot, scope, assignment_edition)
        if task['orchestration']['assignments'][assignment]['state'] != 'completed':
            task = put(task, 'assignment.observe', {'assignment_id': assignment, 'receipt': checked['actual_roster']['receipt'],
                      'changes': [row['handoff'], row['terminal'], inspection]}, f'Reconciled the exact stopped {label} reviewer {slot}.',
                      f'Actual terminal inspection SHA-256 {inspection["sha256"]}.', 'Record both attributable exact mapped review results.')
    registered = {}
    for slot, row in checked['reviewers'].items():
        assignment = aid(slot, scope, assignment_edition)
        edition = f'R1-V{version}' if recheck else 'R1'
        artifact_id = f'{assignment}-{edition}-REVIEW-LEAF'
        if artifact_id not in task['orchestration']['artifacts']:
            task = put(task, 'artifact.register', {'artifact_id': artifact_id, 'assignment_id': assignment, 'source_path': row['handoff']['path']},
                       f'Registered the exact independent {label} reviewer {slot} handoff.', f'Exact immutable SHA-256 {row["handoff"]["sha256"]}.',
                       'Bind the independent verdict to its exact current candidate.')
        artifact_ref = artifact(task, artifact_id)
        assert artifact_ref['sha256'] == row['handoff']['sha256']
        review_id = f'G6-REVIEW-{scope}-{slot}-{edition}'
        outcome = {'review_id': review_id, 'assignment_id': assignment, 'candidate_id': row['candidate_id'], 'baseline': baseline['digest'],
                   'round': baseline['round'], 'outcome': row['outcome'], 'findings': artifact_id}
        if review_id not in task['orchestration']['reviews']:
            task = put(task, 'review.record', outcome, f'Recorded the exact current {label} review {slot} verdict {row["outcome"]}.',
                       f'Independent first assessment and exact mapped evidence at SHA-256 {artifact_ref["sha256"]}.',
                       'Inspect both current mapped reviews before senior synthesis or candidate-specific correction.')
        assert task['orchestration']['reviews'][review_id] == outcome
        registered[slot] = {'review_id': review_id, 'artifact': artifact_ref, 'outcome': row['outcome'], 'candidate_id': row['candidate_id']}
    result = preserve(f'{scope.lower()}-mapped-reviews-r{task["revision"]}.json', {
        'status': f'both_exact_{label}_mapped_reviews_registered', 'task': ref(TASK), 'plan': ref(PLAN),
        'baseline': baseline['digest'], 'round': baseline['round'], 'inspection': inspection, 'reviews': registered})
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'reviews': result}), flush=True)


if __name__ == '__main__':
    collect(recheck=sys.argv[1:] == ['recheck'])
