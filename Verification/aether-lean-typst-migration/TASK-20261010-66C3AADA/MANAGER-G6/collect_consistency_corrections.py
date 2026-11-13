"""Register exact stopped Consistency manuscript corrections and retained proof."""

from functools import partial
import sys

from collect_consistency_candidates import inspect_claims, run_reference
from collect_dynamics_candidates import process_identities
from collect_dynamics_corrections import collect
from collect_geometry_reviews import references
from dynamics_solver_admission import aid, contract
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_consistency import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, ROOT, TASK, artifact, read, ref


def inspect(task, fixed, actions, *, scope_id=SID, unit='TASK-018'):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from native_delivery import _record
    from run_confined import native_processes
    from source_records import retained_scope

    assert task['revision'] == fixed
    head, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    live = native_processes()
    corrections = {}
    for slot in actions:
        details = load(contract(slot, scope_id))
        assert set(statuses[details['native_id']]) == {'completed'}
        a = o['assignments'][aid(slot, scope_id)]
        assert a['state'] == 'active' and a['native_id'] == details['native_id']
        release_ref = ref(ROOT / details['release_directory'] / f'{scope_id.lower()}-mapped-correction-release-r{fixed}.json')
        release = load(release_ref)
        packet = load(release['packet'])
        handoff_ref = ref(release['handoff'])
        h = load(handoff_ref)
        assert release['task'] == h['task'] == head and release['plan'] == h['plan'] == plan
        assert h['status'] == 'sealed_and_stopped' and h['release'] == release_ref and h['packet'] == release['packet']
        assert h['binding'] == release['binding'] and h['supersedes'] == packet['supersedes']
        assert h['originating_candidate'] == packet['candidate'] == artifact(task, o['candidates'][packet['supersedes']]['artifact_id'])
        scope = ROOT / details['work']
        assert h['retained_admission']['sha256'] == head['sha256']
        assert retained_scope(h['binding'], h['retained_admission']) == scope
        previous = load(packet['candidate'])
        assert h['formal_module_pairs'] == packet['retained_formal_evidence'] == previous['formal_module_pairs']
        assert h['public_formal_acceptance'] == 'unverified' and h['source_to_GR_recovery'] is False
        common = load(details['common_packet'])
        paper = load(common['paper_packet'])
        assert {k: h['counts'][k] for k in common['counts']} == common['counts']
        native_source = paper['native_entrypoint']
        selected, former = h['selected_sources'], previous['selected_sources']
        assert set(selected) == set(former) == set(paper['proposed_exclusive_writes'])
        assert {k: v for k, v in selected.items() if k != native_source} == {k: v for k, v in former.items() if k != native_source}
        source = selected[native_source]['source']
        assert former[native_source]['source'] == packet['source_preimage'] and source != packet['source_preimage']
        assert selected[native_source]['preimage'] == {'state': 'absent'}
        if 'shared_source_checks' in h:
            checks = load(h['shared_source_checks'])
            assert {row['id'] for row in checks['checks']} == {row['id'] for row in packet['shared_source_obligations']}
            assert checks['source'] == source and checks['draft'] == h['current_draft']['record']
            if scope_id != SID:
                assert all(row['outcome'] in ('passed', 'not_applicable') and row['evidence'] for row in checks['checks'])
        if packet['evidence_scope'].endswith('/mapped-correction-v3'):
            assert 'shared_source_checks' in h
        for ref_ in (source, h['source_delta'], h['claim_dispositions']):
            assert (ROOT / ref_['path']).is_relative_to(ROOT / packet['evidence_scope'])
            read(ref_)
        inspect_claims(h, paper, unit=unit)
        checkpoints = h['board_checkpoints']
        assert {'before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'} <= set(checkpoints)
        for value in checkpoints.values():
            board = load(value) if set(value) == {'path', 'sha256'} else value
            assert board['version'] == 1 and board['remaining'] == 0
        draft = h['current_draft']
        record, draft_scope = _record(ROOT / draft['record']['path'])
        assert draft_scope == scope and record['owner'] == h['binding'] and record['state'] == 'pending_review'
        assert draft['source'] == source and record['manifest'] == draft['manifest']
        doc, = record['documents']
        assert doc['id'] == paper['document_id'] and doc['page_count'] == draft['page_count'] >= 1
        detail = load(doc['detail'])
        selected_delivery = [detail[key] for key in ('compile_run', 'query_run', 'pdf_run')]
        terminal_ref = h['terminal']
        terminal = load(terminal_ref)
        assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == h['binding']
        assert terminal['new_lean_runs'] == 0 and terminal['all_native_runs_reaped'] and not terminal['current_matching']
        runs = [run_reference(row) for row in terminal['native_runs']]
        assert all(run in runs for run in selected_delivery)
        identities = set(process_identities(terminal))
        for leaf in runs:
            observed = load(leaf)
            assert observed['terminal_reaped'] and observed['descendants_terminal'] and not observed['remaining_processes']
            assert not observed['descendant_inventory_unknown'] and observed['elapsed_seconds'] <= 300
            assert observed['peak_sampled_rss_bytes'] <= 4 << 30
            if leaf in selected_delivery:
                assert observed['status'] == 'passed'
            identities.update(process_identities(observed))
        assert identities and not [(pid, start) for pid, start in identities if pid in live and tuple(live[pid]['start']) == start]
        for leaf in references(h):
            if leaf['path'] == head['path'] and leaf != head:
                assert leaf == previous['task']
                assert retained_scope(previous['binding'], previous['retained_admission']) == scope
            else:
                read(leaf)
        stopped = last_stop(details['native_id'], release['native_identity'])
        corrections[slot] = {'handoff': handoff_ref, 'terminal': terminal_ref, 'previous_candidate': packet['candidate'],
                             'supersedes': packet['supersedes'], 'source': source, 'source_delta': h['source_delta'],
                             'release': release_ref, 'native_stop': stopped, 'retained_admission': h['retained_admission']}
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'status': f'exact_{scope_id.title()}_mapped_corrections_reconciled', 'task': head, 'plan': plan,
            'actual_roster': roster, 'corrections': corrections}


if __name__ == '__main__':
    fixed = int(sys.argv[1])
    version, *slots = sys.argv[2:] if sys.argv[2].isdigit() else [2, *sys.argv[2:]]
    assert slots and set(slots) <= {'A', 'B'}
    collect(partial(inspect, fixed=fixed, actions=slots), scope=SID,
            inspection_name=f'consistency-correction-stop-inspection-r{fixed}.json', version=int(version))
