"""Verify and register the stopped candidate-specific Dynamics manuscript corrections."""

import json
import sys

from collect_dynamics_candidates import process_identities
from collect_geometry_reviews import put, references
from dynamics_mapped_corrections import CONTINUED as FIXED
from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_dynamics import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, read, ref, state, task_state


INSPECTION = f'dynamics-correction-stop-inspection-r{FIXED}.json'


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import reference, retained_scope

    assert task['revision'] == FIXED
    head, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    roster = latest_roster()
    status = {r['agent_name']: r['agent_status'] for r in roster['receipt']['result']['agents']}
    assert status['/root'] == status[ACTOR] == 'running'
    for slot in ('A', 'B'):
        current = o['assignments'][aid(slot)]
        assert current['state'] == 'active' and set(status[current['native_id']]) == {'completed'}
    now = native_processes()
    rows = {}
    for slot in ('A', 'B'):
        details = load(contract(slot))
        scope = ROOT / details['work']
        release_ref = ref(ROOT / details['release_directory'] / f'dynamics-mapped-correction-release-r{FIXED}.json')
        release = load(release_ref)
        packet = load(release['packet'])
        handoff_ref = ref(release['handoff'])
        handoff = load(handoff_ref)
        assert release['task'] == handoff['task'] == head and release['plan'] == handoff['plan'] == plan
        assert handoff['status'] == 'sealed_and_stopped' and handoff['release'] == release_ref
        assert handoff['binding'] == release['binding'] and handoff['packet'] == release['packet']
        assert handoff['supersedes'] == packet['supersedes']
        assert handoff['originating_candidate'] == packet['candidate'] == artifact(task, o['candidates'][packet['supersedes']]['artifact_id'])
        own = handoff['retained_admission']
        assert own['sha256'] == head['sha256'] and retained_scope(handoff['binding'], own) == scope
        assert handoff['retained_formal_evidence'] == packet['retained_formal_evidence']
        counts = load(details['common_packet'])['counts']
        assert {key: handoff['coverage_counts'][key] for key in counts} == counts
        changed = (handoff['source'], handoff['source_delta'], handoff['source_manifest'], handoff['claim_correspondence'])
        assert all(reference(r).is_relative_to(ROOT / packet['evidence_scope']) for r in changed)
        assert packet['source_preimage'] != handoff['source']
        read(packet['source_preimage'])
        original = load(packet['candidate'])
        manifest = load(handoff['source_manifest'])
        if slot == 'A':
            before = load(original['source_manifest'])['proposed_destinations']
            after = manifest['proposed_destinations']
        else:
            before, after = original['sources'], manifest['sources']
        main = 'aether-flow-ontology/publication/aether_flow_dynamics.typ'
        assert set(before) == set(after) and len(after) == 14
        assert {path: value for path, value in before.items() if path != main} == {path: value for path, value in after.items() if path != main}
        for leaf in references(handoff['retained_formal_evidence']):
            reference(leaf)
        assert len(handoff['board_checkpoints']) == 4
        for leaf in references(handoff['board_checkpoints']):
            assert load(leaf)['remaining'] == 0
        for leaf in references(handoff['draft']):
            reference(leaf)
        draft = load(handoff['draft']) if slot == 'A' else handoff['draft']
        assert draft['page_count'] == 6
        owner = load(draft['record'])
        assert owner['state'] == 'pending_review' and owner['owner'] == handoff['binding']
        assert len(owner['documents'][0]['page_previews']) == 6
        terminal_ref = handoff['terminal']
        terminal = load(terminal_ref)
        assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == handoff['binding']
        identities = set(process_identities(terminal))
        if slot == 'A':
            assert not terminal['new_lean_runs'] and not terminal['remaining_matching_processes']
            runs = terminal['delivery_runs']
        else:
            assert terminal['all_native_runs_reaped'] and not terminal['current_matching']
            runs = terminal['native_runs']
        assert len(runs) == 3
        for row in runs:
            observation = load(row['run'])
            assert observation['status'] == 'passed' and observation['terminal_reaped'] and observation['descendants_terminal']
            assert not observation['remaining_processes'] and not observation['descendant_inventory_unknown']
            assert observation['elapsed_seconds'] <= 300 and observation['peak_sampled_rss_bytes'] <= 4 << 30
            identities.update(process_identities(observation))
        for leaf in references(terminal):
            reference(leaf)
        assert identities and not [(pid, start) for pid, start in identities if pid in now and tuple(now[pid]['start']) == start]
        stopped = last_stop(details['native_id'], release['native_identity'])
        rows[slot] = {'handoff': handoff_ref, 'terminal': terminal_ref, 'previous_candidate': packet['candidate'],
                      'supersedes': packet['supersedes'], 'source': handoff['source'], 'source_delta': handoff['source_delta'],
                      'release': release_ref, 'native_stop': stopped, 'retained_admission': own, 'checked_process_identities': len(identities)}
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'status': 'both_exact_Dynamics_mapped_corrections_reconciled', 'task': head, 'plan': plan,
            'actual_roster': roster, 'corrections': rows}


def collect(inspect_corrections=inspect, *, scope=SID, inspection_name=INSPECTION, version=2, revalidation=None):
    task = state()
    assert task['status'] == 'open' and task['orchestration']['stage'] == 'active'
    label = scope.title()

    @task_state.orch.versioned
    def current_set(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return task_state.orch.candidate_set(value['orchestration'], scope, value, ROOT, TASK_DIR)

    path = MANAGER / inspection_name
    if not path.exists():
        preserve(inspection_name, inspect_corrections(task))
    inspected = ref(path)
    checked = load(inspected)
    assert checked['plan'] == ref(PLAN)
    orchestration = task['orchestration']
    baseline = orchestration['subtasks'][scope]
    unaffected = set()
    for cid in current_set(task):
        candidate = orchestration['candidates'][cid]
        slot = orchestration['assignments'][candidate['assignment_id']]['slot']
        if slot not in checked['corrections']:
            unaffected.add(cid)
    for slot, value in checked['corrections'].items():
        assignment = aid(slot, scope)
        if task['orchestration']['assignments'][assignment]['state'] != 'completed':
            task = put(task, 'assignment.observe', {'assignment_id': assignment, 'receipt': checked['actual_roster']['receipt'],
                       'changes': [value['handoff'], value['terminal'], inspected]}, f'Reconciled the exact stopped {label} {slot} correction.',
                       f'Exact current source delta and terminal inspection SHA-256 {inspected["sha256"]}.',
                       'Register both originating corrected candidates before independent affected recheck.')
    registered = {}
    for slot, value in checked['corrections'].items():
        assignment = aid(slot, scope)
        artifact_id = f'{assignment}-R1-V{version}-CANDIDATE-LEAF'
        if artifact_id not in task['orchestration']['artifacts']:
            task = put(task, 'artifact.register', {'artifact_id': artifact_id, 'assignment_id': assignment, 'source_path': value['handoff']['path']},
                       f'Registered the exact {label} {slot} corrected candidate.', f'Current handoff SHA-256 {value["handoff"]["sha256"]}.',
                       f'Bind the exact supersessions to the current {label} baseline.')
        leaf = artifact(task, artifact_id)
        assert leaf['sha256'] == value['handoff']['sha256']
        cid = f'G6-CANDIDATE-{scope}-{slot}-R1-V{version}'
        if cid not in task['orchestration']['candidates']:
            data = {'candidate_id': cid, 'assignment_id': assignment, 'artifact_id': artifact_id,
                    'baseline': baseline['digest'], 'round': baseline['round'], 'supersedes': value['supersedes'],
                    'findings': 'Preserve the exact earlier review and its first assessment.',
                    'revalidation': revalidation or 'The same stopped native originator corrected only the mapped manuscript and correspondence findings, retaining exact Lean source and evidence.'}
            task = put(task, 'candidate.record', data, f'Recorded {label} {slot} corrected version against its exact predecessor.',
                       f'Exact v{version} candidate SHA-256 {leaf["sha256"]}.', 'Give each original mapped reviewer only its affected current candidate recheck.')
        registered[slot] = {'candidate_id': cid, 'artifact': leaf, 'previous_candidate': value['previous_candidate']}
    expected = unaffected | {row['candidate_id'] for row in registered.values()}
    assert set(current_set(task)) == expected
    exact = preserve(f'{scope.lower()}-current-corrected-candidate-set-r{task["revision"]}.json', {
        'status': f'complete_current_corrected_{label}_pair_registered', 'task': ref(TASK), 'plan': ref(PLAN),
        'baseline': baseline['digest'], 'round': baseline['round'], 'inspection': inspected, 'candidates': registered})
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'corrected_candidates': exact}), flush=True)


if __name__ == '__main__':
    collect()
